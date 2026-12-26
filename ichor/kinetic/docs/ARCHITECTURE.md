# Эскиз архитектуры и интеграционные контракты
**Не названия Minecraft API.** Все имена ниже — внутренние концептуальные контракты; точные классы, события, регистрация и mixin потребуют discovery. Версия стека из истории проекта, не повторно проверенная: 1.21.1 / NeoForge 21.1.268 / Java 21 / GeckoLib 4.9.6 / Sodium + Iris. Фактический код и commit обязательны до реализации.

## Разделение
```mermaid
flowchart TD
 D[Подтверждённое входящее damage] --> A[Проверка сета и классификация]
 A --> R[Server reserve state]
 K[Клиент: bind arm / cancel] --> V[Проверка отправителя и rate limit]
 V --> R
 H[Подтверждённый первичный melee] --> T[Atomic consume]
 R --> T
 T --> P[Server target policy / damage / knockback]
 T --> S[Snapshot + release event]
 R --> S
 S --> C[Client state cache]
 M[Convergence magic state] --> L[Visual resolver]
 C --> L
 C --> B[One client burst renderer]
 L --> E[Emissive + HUD]
```

- Core: независимый от платформы state machine, clock=server ticks, ограниченный E, скользящее окно, nonce/revision, cooldown, fail closed. Модель на Python в prototype — смысл переходов, не runtime-реализация. Java ядро — переносить с тестами, не транслировать вслепую.
- Adapter: формирует валидированный входящий hit после финального урона; отдельно подтверждённый первичный melee. Прямой/истинный источник, владелец, damage tags, shield/absorption, отменённый результат, дата и provenance. Исключить все вторичные damage, включая KineticBurst любых игроков, sweeping, AoE, проки и магические melee. Не начислять на клиентском событии, раннем attack intent или предполагаемом damage. Если точного уникального ID нет, adapter должен предоставить доказуемую once-per-hit границу: не дедуплицировать по одному tick (две реальные атаки допустимы) и не слушать несколько стадий без корреляции.
- Server state: UUID player + generation/session; charge_milli, phase, window contributions, arm_deadline, cooldown_deadline, revision, request limiter, bounded event-dedup. Сброс E и взвода по lifecycle; до истечения cooldown хранить expiry в session TTL даже при отсутствии игрока/смене измерения. Прототип не сохраняет E на диск. Проверить безопасную политику остановки сервера до релиза.
- Target resolver: query живых существ в AABB вокруг зафиксированного центра торса, затем точная дистанция до согласованной точки hitbox, LOS/raycast и permission в том же dimension; дедуп UUID, детерминированный порядок ближайшие → стабильный ID; primary при разрешении включается первым и занимает одно место лимита. До непосредственного damage повторная проверка разрешения, alive и world. Владельца исключить, PvP off исключает всех игроков; pets/team/friendly согласно реальным сервисам, не обходить claim/PvP/босс-иммунитеты. При неизвестной политике в защищаемом контексте — пропустить эффект. Не force load чанки. 
- Выпуск: server-thread transaction / serialization, full-set и alive/dimension проверяются на момент валидного primary hit; guard phase ARMED and tick before deadline. Установить E=0, cooldown_deadline, consumed nonce и новую revision **до** отправки эффекта и вызова damage; повторный callback не может повторить release. Зафиксировать immutable event со стартовой позицией, dimension, release ID и tick. Кандидат — одна AoE выборка на сервере мгновенно, максимум один импульс на цель. В идеале производить после критической стадии damage вне рекурсивного обработчика (в том же tick через очередь сервера), разовый ID. Если цель исчезла/правила изменились, пропустить её, не refund и не запускать новую волну. Урон вторичный с явным источником/provenance, не получает множители базового melee, sweeping или crit, не питает саму механику; уважает штатную защиту цели. Не обходить invulnerability frames; если движок подавляет бонус primary, документировать и балансировать безопасно (не менять глобальные i-frames).
- Knockback: ограниченное горизонтальное смещение от центра, zero distance → безопасное направление или отсутствие толчка, не применять к запрещённой/неуязвимой цели без явной политики. Никакой velocity injection от client. Контроль толпы только при реально разрешённом эффекте.
- Startup: серверная проверка профиля (конечные числа, допустимые диапазоны, положительные сроки, лимиты), выключить механику при несовместимых обязательных hooks, логировать один раз. Не hot reload активный профиль без определённой политики; в staging reset reserve+arm, retain cooldown.
 
## Сеть (логический контракт, не wire schema)
| Сообщение | Направление | Поля и политика |
|---|---|---|
| ArmIntent | C→S | action ARM/CANCEL; session sequence для dedup; sender из соединения; не принимать charge, flags, target, damage, world, позицию или клиентское время |
| OwnerSnapshot | S→C | generation, revision, phase, E, cap, server tick, arm/cooldown expiry; hydration login, equip, разовые переходы, недорогие объединённые обновления |
| ObserverSnapshot | S→C | tracked entity identity + generation, revision, phase, quantized E (0–100), server tick, validity; start/stop tracking |
| ReleaseEvent | S→C | actor identity, dimension, unique release ID, start tick, immutable finite center, radius, profile version, deterministic cosmetic seed; только текущим tracking players + owner |

Каждое сообщение ограниченного размера, cap/range checked; compatibility handshake или opt-in channel существующего мода по фактической схеме. Не доверять клиенту даже при модифицированном клиенте. Заряд authoritative; HUD интерполирует target E только визуально, никогда не выдаёт READY раньше серверного состояния. Старые revision/generation игнорировать; release id dedup bounded TTL; при tracking late join получить snapshot без повторного проигрывания старого burst. Анализ реального механизма tracking и ограничений дистанции/размера пакетов. Отсутствие клиента с опциональным шейдером не влияет на урон. На высоком ping клиент не генерирует волну заранее; по серверному подтверждению начинает с визуальной фазы не старше TTL, stale burst отбрасывает. Snapshot и release независимы от порядка доставки. По world change/untrack очистить кеш и VFX. При изменении dimension stale event игнорировать.

## Наблюдаемость
Локальный debug (OFF, не PII): counters eligible/rejected reason, received final HP, award E, duplicate, ready, arm accept/reject, burst, eligible/affected targets и skipped reasons, snapshot counts, timings. Агрегировать, не спамить на каждое событие в production. Один sampling trace с correlation ID в локальном тесте показывает hit→charge→arm→consume→AoE→network. Не писать личные данные и координаты игроков в публичные логи.

## Безопасность и совместимость
- Отключение feature flag прекращает выдачу E, arm и release, очищает visual cache; existing armor/magic остается рабочим.
- Не каждый hit = квалификация: проверять исходный фактический источник, валидную цель, permissions, нулевой и отменённый damage. Нет charge от shield/full cancel или взрыва/падения, нет взаимодействия с velocity от ParCool/Veloci. Магические posohи не считаются мечом только потому, что held item.
- Не вводить новый renderer глобально, не менять FOV, не требовать shaderpack; Rift/refraction опционален через подтверждённый API, не перехватывать общий framebuffer небезопасно. Никакого native зависимого эффекта, который нельзя отключить на macOS.
- Отмена mod unload/disable и rollback: feature OFF + очистка состояний, откат только выделенного коммита, совместимый world save; без миграции предметов. Старый клиент по проверенным правилам совместимости (если мод обязателен, ясная версия/отказ соединения, не silent failure).

## Первая задача discovery (артефакт)
Таблица source path + symbol + commit + stage + authority + evidence для: точной проверки full-set, позднего входящего урона, primary melee без sweep, прямого/владельца источника, canceled/final damage, scheduler, damage attribution, дружбы/claims/PvP, LOS, tracked sync, visual layer, optional Iris, текущего маппинга матрицы. Если любой обязательный hook не доказан, BLOCKED и безопасный вариант без этой интеграции; не подменять отсутствие API собственным новым damage pipeline. 
