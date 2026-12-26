# Исходники Blockbench — Ichor Armor
Владелец предоставил оба файла 27.12.2026. Они сохранены побайтно без редактирования; суффикс (1) у filename пробуждённого убран только в пути Git. PNG — точно декодированные встроенные атласы, не перерисованные изображения. [Manifest](manifest.json) содержит исходные имена и SHA-256.

| Комплект | Исходный Blockbench | PNG | Геометрия/анимации |
|---|---|---|---|
| Обычный | [ichorcloth_armor_full.bbmodel](blockbench/models/ichorcloth_armor_full.bbmodel) | [PNG](blockbench/textures/ichorcloth_armor_full.png) | 601 куб, 37 групп; idle, move, flight |
| Пробуждённый | [awakened_ichorcloth_armor_full.bbmodel](blockbench/models/awakened_ichorcloth_armor_full.bbmodel) | [PNG](blockbench/textures/awakened_ichorcloth_armor_full.png) | 601 куб, 37 групп; idle, move, flight, matrix, pulse, ascension |

## Использование
- Стартовая база для работы через существующий Blockbench MCP. Открывать копию проекта; держать исходный файл неизменным. Сверить с актуальным производственным checkout, не записывать поверх работающей модели без backup. Обе модели GeckoLib Entity, формат Blockbench 5.0, UV/atlas 1024². Геометрия и faces/UV элементов совпадают по порядку, UUID различаются; не переносить UUID костей/анимации между проектами вслепую.
- Для задачи кинетики использовать именно пробуждённый исходник; обычный — база регрессии. Не переделывать существующий силуэт, риг, UV, атлас или golden idle; для B/D использовать общий визуальный контракт.
- У обеих моделей присутствуют группы матрицы; это не подтверждает её runtime-включение в обычной версии. Матрица в обычной версии не показывается согласно спецификации; проверить реальный renderer и visibility.
- Каждая модель содержит один embedded PNG; отдельных emissive masks, runtime exported geo/animation JSON, исходного кода и game tests не предоставлено. Текстуры/маски не считать готовыми к динамическому tint; существующие маски найдены в Studio; использовать [зафиксированный импорт](STUDIO_RUNTIME.md); не генерировать заново. Не выводить фиксированный glow из цветного атласа без проверки.
- Статическая проверка: JSON читается, PNG decode/verify PASS (1024×1024), UUID элементов/групп уникальны, все ссылки outliner и костей анимаций разрешаются. Визуальный рендер в Blockbench и интеграция Minecraft не проверены.
