# План работ / gates

> Политика suite: [ORCHESTRATION](../../../shared/ORCHESTRATION.md) — нет фиксированного потолка числа независимых воркеров; Astra 6.3 High непосредственно выполняет 3D/Blockbench/VFX. Исторические назначения моделей/координатора уступают этой политике; технические gates и контракты сохраняются.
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
Astra 6.3 High — художественная команда, непосредственно выполняющая 3D/Blockbench/VFX; Gemini Neon — инженерная команда runtime, integration, QA. Действующий координатор Влада распределяет независимые tickets без фиксированного числа воркеров. Один writer на конкретный конфликтующий файл/открытый проект на время изменения; shared contract — reviewed commits. Артефакты каждого воркера связаны с критериями ACCEPTANCE. При отсутствии инструмента/хука — конкретный blocker.

## Шаблон задания worker
Scope и branch; ссылки на согласованные доки, конкретные критерии; подтвердить baseline до изменения; файлы, не изменяемые; результат (diff, short notes, tests+logs); запросить следующее решение только если реально блокирует. Состояние progress обновлять в work/STATUS.md. 
