# Blockbench production method — три гримуара (mandatory)

> Политика suite: [ORCHESTRATION](../../shared/ORCHESTRATION.md) — нет фиксированного потолка числа независимых воркеров; Astra 6.3 High непосредственно выполняет 3D/Blockbench/VFX. Исторические назначения моделей/координатора уступают этой политике; технические gates и контракты сохраняются.

**Source of truth**: references/approved/01-grimoire-progression.png (owner approved, 27.12.2026). Использовать существующий Blockbench MCP уже применявшийся в THEUGRY. Дополнительно изучить https://github.com/n011x/theugry-armor-builder (AGENTS.md, skill, methodology) и применить производственный цикл, но не копировать броневой rig. Реальная vanilla/Ars model origin, display contexts и renderer важнее предположений с концепт-листа.

## B0. Native audit
Установить точные имена/IDs трёх книг в установленном моде, ресурс/renderer и текущий model format, texture dimensions, coordinate/pivot conventions, closed/open states, animation and glint. Проверить существующие resource pack layers. Снять сравнимые native front/back/spine/top/3⁄4 + inventory/hand/third person screenshots. Исходную модель только читать; дизайн создаётся в отдельных проектах. Если exact native format unknown, не навязывать формат экспорта/библиотеку.

## B1. Novice pilot
- Открыть сам одобренный PNG, разобрать силуэт, обложки, корешок, блок страниц, застёжки, углы и символы. Сохранять voxel geometry, не плоскость с нарисованной псевдоглубиной. Не переносить генерированный board как texture. Использовать отдельные детали там, где нужен реальный объём.
- Создать отдельный Blockbench master project (file names: novice_spell_book.bbmodel, mage_spell_book.bbmodel, archmage_spell_book.bbmodel; внутренние названия файлов, не registry IDs). Согласовать units/origin and transforms с настоящим item renderer. L0 blockout → L1 geometry layers → L2 UV → L3 original pixel paint and compatible emissive layer. Кости только когда нужны реальные движения.
- Для каждого tier master texture 1024×1024 (из ранее утверждённого art target); actual game asset resolution/export — по verified native constraints, сохранить editable master. Делать UV по деталям, проверять швы, orientation/texel density, extrusion, stretched/mirrored faces, z-fighting, transparency, texture alpha. Emissive отдельной маской при наличии supported rendering, fallback без emissive; без нового gameplay/lighting hook.
- Новичок: старая кожа, скромная пурпурная печать, тёмное/потускневшее железо. Сохранить читабельность при уменьшении. Реальный вид front/back/spine/3⁄4; размеры согласовать на основе относительных пропорций и native item transform, не слепо брать старые надписи в пикселях/voxels.
- Review визуального пилота в Blockbench MCP: равный масштаб/свет, сравнение с рефом, front/back/side/top/3⁄4. Зафиксировать отличия и объяснить, особенно если концепт неоднозначен. Коррекция после review, затем тиражирование, не просто recolor.

## B2. Two higher tiers
Mage: усиленная серебряная конструкция, чётко отдельная геометрия каналов/накладок; Archmage: рельефный сложный верх, фиолетовое ядро и усиление металла, без перегруза. Сохранить общий силуэт книги, читаемую прогрессию уровня и native hand/inventory scale. Сборка отдельных editable .bbmodel, исходные текстуры и preview для каждого.

## B3. Production outputs
Рекомендуемая структура (действующие правила Common/Studio имеют приоритет):
- assets-source/books/{novice,mage,archmage}/ — .bbmodel, master RGBA PNG, UV/texture editable layers and optional emissive master; не хардкодить локальные абсолютные пути.
- evidence/books/{novice,mage,archmage}/ — 4–5 ракурсов без искажений, native comparison, in-game shots after integration.
- assets/ — только exported native model/texture/render resources with verified IDs, correct texture paths. Icons at actual inventory rendering/native resolution. Не экспортировать неподдерживаемый формат и не придумывать Mojang/Ars IDs.
- manifest: actual game item ID → source model → atlas/texture → runtime asset → actual renderer → tested contexts → SHA-256.

## B4. Integration acceptance
Проверить инвентарь/руку 1st & 3rd/left & right hand, hotbar, dropped item, item frames and GUI (только если native actual contexts). Correct scale/orientation, UV, materials, emissive, glint, offhand, enchant/name, resource reload, item observed by second player. При реальном open/close состоянии сохранить/проверить анимацию; не добавлять её, если это new gameplay. Никаких игровых тестов не считать пройденными по Blockbench preview alone. 
Если MCP/runtime unavailable, записать blocker, продолжить независимые UI/registry этапы и master asset planning. Не заменять рабочее соединение несанкционированным плагином.
