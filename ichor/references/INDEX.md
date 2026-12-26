# Общий индекс референсов — Ichor + Kinetic
Дата обновления: 27.12.2026. 20 уникальных WebP (13 из архивов, 7 новых; два свежих повтора исключены); один SVG. [Manifest](manifest.json) — SHA-256, происхождение, aliases. Дубликаты не хранятся повторно.

**Исходная геометрия:** [две предоставленные Blockbench-модели + текстуры](../assets/README.md); сверить с фактическим рабочим проектом. Не реконструировать по AI-арту.

**Приоритет**: фактическая утверждённая рабочая модель/UV/текстура → принятые спецификации → рекомендованные арт-листы → альтернативы/исторические листы. Концепт не равен готовому 3D, VFX или согласованному балансу. Явного отдельного подтверждения выбора всех новых листов не найдено, поэтому primary — рекомендуемый рабочий ориентир для ревью, не новый owner GO.

## Новые ориентиры
| Файл | Назначение |
|---|---|
| [kinetic/primary/armor-energy-states.webp](kinetic/primary/armor-energy-states.webp) | Kinetic — предлагаемый базовый лист фаз: idle, 25%, 55%, ready, armed, cooldown. Проценты/свечение художественные, не runtime параметры. |
| [kinetic/alternatives/discharge-training-target.webp](kinetic/alternatives/discharge-training-target.webp) | Kinetic — альтернатива: тренировочная цель, фазы и читаемость. |
| [kinetic/alternatives/discharge-zombie.webp](kinetic/alternatives/discharge-zombie.webp) | Kinetic — альтернатива: ракурс/реальное окружение, зомби. Не смешивать с основным эффектом автоматически. |
| [kinetic/primary/discharge-storyboard.webp](kinetic/primary/discharge-storyboard.webp) | Kinetic — предлагаемый основной storyboard: sword impact → compression → объёмная сферическая мембрана → dissipation. Не подтверждает игровые тайминги. |
| [ichor/primary/arcane-state-sequence.webp](ichor/primary/arcane-state-sequence.webp) | Convergence — golden idle → actual Thaumcraft → stabilization. Цвета аспекта иллюстративны; матрица следует спецификации. |
| [ichor/alternatives/violet-ascension.webp](ichor/alternatives/violet-ascension.webp) | Ichor — альтернативный арт; материал/силуэт только как сравнение. Не использовать фиолетовый idle и новую матрицу. |
| [kinetic/primary/vfx-engineering.webp](kinetic/primary/vfx-engineering.webp) | Kinetic — предлагаемый engineering-лист оболочки, волокон, локальной оптики и многовидовой геометрии; не готовый шейдер, не budget. |
| [Техническая схема оболочки](technical/kinetic-shell.svg) | Схема из Kinetic ZIP; ориентир для volume, не финальный арт. |

Повтор `Combining_armor_concept_references_8087e9a4 (2).webp` идентичен прежнему (1); повтор листа energy states (1) совпадает с основным. Оригинальные имена сохранены в manifest. Не брать из картинок неверные медальоны/порядок, золотой trim всегда золотой; не превращать кинетику в постоянный фиолетовый каст. Геометрия матрицы 8 медальонов по [спецификации](../docs/REACTIVE-ICHOR.md), правила одновременных эффектов по [контракту](../kinetic/docs/CONVERGENCE-CONTRACT.md).

## Исходные 13 референсов (без изменений)

Скопированы неизменённые байты из пользовательских вложений, не из локальных Downloads. Дубликаты по SHA-256 не сохранялись повторно. Источник истины для реального силуэта: актуальные Blockbench-скриншоты 02.37.41–02.38.09; художественные арты — размещение энергии и визуальные состояния; старый арт матрицы — структура, не заменять утверждённые шесть символов. Сингулярность/книга — последнее изменение; на старых изображениях возможен куб.

| Оригинал | Файл в репозитории | SHA-256 | Примечание |
|---|---|---|---|
| Снимок экрана 2026-12-23 в 02.37.41.webp | [references/blockbench/Снимок экрана 2026-12-23 в 02.37.41.webp](blockbench/%D0%A1%D0%BD%D0%B8%D0%BC%D0%BE%D0%BA%20%D1%8D%D0%BA%D1%80%D0%B0%D0%BD%D0%B0%202026-12-23%20%D0%B2%2002.37.41.webp) | `e13f4ee01c525be5ba8d4cab4881cfaecc615a8e339a8cb125ea30203d2ca416` | Исходный WebP из чата |
| Снимок экрана 2026-12-23 в 02.37.54.webp | [references/blockbench/Снимок экрана 2026-12-23 в 02.37.54.webp](blockbench/%D0%A1%D0%BD%D0%B8%D0%BC%D0%BE%D0%BA%20%D1%8D%D0%BA%D1%80%D0%B0%D0%BD%D0%B0%202026-12-23%20%D0%B2%2002.37.54.webp) | `4418322607d3ac87494e4a37752ff1b275bd6db1b7a58a1d1211f4c6c1f175d9` | Исходный WebP из чата |
| Снимок экрана 2026-12-23 в 02.38.02.webp | [references/blockbench/Снимок экрана 2026-12-23 в 02.38.02.webp](blockbench/%D0%A1%D0%BD%D0%B8%D0%BC%D0%BE%D0%BA%20%D1%8D%D0%BA%D1%80%D0%B0%D0%BD%D0%B0%202026-12-23%20%D0%B2%2002.38.02.webp) | `2f247b4a34230fd00ba809b1f10b8dc51f3572890947fa93828dca58f1a9bb01` | Исходный WebP из чата |
| Снимок экрана 2026-12-23 в 02.38.09.webp | [references/blockbench/Снимок экрана 2026-12-23 в 02.38.09.webp](blockbench/%D0%A1%D0%BD%D0%B8%D0%BC%D0%BE%D0%BA%20%D1%8D%D0%BA%D1%80%D0%B0%D0%BD%D0%B0%202026-12-23%20%D0%B2%2002.38.09.webp) | `7cb11747d44b8026c9698090faa2ad1b6267450ce9d47dccb81bd9b900c606c6` | Исходный WebP из чата |
| Combining_armor_concept_references_8087e9a4 (1).webp | [references/concepts/Combining_armor_concept_references_8087e9a4 (1).webp](concepts/Combining_armor_concept_references_8087e9a4%20%281%29.webp) | `fc41b64f7c4753bf45c8cf74473833a1774c6ab53495cf89f5dbf4e0c8cca8cd` | Исходный WebP из чата |
| Combining_armor_concept_references_8087e9a4.webp | [references/concepts/Combining_armor_concept_references_8087e9a4 (1).webp](concepts/Combining_armor_concept_references_8087e9a4%20%281%29.webp) | `fc41b64f7c4753bf45c8cf74473833a1774c6ab53495cf89f5dbf4e0c8cca8cd` | Дубликат; байты идентичны |
| Create_Minecraft_armor_icon_sprites_98986607.webp | [references/concepts/Create_Minecraft_armor_icon_sprites_98986607.webp](concepts/Create_Minecraft_armor_icon_sprites_98986607.webp) | `dbc5243087486210a85d5222f5c448bde3f6a5c5d399254a0e5c92bbfdbb3a40` | Исходный WebP из чата |
| Create_armored_character_turnaro…_c83e7677 (1).webp | [references/concepts/Create_armored_character_turnaro…_c83e7677 (1).webp](concepts/Create_armored_character_turnaro%E2%80%A6_c83e7677%20%281%29.webp) | `5c341f41d2aa84083d83acef85391c71c4d73958d5cbf82cd378c295b033f1e3` | Исходный WebP из чата |
| Minecraft_armor_VFX_concept_sheet_4993011f.webp | [references/concepts/Minecraft_armor_VFX_concept_sheet_4993011f.webp](concepts/Minecraft_armor_VFX_concept_sheet_4993011f.webp) | `0ba0ca94116827eb90b2a58ff83d2a79df43eb059f3321522507745725ba179f` | Исходный WebP из чата |
| Minecraft_armor_VFX_concept_sheet_f0f28977.webp | [references/concepts/Minecraft_armor_VFX_concept_sheet_f0f28977.webp](concepts/Minecraft_armor_VFX_concept_sheet_f0f28977.webp) | `6e7ba1e1180432b6181f9d90ddadd80795e0fa4d4fd82ec88119c029feb5d18d` | Исходный WebP из чата |
| Refine_Ichor_Matrix_reference_sheet_653c2173 (1).webp | [references/concepts/Refine_Ichor_Matrix_reference_sheet_653c2173 (1).webp](concepts/Refine_Ichor_Matrix_reference_sheet_653c2173%20%281%29.webp) | `98b71a121da75ca4d73a4df266bb2cc9a3e3612078f3901827f52dfd9b5d077f` | Исходный WebP из чата |
| Refining_Minecraft_armor_design_…_727881e5 (1).webp | [references/concepts/Refining_Minecraft_armor_design_…_727881e5 (1).webp](concepts/Refining_Minecraft_armor_design_%E2%80%A6_727881e5%20%281%29.webp) | `e61575ab6b763b0c6f4155671d4fad12893190b597bb3504f9900a1a1e7bbbd5` | Исходный WebP из чата |
| Снимок экрана 2026-12-23 в 02.12.45.webp | [references/details/Снимок экрана 2026-12-23 в 02.12.45.webp](details/%D0%A1%D0%BD%D0%B8%D0%BC%D0%BE%D0%BA%20%D1%8D%D0%BA%D1%80%D0%B0%D0%BD%D0%B0%202026-12-23%20%D0%B2%2002.12.45.webp) | `18abf90a49a9add42fc7be10454ef55b3e7c7f38bb1f298f74d90666efad3d21` | Исходный WebP из чата |
| Снимок экрана 2026-12-23 в 02.12.59.webp | [references/details/Снимок экрана 2026-12-23 в 02.12.59.webp](details/%D0%A1%D0%BD%D0%B8%D0%BC%D0%BE%D0%BA%20%D1%8D%D0%BA%D1%80%D0%B0%D0%BD%D0%B0%202026-12-23%20%D0%B2%2002.12.59.webp) | `0fd3bcdbfe93455f0935ed242c725b3729c5dcb9bc6c2348ebb4b5c51effcb57` | Исходный WebP из чата |

## Импорт из ~/Downloads на устройстве пользователя (ещё не получены)

- Финальные видео: Ichor Matrix Idle, Flight, Ascension, Cloth Dynamics и новые VFX-концепты по Thaumcraft/Witchery/Ars Nouveau, если уже сгенерированы.
- Финальные технические развёртки обеих бронь, плаща, исправленная матрица и иконки, если в Downloads имеются более поздние утверждённые версии. Не замещать приложенные файлы устаревшими.
- Фактические .bbmodel, текстуры, эмиссивные слои брать из существующего рабочего проекта, не из AI-арта.
- Составить локальный manifest: имя, назначение, дата, относительный путь и SHA-256. Копировать только согласованные материалы; крупное видео — по политике хранения проекта. Не коммитить промежуточные генерации без необходимости.

Порядок авторитетности: текущая модель/утверждённая конструкция → утверждённый арт энергии и маски → техническая разбивка матрицы → видео (только динамика). Новая правка неверных символов и orientation зафиксирована в [docs/REACTIVE-ICHOR.md](../docs/REACTIVE-ICHOR.md).
