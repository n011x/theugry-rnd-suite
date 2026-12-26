# THEUGRY — Divine Ichor: Arcane Convergence & Kinetic Resonance

Приватный единый production handoff для существующего рестока ихора. Два независимых направления развития одного сета, одна база ассетов и общий визуальный контракт. Не новый мод или форк сервера. Не подтверждение внедрения.

| Поток | Задача | Статус |
|---|---|---|
| B — Arcane Convergence | Реактивные глаза, ядро, прожилки, матрица при реальных кастах Thaumcraft/Witchery/Ars | Направление согласовано, реализация/API ещё не подтверждены |
| D — Kinetic Resonance | Накопление физической энергии и сферическая разрядка при успешном melee | R&D, кандидаты K01–K07, Feature OFF / PvP OFF |

## Начать
1. [Единые правила AGENTS](AGENTS.md) и [HERDR_START](HERDR_START.md).
2. B: [спецификация](docs/REACTIVE-ICHOR.md), [архитектура](docs/ARCHITECTURE.md), [методология](docs/METHODOLOGY.md), [skill](.agents/skills/ichor-convergence/SKILL.md), [task](tasks/001-reactive-ichor.md), [статус](work/STATUS.md).
3. D: [пакет кинетики](kinetic/README.md), [skill](.agents/skills/kinetic-resonance/SKILL.md), [решения/gates](kinetic/docs/DECISIONS.md), [статус](kinetic/work/STATUS.md).
4. Общие: [контракт визуального resolver](kinetic/docs/CONVERGENCE-CONTRACT.md), [индекс референсов](references/INDEX.md), [manifest](references/manifest.json), [сверка импорта](work/IMPORT-VALIDATION.md).

## Проверка reference model
```sh
cd kinetic
python3 -m unittest discover -s tests -v
```
Эти тесты проверяют только доменную модель. [Исходники Blockbench и PNG обеих бронь](assets/README.md) уже доступны в репозитории; сверить их с текущей сборкой. Отдельные emissive-маски, игровой код, реальные хуки и видео из Downloads ещё проверить в действующем проекте. Не переделывать базовую броню.

[Первоначальный RFC](docs/KINETIC-RESONANCE-RFC.md) оставлен как исторический источник; активная детализация механики находится в kinetic/docs/.
