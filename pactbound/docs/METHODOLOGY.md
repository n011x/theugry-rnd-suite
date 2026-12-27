# Методология разработки · Pactbound / Phase 1

> Политика suite: [ORCHESTRATION](../../shared/ORCHESTRATION.md) — нет фиксированного потолка числа независимых воркеров; Astra 6.3 High непосредственно выполняет 3D/Blockbench/VFX. Исторические назначения моделей/координатора уступают этой политике; технические gates и контракты сохраняются.

## C00 — Discovery / baseline (первый обязательный этап)
- Изучить Common/Studio и фактически установленную версию Minecraft/NeoForge/Java/Ars и аддонов, их лицензии, pack.lock, layering resource packs / renderer, текущие модели и item transforms, GUI textures, native keybinds/input, mana state sources, dynamic labels. Снять реальные screenshots (инвентарь, рука от 1/3 лица, spellbook editor/selector, Scribe's Table, mana states) с версией/GUI scale, baseline FPS/MSPT. Отметить каждую verified native feature и unknown отдельно. Не использовать generated scene как evidence.
- Разделить работы на независимо масштабируемые команды: Astra 6.3 High book/3D/Blockbench/texture/VFX, UI visual, Gemini Neon registry/UI engineering, client engineering, integration и independent QA. Назначить writer конкретных shared render/input файлов, а не ограничивать число воркеров. Scope/lock/commit зафиксировать. Уточнить реальный Blockbench MCP handshake, не менять конфиг.
- C01 и C02 asset work можно вести параллельно после C00; книгами заниматься сразу после native baseline.

## C01 — Registry & UI inventory
- Создать machine-readable glyph map из фактических registries: ID, localized name, category, tier, semantics, enabled/source namespace, native icon path, production sprite, reference, state, fallback. Проверить не только 34 концепта, но весь registry. Имена в docs/GLYPH_MAPPING.md — ориентир, не ручной substitute-ID. Audit enum/type and actual format. Если дополнение не установлено, не создавать fake glyph.
- Ввести один источник истины для icons/state layers/selection. Для saved spells использовать реальное имя и фактически поддерживаемый icon mapping; одинаковый spell icon во всех поверхностях. Не использовать скриншот как атлас или растягивать одну огромную текстуру.
- Проверить support icon size, alpha, texture atlas, localization, scroll and accessibility. Missing/unknown sprite: original native fallback, запись в отчёт, no placeholder on production.

## C02 — Blockbench-first / art production
- Обязательный workflow docs/BLOCKBENCH.md; старт с Novice как pilot. Создать оригинальные masters .bbmodel + 1024×1024 texture, UV and previews. Сначала geometry silhouette, потом материал, проверка углов; подготовка независимых ассетов, registry и UI идёт параллельно; после независимого review пилота разные Astra High воркеры делают Mage и Archmage параллельно той же canonical family. Owner-approved concepts не требуют повторной генерации. Владелец проверяет визуальную точность готового результата на итоговом gate, не блокировать discovery/asset production на повторном утверждении арта.
- UI art из согласованных PNG как reference only: отдельные transparent sprites, alpha/states/backgrounds/vector or pixel editable source, 9-slice/scale only if verified. No baked texts. Светящиеся детали строго контролировать. Разделить frames/selected/unavailable (только real)/empty/fill. Подготовить native-size exports and high-res editable source.
- В каждом случае фиксировать path, input reference hash, output hashes, author, target renderer, native fallback.

## C03 — Integration spike
- Сначала resource pack/model override при технической возможности; если у Ars кастомный item renderer/GUI, узкая client adapter с verified hooks, без обхода native state/input/validation. Не навязывать GeckoLib/новый renderer/шейдер без доказанного ограничения. Не создавать новый игровой предмет и не менять item IDs. Модель в hand/inventory от native display contexts; сохранить glint, animation/open state только если реально supported.
- Проверить exact sync/input/tooltip/validation/visibility, resource reload; read-only mana event consumption. Ichor Convergence владеет cast handler; Pactbound только визуально отображает подтверждённые данные. Никакого client classloading на dedicated server.
- Доказать независимый revert исходных ресурсов/overlay и совместимость с текущими HUD. Продолжить при неполном окружении только master assets/документацию, runtime остаётся NOT VERIFIED.

## C04 — Full implementation
- Scoped changes and commits in actual Common/Studio conventions. Реальные команды Gradle/CI после inventory, не выдумывать команды. Tests before behavior-affecting hook. Asset path/namespace/alpha/UV checks, complete registry coverage, no missing textures, screen flow and GUI scale. Preserve blend/depth/scissor; cache textures, no extra network packets or ticking for static art.
- Independent code/asset review, test screenshot/video matrix from docs/ACCEPTANCE.md. Fix specific defects, re-run affected tests and regression; no claim of build without actual build.

## C05 — RC / QA / release
- Compare native vs restock baseline. Dedicated server + 2 clients, mana, spells, unlocks, saved state remain identical. Verify Iris/Sodium and existing THEUGRY UI, Sanguine, Ichor, Kinetic, Veloci, World Alerts in actual installed profiles. FPS/TPS/MSPT and traffic baseline + result. No production change.
- Produce candidate jar/resource pack only when actual integration supports it, build hash, commit, actual reproduce commands, file manifest and rollback steps; owner visual review then Common release gate. Status/evidence in work/STATUS.md, only PASS claimed with evidence.
