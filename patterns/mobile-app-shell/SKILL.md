---
name: mobile-app-shell
version: 0.1.0
kind: pattern
status: experimental
authority: optional-enhancement
workflows: [A, B]
use_when:
  - The approved profile opts into this pack and the batch builds mobile shells, sheets, or navigation
do_not_use_when:
  - The profile does not list this pack
  - The batch is desktop-only components (mobile rules must not contaminate them)
requires:
  - skills/nordcraft-governance/SKILL.md
  - skills/spark-core-nordcraft/SKILL.md
conditional_references:
  viewport:
    - references/viewport-safe-areas.md
  scroll:
    - references/scroll-ownership.md
  keyboard:
    - references/keyboard-and-inputs.md
  navigation:
    - references/navigation-shell.md
  touch:
    - references/touch-targets.md
  responsive:
    - references/responsive-adaptation.md
requires_evidence:
  - Profile opt-in recorded, including viewport/breakpoint values
compatibility:
  spark_core: "1.5.0 (verify installed per project)"
last_verified: null
conflicts_with: []
---

# Pattern — Mobile App Shell (optional, profile opt-in only)

Mobile-specific shell concerns, kept out of desktop component work. **No dimensions are prescribed here**: viewport sizes, safe-area handling, target sizes, and breakpoints come from the approved profile and pinned source. Where this pack states a principle (scroll ownership, keyboard avoidance, focus restoration), the *values* are the profile's. Styling/motion for sheets and overlays follows the Spark contracts and, if opted in, `patterns/motion-interaction` — this pack adds shell behaviour, not visual values.
