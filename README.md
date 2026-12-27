# THEUGRY — R&D Suite
Единый комплект четырёх независимых направлений в существующую экосистему THEUGRY. Это комплект разработки, а не четыре готовых JAR и не production checkout.

**Единственная точка запуска для HerdR:** [HERDR_START.md](HERDR_START.md).  
[Правила агентов](AGENTS.md) · [Статус и ворота](STATUS.md) · [Оркестрация без лимита воркеров](shared/ORCHESTRATION.md) · [Общие контракты](shared/CONTRACTS.md) · [Предварительный баланс](shared/BALANCE_CANDIDATES.md) · [Инвентарь и происхождение](MANIFEST.json).

| Поток | Содержание | Начало |
|---|---|---|
| A — Sanguine Ascension (Phase 1 + Phase 2) | Phase 1: зафиксированный Stage 01 checkpoint для продолжения; Phase 2: селектор, кровь, быстрые ячейки | [A1 checkpoint](sanguine-phase1/SUITE_CHECKPOINT.md) · [A2](sanguine-phase2/README.md) |
| B — Ichor Convergence | Реактивный визуал обычной и пробуждённой брони, существующие Blockbench masters | [B](ichor/README.md) |
| C — Pactbound Phase 1 | Ресток книг Ars Nouveau, глифов, UI/HUD, без изменения магии | [C](pactbound/README.md) |
| D — Kinetic Resonance | Отдельная механика накопления/разрядки пробуждённого ихора, общая визуальная инфраструктура с B | [D](ichor/kinetic/README.md) |

Модели, утверждённые концепты и методологии находятся внутри; зависимость от реальных Common/Studio и исходников установленных модов намеренная. Действующие 10 runtime PNG из Studio найдены, но их байты не перенесены в этот комплект: [путь, зафиксированная ревизия и импорт](ichor/assets/STUDIO_RUNTIME.md). Не генерировать их с нуля. 
Phase 1 включена как снимок существующей ветки, не отдельная разработка и не завершённый релиз. Активный owner продолжает исходную ветку, сверяет актуальный head и не начинает Stage 00 заново. Не нужно передавать дополнительные ZIP. Передать ссылку на этот репозиторий агенту с доступом к нему и существующим рабочим checkout. Находясь в корне, прочитать HERDR_START.md и следовать правилам фактического Common. 
