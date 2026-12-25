# Example profile — rubiesherov30 (HeroUI v3 on Spark)

> Worked profile from static study of the project export (2026-12-25).
> Values marked Repo-reported; runtime claims unverified until P0 evidence.

- Source: HeroUI v3 web (adapter `adapters/heroui`, pin per extraction;
  project built under the pre-restructure skills)
- Token namespace: `--hui-*` (134 property definitions)
- Themes: single `Default` container; internal variants `Default`/`Light`/`Dark`
- Component prefix: `hero-` (public), `rubies-` (field composition internals),
  `mc-` (MingCute icons: `mc-icon` base + per-glyph presets)
- Behaviour: Spark-root button (`sc-button`, HeroUI attr names preserved:
  `is-disabled`, `is-pending`, `is-icon-only`, `full-width`; pending exposes
  `aria-busy` once in export — verify live); select/list-box decomposed parts
- Field identity: explicit `field-id` on `rubies-field-root`, distributed by
  single exposed `controlId` formula; standalone inputs generate prefixed IDs
  via `concatenate("rubies-", @toddle/Id)`
- Provider: `app-provider` composes `sc-provider` + toast provider/portal/region
- Package pin: sparkcore manifest commit `d13a6f22…` (no semver in manifest)
- Fonts: none declared in theme — delivery mechanism to confirm (P0)
- Classification: internal — `hero-*-spark-test`, `SparkComparisonHarness`,
  `*Demo` surfaces (not public API)
