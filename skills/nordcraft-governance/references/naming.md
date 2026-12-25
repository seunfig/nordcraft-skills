> Extracted verbatim from `skills/nordcraft-design-system-governance/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

## Naming conventions

| Thing | Convention | Example |
|---|---|---|
| Public components | `<source>-<slug>` (affectUI → `affect-*`) | `affect-button` |
| Component parts | `<source>-<component>-<part>` | `affect-dialog-header` |
| Internal helpers | `<source>-internal-*` | `affect-internal-spinner` |
| Original compositions | `pattern-*` | `pattern-search-field` |
| Original blocks | `block-*`; verified free source blocks may keep identity via `<source>-block-*` | `block-profile-settings` |
| Documentation components / pages | `docs-*` / `Docs*` | `docs-component-preview`, `DocsFoundations` |
| Theme variables | source namespace | `--aui-surface` |

Attribute naming: preserve the source library's actual prop names (`variant`, `size`, `loading`, `disabled`, `open`, `value`) — never invent `is*`/`show*` variants. If a legacy component already shipped a different convention, record it as a documented deviation with a migration path; do not silently propagate both.


> Prefix note: `<source>` above is the profile's component prefix / token namespace. The `affect-*` / `--aui-*` examples are one source's values, not defaults.
