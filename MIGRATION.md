# Migration Map — baseline → target layout

Baseline: tag `v0.0.0-baseline` at `d99346b` (9 skills, pre-refactor).
Phase 2 and Phase 3 rows have landed (renames/splits effective; `WORKFLOW.md` updated). Phase 4 rows are implemented on branch `phase4/patterns-planning`.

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
| — | `skills/component-concept-analysis/` (new: skill + 4 references) | 5 |
| — | `skills/nordcraft-docs/` (new: skill + 2 references) | 5 |
| — | `templates/nordkit-component-doc.md`, `examples/nordkit/nk-data-gauge.md` (new) | 5 |
| — | `benchmarks/04-gauge.md`, `benchmarks/05-panel-slider.md`, their `benchmarks/results/` NOT RUN records | 5 |

Phase 5 rows are additive (new skills/templates/benchmarks) and land on branch
`skills/concept-first-pilots` (PR #1); existing paths are unchanged, so no renames are pending.
`skills/component-concept-analysis/references/state-ownership.md` is the single reconciled source
for component state ownership; older absolute wording in governance/Spark/native/composition
references now points there.

Done in Phase 1: `BUILD-PLAN.md` → `examples/build-plans/affectui-heroui-v1.md`;
`docs/arc-to-nordcraft-plan.md` → `examples/build-plans/`;
`docs/rubies-heroui-architecture.md` → `examples/rubies/`;
broken `nordcraft-json/SKILL.md` reference → `skills/nordcraft/SKILL.md`.
