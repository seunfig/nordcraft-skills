> Extracted verbatim from `skills/nordcraft-design-system-governance/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

## Token architecture (three tiers)

- **Tier 1 — Foundation tokens:** raw reusable values extracted from source (palette, font families/sizes/weights/line-heights, spacing scale, radii, elevations/shadows, control sizes, durations, easings, z-layers). Extract from actual source across several components before finalising scales — do not impose a generic 4/8px system over source values.
- **Tier 2 — Semantic tokens:** role names (`--aui-background`, `--aui-surface`, `--aui-ink`, `--aui-border`, `--aui-danger`, `--aui-focus`, …). **Preserve source token names where the source library defines them** (affectUI: `--aui-*` globals); additions are documented extensions, never silent renames. Aliases stay aliases (`var(--…)`) — one source of truth per value.
- **Tier 3 — Component tokens:** internal per-component variables (source `--ui-*` recipes, heights/padding/icon sizes/gradients/press transforms) scoped to the component via `customProperties`/variant styles. Promote to Tier 2 only when genuinely shared.

**Theme contract (profile-derived):** theme names, namespace, and default appearance come from the approved design-system profile — never assumed. Token `values` keys must match the project's theme names exactly; values for other themes need a mapping guide. Defaulting to `Light`/`Dark` is acceptable only when the profile says so. Font-family tokens require the font to actually be loaded in the project, or they silently fall back.

**Contrast floors:** normal text 4.5:1 · large text 3:1 · control boundaries 3:1 · meaningful icons 3:1 · focus indicators 3:1 · switch thumb/track 3:1 · disabled states checked for readability (not exempt). Measure per role pair (border/page ≠ thumb/track ≠ text/tint); deliberate deviations (e.g. darkened danger fill for white foreground) are recorded with ratios.

