# План работ / gates
| Этап | Ответственный | Выход и критерий перехода |
|---|---|---|
| 000 Discovery | Gemini, Astra review | отчёт с фактическими commit/API, состояние Convergence/Armory, риски, реальная модель и медиа, список решений K01–K10; не меняет игру |
| 010 Visual prototype | Astra High | 4–5 фаз брони, оригинальная сфера в техрефах/демо, взгляд из 1/3 лица, low/high варианты; не изменяет существующую модель |
| G1 | Иван / Влад | согласование правил K01–K07, чисел только staging, visual direction; зафиксировать запись DECISIONS |
| 020 Core | Gemini | Java доменное ядро и адаптеры с доказанными hooks, feature OFF, контрактные тесты, отсутствие изменений base armor stats |
| 030 Render and assets | Astra + Gemini | Astra VFX/Blockbench, Gemini integration; snapshot resolver, baseline/LOD/cleanup, shader optional, контроль Convergence |
| 040 Integration | Gemini, Astra review | локальный сборочный artifact, dedicated server + два клиента; все P0, тесты нагрузки, скриншоты/видео. Не запускать Git production deploy |
| G2 | Иван / Влад | профиль баланса, acceptance art, known issues, согласование включения в modpack |
| 050 Release candidate | Gemini | отдельная ветка/PR, версия, notes, rollback. Только после разрешения публикация |

## Правила делегирования
Astra — единственный owner текущих художественных масок/эффекта и orchestration; Gemini — owner runtime source, тестов, repo/doc, совместимости. Параллельные worktree разрешены, но не два агента на один mod file; общий контракт через reviewed commits. Артефакты каждого воркера и связь с критериями ACCEPTANCE. При отсутствии инструмента/хука — блокер, не галлюцинация.

## Шаблон задания worker
Scope и branch; ссылки на согласованные доки, конкретные критерии; подтвердить baseline до изменения; файлы, не изменяемые; результат (diff, short notes, tests+logs); запросить следующее решение только если реально блокирует. Состояние progress обновлять в work/STATUS.md. 
