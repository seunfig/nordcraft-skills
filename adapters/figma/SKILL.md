---
name: figma
version: 0.1.0
kind: adapter
status: experimental
authority: design-source-adapter
workflows: [A, B]
use_when:
  - The approved profile's primary source is a Figma file (variables + components)
do_not_use_when:
  - Figma is only supplementary evidence under another primary adapter
requires:
  - skills/nordcraft-governance/SKILL.md
  - skills/design-source-to-nordcraft/SKILL.md
conditional_references: []
requires_evidence:
  - Pinned Figma file reference + export/inspection date
  - Licence/rights statement for the design material
compatibility: {}
last_verified: null
conflicts_with: []
---

# Adapter — Figma (Experimental)

**Maturity: Experimental.** Figma evidences *visuals and variables* — it does not by itself establish keyboard semantics, event payloads, controlled state, licensing, or production token names. Those need separate evidence (prototype links, specs, or an authorised supplementary source named in the profile).

## Intake procedure

1. Pin the file + relevant pages/collections snapshot. Record inspection date and inspector.
2. Map variable collections/modes → token tiers and profile theme names (exact strings); aliases in Figma become aliases in Nordcraft, never flattened values.
3. Map components/properties → public API draft; mark every interaction claim `Repo-reported` unless separately evidenced.
4. Classify behaviour per component; anything interaction-shaped without evidence is `deferred`, not invented.
5. Fonts: record families/weights actually used; delivery in Nordcraft must be verified by rendered specimen, not by declaration.

## Stop conditions

Rights unstated → stop at intake. A required behaviour exists only as pixels → `deferred`. Promotion to Candidate requires a variable-collection → token build → component cycle with screenshots in every profile theme, recorded under `benchmarks/results/`.
