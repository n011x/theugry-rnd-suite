# Glyph inventory — утверждённые 34 дизайна, не полный registry

Официальным источником для реализации является точная версия установленного мода и аддонов; public version-specific guide https://ars.guide/1.21.1/docs/spell_theory/glyphs/ использован для смысловой сверки (он включает add-on glyphs, не считать все установленными). Names ниже — human-readable, не resource IDs. На C01 агент извлекает реестр и сверяет exact localized display, actual registry ID/category/tier/icon path, disabled/config/compatibility. Сопоставление по ID, не по позиции в sheet. Missing glyphs доработать в этой системе; ни один отсутствующий в реестре глиф не добавлять.

| Category | Approved visual sheet | Name labels, left to right by rows |
|---|---|---|
| Forms | 02 | Touch, Projectile, Self, Underfoot, Pantomime |
| Effects | 03 | Harm, Break, Ignite, Freeze / Heal, Leap, Launch, Knockback / Pull, Dispel, Blink, Orbit / Burst, Lightning, Explosion, Grow |
| Augments | 04 | Amplify, Dampen, Accelerate, Decelerate, Extend Time / Reduce Time, AOE, Pierce, Split / Sensitive, Randomize, Extract, Luck |

- Pantomime targets a block in line of sight; eye and cube. Orbit is an Effect, not a Form. Burst is an Effect targeting a spherical area. Reduce Time is an Augment. Version-specific docs verify these distinctions. Preserve their actual rules.
- Editor sheet 06 corrected symbols against 02–04: Break = shattered rocks; Heal = cross with leaves; Leap = moving person; Launch = upward arrow; Dispel = split star. Amplify ascending chevrons, Dampen descending, Accelerate fast right arrows, AOE outward arrows, Pierce arrow through barrier, Sensitive target. Use shared sprite in editor, formula, tooltips; no baked text.
- Spell names in selector/HUD are saved spells, not glyph names. Fire Bolt visual uses flame in both examples. Native icon selection and spell data source to be verified; don't hardwire the example name.
- Native inventory manifest to implement (JSON or CSV): registry_id, source_namespace, version, display_name, category, tier, semantics, enabled, actual_native_icon, production_sprite, ref, fallback, status, evidence. Validate all enabled entries exactly once, no IDs guessed/no cross-mod overriding; status for disabled/unavailable as actually discovered. Small-icon contrast/readability and semantic QA. Keep original native fallback for unsupported entries.
