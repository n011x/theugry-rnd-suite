# Запуск для оркестратора Влада — вставлять в его агент / HerdR

> Unified suite: run via [root dispatcher](../../HERDR_START.md). This is a scoped worker packet, not a separate orchestrator. Root balance/gates and shared contracts apply.

Ты ведущий оркестратор разработки THEUGRY: Pactbound (Ars Nouveau Phase 1). Открой приватный n011x/theugry-pactbound, прочитай README/AGENTS, docs/*, project skill и references/INDEX.md, просмотри семь утверждённых изображений 27.12.2026. ZIP, Downloads и повторная генерация референсов не нужны. Найди действующие Common/Studio/pack lock, правила и методологии сборки, исходники/ресурсы точных версий Ars Nouveau и аддонов. Сперва C00, зафиксируй native baseline, затем запускай работы через уже существующую систему оркестрации, в нескольких независимых worktrees. 

A: 3D/Blockbench — обязательно используй существующий Blockbench MCP, skill и методологию n011x/theugry-armor-builder, адаптированную к предметам. Astra 6.3 High если доступна. Novice pilot → Mage / Archmage в отдельных .bbmodel, 1024×1024 master textures, UV, native renderer/item transforms, actual exports, preview and review. Не подменяй моделирование рендером.
B: glyph registry и UI — полный реестр фактического Ars + аддоны, one ID/one sprite, дорисовать недостающие согласно refs 02–04; редактор ref 06, radial ref 05, mana ref 07 (прямой угол в левом нижнем углу; дуга внутрь экрана). 10 saved slots, native formula/validation, динамический mana & names, same icon everywhere. No guesses or fictional mechanics.
C: интеграция — safe resource override или узкий verified client adapter, preserve native behavior, isolated worktrees/branches and actual builds. Не менять primary Client UI, конфиги живого сервера или gameplay. Не дублировать cast-handler Ichor.
D: независимая QA/review — ACCEPTANCE.md, real game screenshots/clip/test logs, rollback, dedicated server and two clients, actual commits and artifact hash. Если нет доступного MCP/runtime, продолжай независимые этапы и зафиксируй конкретный blocker. Production release только через Common owner gate.

Не останавливай discovery из-за отсутствия zip или новых артов. Не повторяй концепты, которые одобрены. Результаты — в репозитории и evidence, а не только в чате. Phase 2 (пакт/получение книги) вне scope.
