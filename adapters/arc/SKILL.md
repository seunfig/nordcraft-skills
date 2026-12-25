---
name: arc
version: 0.1.0
kind: adapter
status: experimental
authority: design-source-adapter
workflows: [A, B]
use_when:
  - The approved profile's primary source is Arc/UIArc
do_not_use_when:
  - The profile selects a different primary adapter (load only that one)
requires:
  - skills/nordcraft-governance/SKILL.md
  - skills/design-source-to-nordcraft/SKILL.md
conditional_references:
  source-profile:
    - skills/design-source-to-nordcraft/references/source-profile.md
requires_evidence:
  - Per-item licence verification (Arc rights vary by item/tier)
  - Pinned Arc source snapshot or docs revision
compatibility: {}
last_verified: null
conflicts_with: []
---

# Adapter — Arc (Experimental)

**Maturity: Experimental.** Intake and planning are supported; implementation readiness is not claimed until benchmark evidence exists at a pinned Arc revision. A stub permits profiling — it does not permit claiming a faithful port.

## Intake procedure

1. Pin the exact Arc source (docs/MCP snapshot, date) in the profile; never work from "latest".
2. Verify licence **per item** before extraction; record evidence location. Pro/commercial items are excluded unless separately authorised — identification of an excluded item is a recorded outcome, not a failure to hide.
3. Run the generic pipeline from `design-source-to-nordcraft` (profile → token harvest from real usage → API mapping → behaviour classification). The Arc notes in `skills/design-source-to-nordcraft/references/source-profile.md` are the starting profile.
4. Decode any utility classes in the source to explicit Nordcraft style records; do not carry class-name assumptions into the build.
5. Record deviations (unsupported motion/interactions, approximated behaviour) in the extraction sheet.

## Stop conditions

Licence unverified for the item → stop that item. Source behaviour cannot be evidenced (only visuals available) → classify `deferred`, do not invent semantics. Promotion to Candidate requires a completed extraction + build + verification cycle recorded under `benchmarks/results/`.
