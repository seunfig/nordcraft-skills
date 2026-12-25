> Extracted verbatim from `skills/nordcraft-design-system-governance/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

## Boundaries and API consistency

- **Public vs internal:** consumers use public components (`affect-dialog`); Spark internals (`sc-*`, `_sc-*`) and internal helpers are never consumer-facing API. Wrapper complexity (context providers, controlled-sync) stays inside Tier-4 components.
- **Native vs Spark is an architecture decision,** recorded per component in its extraction sheet (see `affectui-to-nordcraft`): Spark where its behaviour contracts serve the source API; native where the source is native and exact styling matters. Never expose Spark implementation details through a public API unless composition genuinely requires it.
- **Composition over configuration by default:** slots for variable content, attributes for states/variants. Don't grow attribute surfaces to imitate React prop drilling.
- **State ownership:** the primitive owns its state when uncontrolled; wrappers own state only when the public API is controlled. Never double-control (bind controlled props **or** mirror into wrapper variables — see `spark-core-nordcraft` wrapper warning). *Documented exception:* a self-managed uncontrolled wrapper may own internal state (its own variables, no controlled binding passed to the primitive) when the public API is deliberately uncontrolled — record the exception in the asset's extraction sheet.

## Asset lifecycle statuses

Every resource progresses explicitly; never collapse states into "done":

`Discovered → Free-verified → Source-extracted → Architecture-approved → Tokens-mapped → Implemented → Validated → Visually-verified → Documented → Released`

`Applied` requires user confirmation or editor-export proof. Superseded drafts are marked `do-not-paste` so they never return. Pro/licensed-out items exit at identification.

