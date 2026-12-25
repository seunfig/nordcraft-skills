# Migration Map — baseline → target layout

Baseline: tag `v0.0.0-baseline` at `d99346b` (9 skills, pre-refactor).
Phase 2 and Phase 3 rows have landed (renames/splits effective; `WORKFLOW.md` updated). Phase 4 rows (patterns/planning) take effect only when that phase lands.

| Current (baseline) | Target | Phase |
|---|---|---|
| `skills/nordcraft/SKILL.md` | `skills/nordcraft-clipboard/` (A-only, references split) | 2 |
| `skills/nordcraft-design-system/SKILL.md` | `skills/nordcraft-native/` (neutral; LINE material → `examples/line/`) | 2 |
| `skills/nordcraft-design-system-governance/` | `skills/nordcraft-governance/` (profile-derived themes) | 2 |
| `skills/nordcraft-registry/` | `skills/nordcraft-registry/` + extracted `skills/nordcraft-verification/` | 2 |
| `skills/spark-core-nordcraft/` | Same path; references split per contract + per primitive | 2 |
| `skills/nordcraft-component-composition/` | Same path; recipes → `examples/spark-one/recipes/` (per family) | 2 |
| `skills/design-source-to-nordcraft/` | Same path; promoted intake centre | 1–2 |
| `skills/affectui-to-nordcraft/` | `adapters/affectui/` | 3 |
| `skills/heroui-to-nordcraft/` | `adapters/heroui/` | 3 |
| — | `adapters/arc/`, `adapters/custom-css/`, `adapters/figma/` (new) | 3 |
| — | `patterns/motion-interaction/`, `patterns/mobile-app-shell/`, `patterns/fintech/` (new, post-v1) | 4 |
| — | `planning/decision-framing/` (new, post-v1, upstream only) | 4 |

Done in Phase 1: `BUILD-PLAN.md` → `examples/build-plans/affectui-heroui-v1.md`;
`docs/arc-to-nordcraft-plan.md` → `examples/build-plans/`;
`docs/rubies-heroui-architecture.md` → `examples/rubies/`;
broken `nordcraft-json/SKILL.md` reference → `skills/nordcraft/SKILL.md`.
