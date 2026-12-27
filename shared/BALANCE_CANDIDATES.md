# Реестр предварительного баланса
27.12.2026 — владелец разрешил выбрать предварительный баланс для разработки, сообщать решения; финальную балансировку позднее обсуждаем отдельно. Значения ниже — test candidates, **не** production approval или разрешение обходить gameplay gates.

| ID | Решение | Статус |
|---|---|---|
| BAL-A1 | Phase 1 Sanguine: сохранены исходные решения D01–D11 и предварительный профиль из [HANDOFF](../sanguine-phase1/docs/HANDOFF.md) / [DECISIONS](../sanguine-phase1/docs/DECISIONS.md) | не пересогласовывать, не менять до балансировки; отсутствующие подтверждения явно blocked |
| BAL-A | Phase 2 Sanguine не изменяет кровь, damage, cooldown, tier и механику Phase 1; только UI/inputs | сохранить verified baseline |
| BAL-B | Ichor Convergence только реагирующий визуал; 0 новых боевых бонусов | сохранить baseline |
| BAL-C | Pactbound Phase 1 не изменяет стоимость маны, прогрессию, glyph unlock, рецепты, damage | сохранить baseline |
| BAL-D | Kinetic: отдельная способность полного awakened set; накопление 24E, 1E за фактически потерянный HP от hostile melee, max 6E за удар / 8E за 40 ticks; armed 120 ticks; cooldown 500 ticks | candidate, feature OFF / PvP OFF |

D разрядка: 3.5 blocks, 6 HP до mitigation цели (3 сердца), максимум 12 целей, LOS, primary один раз, KB 0.35; не ломает блоки. Charge сбрасывается на смерть, снятие комплекта, logout, dimension change; cooldown сохраняется в session, пока не после restart. VFX 1050ms, optional refraction OFF. Не дополнительная защита или absorb. Сверить authoritative [candidate JSON](../ichor/kinetic/config/kinetic-profile.proposed.json); изменение чисел — коммит с причиной, тестом, старым/новым значением и уведомлением владельца. K01 key после audit; K02–K07 проверка, отдельный gameplay gate. 
Финальная сессия: PvE throughput / PvP policy / exploits / armor synergy / mana+blood / survivability / cooldowns / progression. Не поднимать эти значения и не включать в production до принятия решений.
