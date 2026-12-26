# Validation — handoff v0.1
Date 2026-12-23.
- PASS — `python3 -m unittest discover -s tests -v`: 18 deterministic standard-library tests, domain model only; no Minecraft integration.
- PASS — all 13 unique user-provided WebP assets and both upstream specification Markdown files equal corresponding entries of the SHA-256 verified Ichor Convergence ZIP. Manifest includes full SHA-256 and sizes. SVG XML and JSON parse.
- PASS — internal Markdown navigation of authored documents. Two historical relative links inside the verbatim Armory Builder skill snapshot refer to its original upstream repository; not packaged paths. Use the local methodology snapshot as fallback, and locate upstream armor-spec.md when connected. The original Armory skill snapshot is not the active Kinetic skill.
- NOT VERIFIED — actual Java/NeoForge APIs and mod versions, client/server, damage attribution, networking, claims/permissions, performance, actual .bbmodel/UV masks, art and shader compatibility. All actual game cases remain pending.
- NOT VERIFIED — ~/Downloads/new audio/video/asset files; этот пункт относится к исходному ZIP. Новые WebP добавлены в общий индекс, SVG остаётся технической схемой, не игровым ассетом.
- HISTORICAL — на момент original ZIP отдельный репозиторий был недоступен (404). С 27.12.2026 канонический пакет объединён в n011x/theugry-ichor-convergence/kinetic/. Текущие проверки см. ../../work/IMPORT-VALIDATION.md.
