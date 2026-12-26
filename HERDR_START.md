# HerdR — одна точка старта
Передай этот файл действующему оркестратору разработки Влада. Не создавай второй orchestrator, если текущий Common уже запущен.

## 00. Baseline и контракт
1. Прочитать AGENTS.md, STATUS.md, shared/CONTRACTS.md, shared/BALANCE_CANDIDATES.md, MANIFEST.json. Убедиться в доступности Common/Studio и локальном checkout; зафиксировать точные SHA, lock, Java, NeoForge, GeckoLib, Sodium/Iris, профиль тестирования и действующий release process. Найти существующий Code/Blockbench MCP и AI/design skills, не переустанавливать без необходимости. 
2. Установить статус Phase 1 Sanguine по актуальной ветке и отчету; не запускать снова. Прочитать актуальную методологию armor-builder; сохранённые снимки B/D — fallback. Импортировать существующие 10 PNG из Studio в рабочую копию (см. ichor/assets/STUDIO_RUNTIME.md), сравнить их с реальным текущим runtime до использования.
3. Создать из проверенного baseline отдельные ветки/worktree: rnd/sanguine-phase2, rnd/ichor-convergence, rnd/pactbound-visual, rnd/kinetic-resonance или существующие эквиваленты. Не трогать активные ветки. Один общий integration owner и реестр занятости общих файлов. 
4. Планировать реальные worker packets: Astra High для сложной архитектуры, 3D, Blockbench/VFX; Gemini Neon для engineering, integration, тестов и review; применить фактически доступные worker profiles. Не имитировать делегирование. Проверить skills внутри каждого модуля.

## A — только Sanguine Phase 2
Открыть sanguine-phase2/README.md, AGENTS.md, docs/PHASE_2_ABILITY_SELECTOR.md и две canonical reference. Phase 1 — read-only dependency. До Stage 09 (+10 если в scope) и отдельного Phase 2 GO — исследование фактического каталога способностей, key conflicts, client/render contracts и изолированный UX sandbox; не внедрять в рабочую ветку. После gate — Stage 11+ по spec. Оба режима HORIZONTAL/RADIAL в одной сборке; горизонтальные blood drops в обоих; один каталог и состояния, 2 quick slots, contextual native main skill RMB, hold/release select not cast. Не добавлять баланс. A/B тест с владельцем, серверный blood/cooldown остаётся authoritative.

## B — Ichor Convergence
Открыть ichor/AGENTS.md, HERDR_START.md, docs/REACTIVE-ICHOR.md, docs/ARCHITECTURE.md, tasks/001-reactive-ichor.md, references/INDEX.md, assets/README.md. Зафиксированные два оригинальных .bbmodel + UV/атласы 1024². Магический реактивный визуал без боевых бонусов; сохранить idle gold, canonical armor, матрицу только awakened; фиолетовый cast, соответствующие фактическому vis каналы, приоритеты/возврат к idle, состояние удалённых игроков. Не менять магические механики, ID или stats. Проверить реальные cast hooks и маски, совместный B/D visual resolver.

## C — Pactbound Phase 1 visual
Открыть pactbound/AGENTS.md, prompts/START.md, docs/SCOPE.md, BLOCKBENCH.md, GLYPH_MAPPING.md, ACCEPTANCE.md. C00: реальный registry/source/screenshots; C02 и следующие только после discovery. Три отдельные editable .bbmodel, Novice → Mage → Archmage, штатные ID и свойства. Все 7 approved PNG, включая финальные editor/HUD. Реальная покрываемость глифов, состояние селектора, HUD нижний левый угол, native controls, стоимость заклинаний без изменений. Не начинать phase 2 pact mechanics, не расширять общий UI redesign.

## D — Kinetic Resonance
Открыть ichor/kinetic/AGENTS.md, HERDR_START.md, docs/DESIGN.md, DECISIONS.md, BALANCE.md, VFX.md, CONVERGENCE-CONTRACT.md, ACCEPTANCE.md, tasks/ROADMAP.md. D discovery и изолированный prototype параллельно B, интеграция только после B contract verified. Данные/числа из config/kinetic-profile.proposed.json — временный тестовый профиль; K01–K07 и release gates отдельно. PvP OFF, feature OFF, post-mitigation hostile melee incoming, full awakened set, server authoritative charge/release, strict single release/target, no block damage. Отдельный контроллер механики, не второй renderer. Visual: gold/violet energy geometry, 1050ms по candidate; клиент не решает damage. 
## Общие критерии
- Реальный compile/build, dedicated server без client-only classes, test client и remote player, совместимость, keybind conflicts, UI scale, ресурс reload, performance baseline FPS/MSPT, network and security, lifecycle/rollback.
- Проверить отдельно каждую feature flag (в том числе комбинации B+D и A+C), no duplicate input, no double damage/casts. Не менять global profile, данные, production. 
- Вести evidence и acceptance отдельно по A/B/C/D, фиксировать commits and commands, PASS/FAIL/NOT VERIFIED. Отдельное подтверждение владельца для каждого release. Python reference tests не равны реальному Minecraft.
