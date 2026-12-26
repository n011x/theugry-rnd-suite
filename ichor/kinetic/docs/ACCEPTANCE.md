# Acceptance / test matrix
Statuses PASS / REVISE / NOT VERIFIED. P0 mandatory before staging signoff, P1 art/quality, P2 optional enhanced. Reference Python tests verify only a subset of domain semantics. Real tests must be run on actual dev server/build; do not mark PASS by reading this plan.

| ID | Priority | Scenario | Expected | Evidence |
|---|---|---|---|---|
| K-T01 | P0 | Off flag, ordinary set, mixed or missing slot | no E/arm/extra damage; existing armor works | base vs candidate run |
| K-T02 | P0 | confirmed hostile physical damage; compare source late damage to delta HP | correct E, no changes to base protection | trace+HP |
| K-T03 | P0 | cancelled, immune/fully blocked/zero, fall, fire, dot, spell, friendly, self, projectile | no E per proposed allowlist | event fixtures/live |
| K-T04 | P0 | duplicate/staged hit; two valid hits same tick | one award per real hit; two different hits independent within cap | correlation trace |
| K-T05 | P0 | per-hit/cap/window edge and overflow, high damage | bounded; exact rolling window boundary | unit/trace |
| K-T06 | P0 | READY/arm/rebind/timeout/cancel, key spam | one state transition, timeout preserves E; no spam packets/effect | owner POV+network |
| K-T07 | P0 | sword, empty hand primary hit; air, miss, block, cancelled/sweep | only accepted direct melee releases | video+damage |
| K-T08 | P0 | multi-hit callbacks, reentrant damage and simultaneous hits | consume before AoE, exactly one release | server logs |
| K-T09 | P0 | 1 primary + targets around; duplicate UUID; limit | base melee preserved; max one extra per target, respects armor/i-frames | HP trace |
| K-T10 | P0 | behind wall, out of range, protected claims, ally/pets, PvP off | no AoE/knockback, no block break; rules not bypassed | separate world/claims cases |
| K-T11 | P0 | own/another Kinetic bursts and magical damage | no energy feedback from release | trace |
| K-T12 | P0 | death, slot removal, logout/relogin, dimension/portal, world/server stop | reserve reset, session cooldown cannot be bypassed; documented restart policy | logs |
| K-T13 | P0 | malicious C→S: spoof actor/charge/position, flood, replay, unknown action | sender derived, safe reject and bounded resources; no unauthorized damage | protocol test |
| K-T14 | P0 | latency, low TPS, duplicate/reordered/late release, join while ARMED, track/untrack | server authoritative, no duplicate visual, stale cache cleaned | 2-client recording |
| K-T15 | P0 | concurrent cast Thaumcraft multiple vis, Witchery 3 infusions, Ars book, readiness/release | same magic semantics + separate reserve; gold trim; no stale cast restore | synchronized POV |
| K-T16 | P0 | dedicated server without client classes; restart/flag off/rollback | starts, no client renderer classloading, no item or save corruption | build/server logs |
| K-T17 | P1 | 0%/50%/READY/ARMED and gold idle vs original | no geometry/UV/fabric/material regression, mask eyes visible | same views |
| K-T18 | P1 | sphere seen 1P, 3P/front/behind/above; player moves post-hit | true world-space sphere stays at origin, soft translucent gauze, no camera obstruction | in-game capture |
| K-T19 | P1 | no shader; Sodium/Iris with/without pack; Mac and Windows if available | baseline stable, optional refraction no black frames/overdraw glitches; no FOV change | platform/setting |
| K-T20 | P1 | 1/4/8 nearby simultaneous bursts, 10-minute repeated fight | no memory growth, bounded VFX, cleanup, TPS/FPS measured | metrics |
| K-T21 | P1 | HUD accessibility and reduced effects; muted sound | gameplay unchanged; READY/ARMED distinct non-color cues, no flash flood | settings/POV |
| K-T22 | P2 | enhanced refraction during fast camera turn, intersect walls and transparent geometry | local distortion only or auto safe fallback; no postprocess artifacts | clip |
| K-T23 | P0 | staging balance versus baseline, several actual mob types | record HP charge curve and crowd-control impact; agree profile with owner | BALANCE table |

## Profiling protocol
Record hardware/OS, Java/loader/mod versions, resolution/render distance/shader setting, TPS target, scene, seed or fixture, number of players and effects; 3 repetitions per scene, warmup before measuring. Compare baseline and feature ON at equal gear/lights. Capture median/p95 frame time and server MSPT, drops, memory, tracked packets/s. Provisional budgets (not verified): p95 MSPT delta <= 1 ms in staged 1–8 burst test, p95 frame time delta <= 2 ms or clearly report hardware/setting and tune LOD. Confirm server doesn't spawn entities per thread; client removes expired buffers/effects; no render after untrack/world change. If enhanced mode fails, fallback baseline is required, not blocker to basic VFX quality. If baseline fails, optimize then repeat targeted tests.

## Report template
Commit / build / environment / version / profile / test ID / status / expected / actual / evidence path / fix or blocker / reviewer. Screenshots/videos same camera and light for comparisons; redact private identity/world coordinates where needed. Actual evidence is mandatory, reports cannot claim unexecuted tests. Review owner G2 before release.
