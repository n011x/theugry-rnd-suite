# THEUGRY: Pactbound — Ars Nouveau Visual Restock

Phase 1 — визуальный ресток существующего Ars Nouveau на сервере THEUGRY. **Референсы одобрены Иваном 27.12.2026.** Это рабочий репозиторий спецификаций, исходных референсов и будущих собственных игровых ассетов; готового мода пока нет.

Три гримуара (Novice Spell Book, Mage’s Spell Book, Archmage Spell Book), глифы Forms/Effects/Augments, редактор, 10-слотовый радиальный селектор и шкала маны. Книга в стилистике проклятого артефакта: чернёное серебро, графит, старая кожа, фиолетовая энергия. Пакт, ритуал получения, механика и прогрессия не меняются.

## Запуск работы — Git-first
1. Прочитать [AGENTS.md](AGENTS.md), [SCOPE](docs/SCOPE.md), [METHODOLOGY](docs/METHODOLOGY.md), [BLOCKBENCH](docs/BLOCKBENCH.md).
2. Открыть все [одобренные изображения](references/INDEX.md) и проверить [manifest](references/manifest.json). Не генерировать заново существующие референсы.
3. Использовать [project skill](.agents/skills/ars-nouveau-restock/SKILL.md), [glyph mapping](docs/GLYPH_MAPPING.md), [acceptance](docs/ACCEPTANCE.md) и [статус](work/STATUS.md).
4. Оркестратор находит актуальные репозитории Common/Studio, lock сборки, исходники Ars Nouveau, rules/skills/release methodology и Blockbench MCP. [Задание для удалённого агента](prompts/START.md). Вся стартовая документация здесь; ZIP/Downloads не являются зависимостью.
5. Снять native baseline и начать Blockbench-пилот книги. Параллельно можно изучать UI и реестр глифов, не меняя исходную механику.

Проектный стек по последнему подтверждённому контексту: Minecraft Java 1.21.1, NeoForge 21.1.x, Java 21, Iris/Sodium; точные версии заново сверить в фактическом профиле. Весь код/модели/сборки и тесты — в отдельных рабочих ветках, не на production.
