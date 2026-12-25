---
name: nordcraft-verification
version: 1.0.0
kind: verification
status: experimental
authority: verification-claims
workflows: [A, B]
use_when:
  - Claiming a validation level for any build, audit, or release
  - Auditing an existing component (severity + evidence discipline)
do_not_use_when:
  - No implementation exists yet (use the branch skill after approval)
requires:
  - skills/nordcraft-governance/SKILL.md
conditional_references:
  levels:
    - references/levels.md
  clipboard:
    - references/clipboard-checks.md
  native:
    - references/native-checks.md
  runtime:
    - references/runtime-checks.md
  accessibility:
    - references/accessibility.md
  visual:
    - references/visual-fidelity.md
  worst-case:
    - references/worst-case-data.md
  audit:
    - references/audit-severity.md
requires_evidence:
  - The evidence path matching the claimed level and workflow
compatibility: {}
last_verified: null
conflicts_with: []
---

# Nordcraft Verification

## Purpose and authority

Verification decides **what may be claimed**, never what gets built. A level is claimed only with its evidence path, per workflow:

| Level | Workflow A (clipboard) | Workflow B (native) |
|---|---|---|
| L1 Structural | Valid envelope/root/orphans/token refs (static) | Accepted native file structure |
| L2 Semantic | References resolve; state ownership coherent | References, dependencies, state resolve |
| L3 Editor | Paste accepted, saved, copy-back compared | Edits saved, reread, validated |
| L4 Runtime | Live interaction evidence | Live interaction evidence |
| L5 Design | Visual, responsive, motion, accessibility evidence | Same |

Static audit clean ≠ runtime verified. Native L3 does not imply distribution readiness (clipboard export + clean-target install are separate). Only L5 is production-verified. Label claims **Verified / Documented / Repo-reported / Recommended / Unknown**; separate confirmed defects from suspected ones.

## Evidence discipline

- Screenshots are visual evidence at rest (computed style) — not interaction, hover/focus, animation, or screen-reader proof. State what a screenshot cannot show.
- Event payloads, keyboard sequences, focus behaviour, and scroll-locking are live checks; where the agent cannot observe them directly, name the user-supplied evidence required (recording, captured event, Issues output) instead of asserting.
- Record per claim: agent/environment, skills SHA, source pin, Spark installed vs reference, editor build, evidence files. Fill `templates/verification-report.md`.
- Adversarial data is part of verification: run `references/worst-case-data.md` against any component rendering user/runtime values.
- Audits report by severity (`references/audit-severity.md`) with evidence, expected contract, impact, minimum fix, and regression check per finding — and modify nothing without a separate fix gate.
