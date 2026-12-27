# Worker packets — ready to dispatch

> Политика suite: [ORCHESTRATION](../../../shared/ORCHESTRATION.md) — нет фиксированного потолка числа независимых воркеров; Astra 6.3 High непосредственно выполняет 3D/Blockbench/VFX. Исторические назначения моделей/координатора уступают этой политике; технические gates и контракты сохраняются.
## D0 / Gemini discovery (read-only)
Inputs: AGENTS, architecture, reference RFC, Convergence contract. Locate repositories and actual code via authorized Git/MCP. Determine confirmed incoming/outgoing damage hooks, source IDs, equip/unequip/lifecycle, permission checks, actor/client tracking, renderer and resource layout. Return source path:line + commit and proof, blockers, proposed integration points and exact tests. Do not write game code, do not inspect secrets or deploy.

## V0 / Astra visual (parallel with D0)
Check exact current models and source textures in Blockbench MCP and existing Armory Builder skill. Use approved references; split any necessary five visual studies into independent Astra High tickets (reference scope, not a worker cap); compare gold idle and accepted mask, preserve geometry, paint and 1024². Create preliminary stand-alone shell/filament and mask prototypes without runtime integration. Output source files and preview, palette, VFX timings, component manifest. Label concept assets vs game assets. Return one proposal for approval and known limitations (e.g. unavailable refraction).

## C1 / Gemini server core (after G1)
Implement domain core on isolated worktree; normalized event contracts verified in D0; feature OFF, PvP off, validate all config and maintain cooldown. Port tests by behavior, not Python language, then implement adapter and wire schema. Authority server-side, once-only release, target permissions/caps, no recursion; don't modify existing armor damage and magic, recipes or IDs. Return diff, tests, evidence K-T01..14 excluding visuals, blockers. No deploy.

## V1 / Astra + Gemini visual integration (after G1)
Astra 6.3 High visual workers directly own masks/geometry/materials/timing and art review. Gemini Neon engineering workers own actual render integration, sync and resolver composition; align source contract with existing Ichor Convergence, baseline fallback, LOD, independent HUD, safe first-person. Prevent magic glyph semantics hijack. Provide actual snapshots/clip at matched camera positions; run K-T15,17..22. Optional refraction only after compatibility proof.

## Q1 / Gemini QA & release candidate
Run dedicated server + two clients, repeat P0 matrix, profile scene and confirm rollback, report actual no-shader result. Do not use Python tests as substitute for Java/in-game. Compare source commits and base armor stats. Return build artifact + reviewer checklist + known issues + exact rollback. Astra independently reviews visual fit, behavior/CI diff and rejects unproven claims. Only after owner G2, prepare separate PR; no production enable without permission.
