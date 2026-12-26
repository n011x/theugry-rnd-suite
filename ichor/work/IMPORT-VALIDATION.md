# Сверка импорта — 2026-12-27

- Два исходных ZIP: 28 и 44 файлов; integrity test PASS. SHA-256 архивов в references/manifest.json.
- 13 совпадающих WebP, 2 armory snapshots, 2 upstream specs, исходный индекс — проверены побайтно; хранится одна копия. Дополнительно 9 новых WebP: 7 уникальных, 2 повтора. Общий итог 20 WebP + технический SVG. Оригинальные байты сохранены.
- Общий AGENTS/HERDR_START; B сохраняет исходные docs и task, D изолирован в kinetic/; обе skills в корне. Единый визуальный контракт в kinetic/docs/CONVERGENCE-CONTRACT.md. RFC — исторический, активные решения D не дублируются. Старый README-шаблон репозитория заменён сводной навигацией.
- Закрытые настройки/моды/игровые файлы не добавлялись. Оба числовых профиля — только кандидаты. Kinetic feature и PvP OFF. Магическая реакция не получает кинетического gameplay; отдельные worktrees and single shared resolver.
- Первичный Python reference test suite: 18/18 PASS. Повтор после объединения: 18/18 PASS. JSON/SVG parse PASS; 21/21 reference SHA-256 PASS, дубли по SHA-256 отсутствуют. Внутренние активные Markdown-ссылки PASS; исторические upstream links внутри неизменённых Armory Builder snapshots не входят в активную навигацию.
- 61 файл в объединённом handoff до Git-метаданных.
- НЕ ПРОВЕРЕНО: actual Minecraft source, hooks, model, game client/server, FPS/MSPT, Downloads/video, визуальное owner approval и игровой баланс. Этот handoff не подтверждает выпуск или внедрение.
