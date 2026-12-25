---
name: motion-interaction
version: 0.1.0
kind: pattern
status: experimental
authority: optional-enhancement
workflows: [A, B]
use_when:
  - The approved profile opts into this pattern pack
  - A batch needs motion values beyond the design source's contract
do_not_use_when:
  - The profile does not list this pack (never load by default)
  - The pinned design source already specifies the motion (source contract wins)
requires:
  - skills/nordcraft-governance/SKILL.md
  - skills/spark-core-nordcraft/SKILL.md
conditional_references:
  gate:
    - references/decision-gate.md
  feedback:
    - references/interaction-feedback.md
  values:
    - references/duration-and-easing.md
  enter-exit:
    - references/enter-and-exit.md
  spark:
    - references/spark-transitions.md
  gestures:
    - references/gestures-and-swipe.md
  reduced-motion:
    - references/reduced-motion.md
  performance:
    - references/performance.md
  audit:
    - references/audit.md
requires_evidence:
  - Profile opt-in recorded in the design-system profile
compatibility:
  spark_core: "1.5.0 (verify installed per project)"
last_verified: null
conflicts_with: []
---

# Pattern — Motion & Interaction (optional, profile opt-in only)

Values distilled in paraphrase from the Emil Kowalski design-engineering material and Apple WWDC fluid-interface talks (see `manifests/provenance.json` → `external_sources`). This pack supplies *feel*, never architecture: Spark contracts (`skills/spark-core-nordcraft`) govern how motion is wired, and **the pinned design source's motion contract wins** unless the profile explicitly authorises enhancement. Every motion decision passes `references/decision-gate.md` first; unverifiable effects (springs with velocity handoff, blur masking) are applied only where the installed primitive/editor actually supports them — otherwise record a deviation, never simulate unsupported behaviour with invented code.

Load path: profile opt-in → decision gate → the specific references the batch needs → verification via `skills/nordcraft-verification/references/runtime-checks.md`.
