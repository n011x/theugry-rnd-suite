"""Single-player, single-thread reference model; not production code."""
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation, ROUND_DOWN
from collections import deque, OrderedDict
from enum import Enum
from pathlib import Path
import json

class Phase(str, Enum):
    IDLE = "IDLE"
    CHARGING = "CHARGING"
    READY = "READY"
    ARMED = "ARMED"
    COOLDOWN = "COOLDOWN"

def finite_decimal(value):
    try:
        n = Decimal(str(value))
        if not n.is_finite():
            raise ValueError("nonfinite")
        return n
    except (InvalidOperation, ValueError, TypeError) as err:
        raise ValueError("invalid number") from err

def milli(value):
    return int((finite_decimal(value) * 1000).to_integral_value(rounding=ROUND_DOWN))

@dataclass(frozen=True)
class Profile:
    enabled: bool
    capacity: int
    multiplier: Decimal
    per_hit: int
    window_ticks: int
    window_cap: int
    arm_ticks: int
    cooldown_ticks: int
    request_interval: int
    incoming: frozenset
    outgoing: frozenset
    radius: Decimal
    max_targets: int

    @classmethod
    def load(cls, path=None, enabled_for_test=False):
        if path is None:
            path = Path(__file__).resolve().parents[1] / "config/kinetic-profile.proposed.json"
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
        # This model intentionally only supports the safe PvE A profile.
        if raw["allow_pvp"] or not raw["require_full_awakened_set"]:
            raise ValueError("unsupported reference profile")
        result = cls(bool(raw["enabled"] or enabled_for_test), milli(raw["capacity_e"]),
                     finite_decimal(raw["energy_per_final_hp"]), milli(raw["per_hit_cap_e"]),
                     raw["window_ticks"], milli(raw["window_cap_e"]), raw["arm_ticks"],
                     raw["cooldown_ticks"], raw["arm_request_min_interval_ticks"],
                     frozenset(raw["eligible_incoming"]), frozenset(raw["eligible_outgoing"]),
                     finite_decimal(raw["release"]["radius_blocks"]), raw["release"]["max_targets"])
        if not (0 < result.capacity <= 100_000 and 0 < result.multiplier <= 10
                and 0 < result.per_hit <= result.capacity and 0 < result.window_cap <= result.capacity
                and 0 < result.radius <= 8 and 0 < result.max_targets <= 32):
            raise ValueError("unsafe reference-profile bounds")
        if not all(type(v) is int and 0 < v <= 12000 for v in
                   (result.window_ticks, result.arm_ticks, result.cooldown_ticks, result.request_interval, result.max_targets)):
            raise ValueError("invalid tick/count limit")
        if result.incoming != {"hostile_melee"} or result.outgoing != {"sword_primary", "empty_hand_primary"}:
            raise ValueError("unsupported categories")
        return result

@dataclass(frozen=True)
class Release:
    release_id: int
    tick: int
    primary_target: str
    spent_milli: int

@dataclass
class Reserve:
    profile: Profile
    now: int = 0
    full_set: bool = False
    alive: bool = True
    online: bool = True
    phase: Phase = Phase.IDLE
    energy: int = 0
    arm_deadline: int = 0
    cooldown_deadline: int = 0
    next_request: int = 0
    releases: int = 0
    awards: deque = field(default_factory=deque)
    seen: OrderedDict = field(default_factory=OrderedDict)
    # adapter contract: unique hit IDs; this extra cache is finite.
    DEDUP_TICKS = 1200
    DEDUP_MAX = 4096

    @property
    def eligible(self):
        return self.profile.enabled and self.full_set and self.alive and self.online

    def advance(self, tick):
        if type(tick) is not int or tick < self.now:
            raise ValueError("nonmonotonic server tick")
        self.now = tick
        while self.awards and self.awards[0][0] <= tick - self.profile.window_ticks:
            self.awards.popleft()
        while self.seen and next(iter(self.seen.values())) <= tick - self.DEDUP_TICKS:
            self.seen.popitem(last=False)
        if self.phase is Phase.COOLDOWN and tick >= self.cooldown_deadline:
            self.phase = Phase.IDLE
        elif self.phase is Phase.ARMED and tick >= self.arm_deadline:
            self.phase = Phase.READY
            self.arm_deadline = 0

    def _seen(self, kind, event_id):
        # Trusted adapter provides stable IDs. Never use client IDs as hit evidence.
        if not isinstance(event_id, str) or not event_id or len(event_id) > 160:
            return True
        key = (kind, event_id)
        if key in self.seen:
            return True
        if len(self.seen) >= self.DEDUP_MAX:
            # fail closed rather than evict an unexpired ID and permit replay.
            return True
        self.seen[key] = self.now
        return False

    def reset_charge(self):
        self.energy = 0
        self.arm_deadline = 0
        self.awards.clear()
        self.phase = Phase.COOLDOWN if self.now < self.cooldown_deadline else Phase.IDLE

    def lifecycle(self, tick, *, full_set=None, alive=None, online=None, dimension_changed=False):
        self.advance(tick)
        if full_set is not None:
            self.full_set = full_set
        if alive is not None:
            self.alive = alive
        if online is not None:
            self.online = online
        if not self.eligible or dimension_changed:
            self.reset_charge()

    def incoming_hit(self, tick, hit_id, category, hp, *, confirmed=True, blocked=False, permitted=True):
        self.advance(tick)
        if self._seen("in", hit_id):
            return 0
        if (not self.eligible or self.phase not in (Phase.IDLE, Phase.CHARGING)
            or not confirmed or blocked or not permitted or category not in self.profile.incoming):
            return 0
        try:
            damage = finite_decimal(hp)
            if damage <= 0:
                return 0
            # Clamp in decimal first; enormous invalid values must not produce big ints.
            cap = Decimal(self.profile.per_hit) / 1000
            potential = milli(min(cap, damage * self.profile.multiplier))
        except (ValueError, ArithmeticError):
            return 0
        room = self.profile.window_cap - sum(v for _, v in self.awards)
        n = max(0, min(potential, room, self.profile.capacity - self.energy))
        if n:
            self.energy += n
            self.awards.append((tick, n))
            self.phase = Phase.READY if self.energy == self.profile.capacity else Phase.CHARGING
        return n

    def intent(self, tick, action):
        self.advance(tick)
        if tick < self.next_request:
            return False
        self.next_request = tick + self.profile.request_interval
        if not self.eligible:
            return False
        if action == "ARM" and self.phase is Phase.READY:
            self.phase = Phase.ARMED
            self.arm_deadline = tick + self.profile.arm_ticks
            return True
        if action == "CANCEL" and self.phase is Phase.ARMED:
            self.phase = Phase.READY
            self.arm_deadline = 0
            return True
        return False

    def outgoing_hit(self, tick, hit_id, category, target_id, *, confirmed=True,
                     positive_damage=True, permitted=True, hostile=True, primary=True):
        self.advance(tick)
        if self._seen("out", hit_id):
            return None
        if (not self.eligible or self.phase is not Phase.ARMED or not confirmed
            or not positive_damage or not permitted or not hostile or not primary
            or category not in self.profile.outgoing or not target_id):
            return None
        # Commit before returning the event, so downstream callbacks cannot consume twice.
        spent = self.energy
        self.energy = 0
        self.phase = Phase.COOLDOWN
        self.cooldown_deadline = tick + self.profile.cooldown_ticks
        self.arm_deadline = 0
        self.awards.clear()
        self.releases += 1
        return Release(self.releases, tick, target_id, spent)

@dataclass(frozen=True)
class Target:
    identity: str
    distance: Decimal
    permitted: bool = True
    visible: bool = True
    hostile: bool = True
    alive: bool = True
    same_dimension: bool = True
    player: bool = False
    self_or_pet: bool = False

def select_targets(profile, candidates, primary):
    """Policy illustration; input facts must be server-verified."""
    eligible = {}
    for c in candidates:
        try:
            distance = finite_decimal(c.distance)
        except ValueError:
            continue
        if (c.identity and 0 <= distance <= profile.radius and c.permitted and c.visible
            and c.hostile and c.alive and c.same_dimension and not c.player and not c.self_or_pet):
            eligible[c.identity] = min(distance, eligible.get(c.identity, distance))
    return sorted(eligible, key=lambda uid: (uid != primary, eligible[uid], uid))[:profile.max_targets]
