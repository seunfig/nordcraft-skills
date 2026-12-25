> Extracted verbatim from `skills/nordcraft-design-system-governance/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

## Versioning, deprecation, breaking changes (paste-distributed assets)

Semantic versioning per asset, recorded in its manifest + changelog (see `nordcraft-registry`):

| Change | Bump |
|---|---|
| Bug fix (focus styling, contrast correction), docs fix | Patch |
| Improved reduced-motion behaviour (non-breaking) | Patch |
| New optional variant/attribute/component | Minor |
| Renamed attribute, changed event payload, removed slot/component, incompatible new dependency | Major |

Rules: every release ships changelog + migration notes + token-change list; breaking changes are marked `BREAKING:` with a migration path (rename map / replacement component); deprecated items stay functional for at least one minor cycle before removal; **never assume re-pasting over a customised installed component is a safe upgrade** — the editor's overwrite behaviour must be tested per asset class before promising in-place upgrades.

## Decision records

Record decisions, not just outcomes: architecture choices (native vs Spark, split vs self-contained), token deviations with measured contrast, naming exceptions, dropped behaviours. A decision without its reason will be re-litigated or silently reversed. Keep records with the asset (extraction sheet / registry verification file), not in chat history.

