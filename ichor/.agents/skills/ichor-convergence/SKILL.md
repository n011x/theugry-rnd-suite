---
name: ichor-convergence
description: Доработка существующего Divine Ichor THEUGRY: Blockbench MCP, изоляция слоёв, pixel-art emissive, восемь медальонов, реактивные интеграции Thaumcraft, Witchery, Ars Nouveau, HERDR orchestration и игровая приёмка. Не использовать для изменения боевого баланса или Kinetic Resonance без отдельного согласования.
---

# Ichor Convergence

Открой AGENTS.md в корне этого репозитория и work/STATUS.md; прочитай docs/REACTIVE-ICHOR.md, docs/ARCHITECTURE.md, docs/METHODOLOGY.md, tasks/001-reactive-ichor.md, references/INDEX.md. Найди актуальный n011x/theugry-armor-builder и его skill. При недоступности прочитай snapshots в references/ этой папки (правила ванильных сетов не выполнять).

- Astra 6.3 High — оркестратор и автор визуальных изменений через действующий Blockbench MCP. Реально делегируй AntiGravity Gemini инженерные задачи, API, Git, сборку, документацию и тесты. Не создавать bridge заново, не выдумывать API.
- Зафиксируй актуальную модель и assets; проверь референсы в Downloads. Сохрани backup. Локальные исправления просветов и креплений, переиспользуй Vampire layer isolation. Сохрани geometry, 1024, pixel art, UV, cloak, approved icons.
- В обеих версиях одинаковая базовая конструкция; новые прожилки только awakened, строго по маске в арте. Слои emissive независимы. Matrix 8 узлов: 6 primal Vis, singularity слева спереди, open book справа спереди. С оборота стороны меняются.
- Боевой цвет только при подтверждённой магии; золотой idle и постоянная внешняя золотая матрица. Реальное покрытие предметов/глифов/инфузий доказать по исходникам и тестам. Неуспешный каст/зарядка не активируют эффект. Сервер authoritative, клиент smooth VFX.
- Начни с вертикального среза Thaumcraft, затем Witchery, затем Ars Nouveau. Не меняй игровые ID, рецепты, урон, расход, механики. Kinetic Resonance — отдельный поток D в kinetic/, не задача B. Следуй общему kinetic/docs/CONVERGENCE-CONTRACT.md; не менять игровые параметры.
- Проверь текущий клиент, удалённое отображение, экипировку, позы, производительность. Отмечай pass/revise/not verified. Сохрани доказательства и обнови STATUS; не выкладывай production.
