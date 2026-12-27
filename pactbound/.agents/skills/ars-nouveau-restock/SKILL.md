---
name: ars-nouveau-restock
description: THEUGRY Pactbound Phase 1 visual restock: Blockbench-first book models, approved glyph icons, spell UI, mana HUD; native behavior preserved and tested.
---

> Политика suite: [ORCHESTRATION](../../../../shared/ORCHESTRATION.md) — нет фиксированного потолка числа независимых воркеров; Astra 6.3 High непосредственно выполняет 3D/Blockbench/VFX. Исторические назначения моделей/координатора уступают этой политике; технические gates и контракты сохраняются.
# Workflow
1. Open AGENTS.md, docs/SCOPE.md, docs/METHODOLOGY.md, docs/BLOCKBENCH.md, docs/GLYPH_MAPPING.md, docs/ACCEPTANCE.md and references/INDEX.md. Inspect actual images and manifest. Find Common/Studio rules, lock, license and exact installed source/resources. Capture baseline.
2. Astra 6.3 High workers directly author 3D/Blockbench, textures/animation and VFX; no fixed worker count. Blockbench MCP mandatory for three book masters: use familiar existing MCP + applicable THEUGRY Armor Builder methodology, separate project per tier, Novice pilot then Mage/Archmage. Real item axes/transforms → geometry → UV → original textures (1024×1024 master) → previews → verified native export. No invented tool API, no reconfig/reinstall without specific blocker. Keep source models and evidence.
3. Enumerate actual glyph registry and map all entries. Frames by category, semantics from native glyph, shared sprite everywhere. 34 drawings are approved sample, not whole registry. Distinguish saved spell slots from glyphs. Last editor and HUD only, anchor mana gauge to bottom-left corner exactly like ref 07.
4. Prefer safe resource-only override, otherwise narrow verified render hooks with original fallback. Preserve native IDs, rules, mana, recipes, progression, input, saves, sync, server and vanilla HUD. No Phase 2. Keep client-only logic separate.
5. Independent review, actual runtime and build evidence, test before/after. Record status, blockers, version, commit, proof in work/STATUS.md. Use actual Common release process, no production deployment.
