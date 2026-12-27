---
name: kinetic-resonance
description: Guide HERDR through design, original VFX, server-authoritative gameplay, balance, integration and client validation of awakened Ichor Kinetic Resonance for THEUGRY. Use only for this feature.
---

> Политика suite: [ORCHESTRATION](../../../../shared/ORCHESTRATION.md) — нет фиксированного потолка числа независимых воркеров; Astra 6.3 High непосредственно выполняет 3D/Blockbench/VFX. Исторические назначения моделей/координатора уступают этой политике; технические gates и контракты сохраняются.
# Workflow
Read repository AGENTS.md, then kinetic/AGENTS.md and kinetic/README.md. All relative paths below refer to the kinetic/ directory unless explicitly shared.
1. Discover actual mod stack and current Ichor Convergence renderer; use existing theugry-armor-builder skill from upstream or shared snapshots in .agents/skills/ichor-convergence/references/ at repository root if inaccessible. Preserve exact model and accepted texture/UV. Record facts, never assume APIs.
2. Follow docs/DECISIONS.md (approval gates), docs/DESIGN.md, docs/CONVERGENCE-CONTRACT.md. Run reference tests, use config/kinetic-profile.proposed.json as prototype-only. Do not equate proposed numbers with approved balance. No gameplay changes until GO.
3. Astra 6.3 High workers directly author original 3D, Blockbench, textures/animation and VFX in current toolchain. The existing Vlad HerdR orchestrator dispatches as many independent tickets as needed; Gemini Neon engineers and independent QA handle implementation, repository, integration and testing. No simultaneous conflicting edits to the same file/project; report worktree/commit.
4. Follow docs/VFX.md, docs/ASSET-PIPELINE.md; references/INDEX.md and prompts/ for visuals. Preserve gold idle, physical materials, pixel texture, hood and mask and eight independent magic medallions. Kinetic adds only localized independent glow/HUD/burst.
5. After GO, implement contracts in docs/ARCHITECTURE.md using verified server-side late hits and actor state. Reject unknown categories, preserve protection, commit consume before effects, avoid extra hit duplication and feedback. Keep flags OFF by default. 
6. Run targeted verification docs/ACCEPTANCE.md; distinguish reference tests from production tests. Benchmark with actual client/server. Fill work/STATUS.md with demonstrated evidence, open questions, rollback. Never auto-deploy.
