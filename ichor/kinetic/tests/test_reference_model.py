import unittest
from decimal import Decimal
from prototype.model import Phase, Profile, Reserve, Target, select_targets

class ReserveTest(unittest.TestCase):
    def setUp(self):
        self.p = Profile.load(enabled_for_test=True)
        self.s = Reserve(self.p)
        self.s.lifecycle(0, full_set=True)

    def ready(self):
        for i in range(4):
            self.s.incoming_hit(i*40, f"i{i}", "hostile_melee", 6)
        self.assertEqual(self.s.phase, Phase.READY)

    def armed(self):
        self.ready()
        self.assertTrue(self.s.intent(120, "ARM"))

    def test_feature_disabled(self):
        s = Reserve(Profile.load())
        s.lifecycle(0, full_set=True)
        self.assertEqual(s.incoming_hit(0, "x", "hostile_melee", 10), 0)

    def test_full_set_required(self):
        self.s.lifecycle(0, full_set=False)
        self.assertEqual(self.s.incoming_hit(0, "x", "hostile_melee", 10), 0)

    def test_caps_unique_and_rolling_window(self):
        self.assertEqual(self.s.incoming_hit(0, "a", "hostile_melee", 50), 6000)
        self.assertEqual(self.s.incoming_hit(0, "a", "hostile_melee", 50), 0)
        self.assertEqual(self.s.incoming_hit(1, "b", "hostile_melee", 50), 2000)
        self.assertEqual(self.s.incoming_hit(39, "c", "hostile_melee", 50), 0)
        self.assertEqual(self.s.incoming_hit(40, "d", "hostile_melee", 50), 6000)
        self.assertEqual(self.s.energy, 14000)

    def test_zero_and_nonfinite_and_nonphysical(self):
        for i, hp in enumerate([0, -5, "NaN", "Infinity", "invalid"]):
            self.assertEqual(self.s.incoming_hit(0, str(i), "hostile_melee", hp), 0)
        for i, cat in enumerate(["fall","fire","magic","self","friendly","projectile","kinetic_burst","unknown"]):
            self.assertEqual(self.s.incoming_hit(1, f"f{i}", cat, 100), 0)

    def test_blocked_cancelled_forbidden(self):
        for i, kwargs in enumerate([{"blocked":True}, {"confirmed":False}, {"permitted":False}]):
            self.assertEqual(self.s.incoming_hit(0, str(i), "hostile_melee", 6, **kwargs), 0)

    def test_ready_includes_cap_and_no_overflow(self):
        self.ready()
        self.assertEqual(self.s.energy, self.p.capacity)
        self.assertEqual(self.s.incoming_hit(121,"overflow","hostile_melee",50),0)

    def test_empty_hand_atomic_and_duplicate(self):
        self.armed()
        r = self.s.outgoing_hit(121,"hit","empty_hand_primary","mob")
        self.assertIsNotNone(r)
        self.assertEqual(r.spent_milli,self.p.capacity)
        self.assertEqual(self.s.phase,Phase.COOLDOWN)
        self.assertEqual(self.s.energy,0)
        self.assertIsNone(self.s.outgoing_hit(121,"hit","empty_hand_primary","mob"))
        self.assertIsNone(self.s.outgoing_hit(121,"second","sword_primary","mob2"))
        self.assertEqual(self.s.releases,1)

    def test_sword(self):
        self.armed()
        self.assertIsNotNone(self.s.outgoing_hit(121,"sword","sword_primary","mob"))

    def test_miss_sweep_denied_no_spend(self):
        self.armed()
        for i, flags in enumerate([{"confirmed":False},{"primary":False},{"positive_damage":False},
                                   {"permitted":False},{"hostile":False}]):
            self.assertIsNone(self.s.outgoing_hit(121,str(i),"sword_primary","mob",**flags))
        self.assertIsNone(self.s.outgoing_hit(122,"spell","magic","mob"))
        self.assertEqual(self.s.phase,Phase.ARMED)
        self.assertEqual(self.s.energy,self.p.capacity)

    def test_expiry_boundary_and_rearm(self):
        self.armed()
        self.assertIsNone(self.s.outgoing_hit(240,"late","sword_primary","mob"))
        self.assertEqual(self.s.phase,Phase.READY)
        self.assertTrue(self.s.intent(240,"ARM"))
        self.assertEqual(self.s.phase,Phase.ARMED)

    def test_cancel_rate_limit(self):
        self.armed()
        self.assertFalse(self.s.intent(121,"CANCEL"))
        self.assertTrue(self.s.intent(124,"CANCEL"))
        self.assertEqual(self.s.phase,Phase.READY)
        self.assertEqual(self.s.energy,self.p.capacity)

    def test_reset_armed_on_unequip(self):
        self.armed()
        self.s.lifecycle(121,full_set=False)
        self.s.lifecycle(122,full_set=True)
        self.assertEqual(self.s.phase,Phase.IDLE)
        self.assertIsNone(self.s.outgoing_hit(123,"x","sword_primary","mob"))

    def test_death_logout_dimension_reset_reserve(self):
        for action in ({"alive":False},{"online":False},{"dimension_changed":True}):
            s=Reserve(self.p)
            s.lifecycle(0,full_set=True)
            s.incoming_hit(0,"hit","hostile_melee",6)
            s.lifecycle(1,**action)
            self.assertEqual(s.energy,0)

    def test_cooldown_cannot_bypass_lifecycle(self):
        self.armed()
        self.s.outgoing_hit(121,"x","sword_primary","mob")
        self.s.lifecycle(122,full_set=False,online=False,alive=False,dimension_changed=True)
        self.s.lifecycle(123,full_set=True,online=True,alive=True)
        self.assertEqual(self.s.phase,Phase.COOLDOWN)
        self.assertEqual(self.s.incoming_hit(620,"x","hostile_melee",50),0)
        self.assertEqual(self.s.incoming_hit(621,"y","hostile_melee",50),6000)

    def test_requires_monotonic_time(self):
        self.s.advance(5)
        with self.assertRaises(ValueError): self.s.advance(4)

    def test_seen_event_prearm_cannot_replay_after_arm(self):
        self.ready()
        self.assertIsNone(self.s.outgoing_hit(120,"old","sword_primary","mob"))
        self.assertTrue(self.s.intent(120,"ARM"))
        self.assertIsNone(self.s.outgoing_hit(121,"old","sword_primary","mob"))

    def test_target_policy_dedup_and_primary(self):
        candidates = [Target("mob",Decimal("3.4")),Target("mob",Decimal("3.0")),
                      Target("near",Decimal("0.5")),Target("wall",Decimal("2"),visible=False),
                      Target("pvp",Decimal("1"),player=True),Target("pet",Decimal("1"),self_or_pet=True),
                      Target("protected",Decimal("1"),permitted=False),Target("far",Decimal("3.51")),
                      Target("dimension",Decimal("1"),same_dimension=False),Target("dead",Decimal("1"),alive=False)]
        self.assertEqual(select_targets(self.p,candidates,"mob"),["mob","near"])

    def test_target_cap_stable_order(self):
        targets=[Target(f"t{i:02}",Decimal("1")) for i in range(30)]
        result=select_targets(self.p,targets[::-1],"t29")
        self.assertEqual(len(result),12)
        self.assertEqual(result[0],"t29")
        self.assertEqual(result[1:3],["t00","t01"])

if __name__ == "__main__":
    unittest.main()
