# HERDR / THEUGRY — запуск B + D

> Политика suite: [ORCHESTRATION](../shared/ORCHESTRATION.md) — нет фиксированного потолка числа независимых воркеров; Astra 6.3 High непосредственно выполняет 3D/Blockbench/VFX. Исторические назначения моделей/координатора уступают этой политике; технические gates и контракты сохраняются.

> Unified suite: run via [root dispatcher](../HERDR_START.md). This is a scoped worker packet, not a separate orchestrator. Root balance/gates and shared contracts apply.

Открой корневой AGENTS.md и оба skills, единый индекс референсов; в действующем Common/TheUgry установи точный baseline, версии, состояние текущей брони и исходников. Проект уже работает: этот репозиторий — общий handoff, не замена рабочего Common. Если задача назначена ведущим оркестратором четырёх R&D-потоков, исполняй только B/D и не запускай другие потоки повторно.

## B — Ichor Convergence
Работай по [задаче 001](tasks/001-reactive-ichor.md), [спецификации](docs/REACTIVE-ICHOR.md) и [методологии](docs/METHODOLOGY.md). Astra 6.3 High непосредственно выполняет 3D/Blockbench, текстуры и VFX, художественное ревью; Gemini Neon ведёт engineering/QA. Масштабировать задачи по общей политике без заранее заданного потолка. Backup, контроль 1024, пиксельной фактуры и золотой матрицы. Вертикальный срез Thaumcraft, потом Witchery и Ars. Не вводить кинетический урон внутри B. Реальная проверка клиента и обновление work/STATUS.md.

## D — Kinetic Resonance
Назначь [work order D](kinetic/HERDR_START.md) в другом worktree. Параллельно с B разрешены discovery, VFX/арт и модель. Не включать реальное игровое поведение без согласования [K01–K07](kinetic/docs/DECISIONS.md). Используй [новые референсы](references/INDEX.md) и прототип, не генерируй всё заново. Согласуй [контракт B/D](kinetic/docs/CONVERGENCE-CONTRACT.md) до интеграции; D после подтверждённого B, без второго renderer.

Координируемый writer конкретных shared-файлов/открытых Blockbench projects, независимые проекты и worktrees параллельны, независимые проверки, без production release. Отчёт: реальные коммиты, хуки, blockers, статус каждого потока и пройденные тесты; только доказанные результаты.
