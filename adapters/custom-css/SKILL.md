---
name: custom-css
version: 0.1.0
kind: adapter
status: experimental
authority: design-source-adapter
workflows: [A, B]
use_when:
  - The approved profile's primary source is the user's own CSS/token system
do_not_use_when:
  - A named library is the primary source (load its adapter instead)
requires:
  - skills/nordcraft-governance/SKILL.md
  - skills/design-source-to-nordcraft/SKILL.md
conditional_references: []
requires_evidence:
  - The supplied CSS/token files at a pinned revision (path + hash or commit)
  - Licence/ownership statement for the supplied material
compatibility: {}
last_verified: null
conflicts_with: []
---

# Adapter — Custom CSS (Experimental)

**Maturity: Experimental.** For a design system that exists only as the user's own stylesheets/tokens. The profile is the entire specification — there are no third-party defaults to fall back to, and none may be invented.

## Intake procedure

1. Pin the supplied files (paths + revision/hash). Work only from those files; if a value is absent, it is `unknown`, not borrowable from affectUI/HeroUI/Arc examples.
2. Harvest tokens from actual usage across several components; tier them (foundation → semantic → component-local) under the profile's namespace and exact theme names. Preserve the user's token names unless a documented mapping says otherwise.
3. Map selectors/classes to Nordcraft style records and component boundaries; record anything the CSS implies but cannot evidence (JS-driven states, pseudo-element hacks) as deviations or `deferred`.
4. Behaviour classification proceeds component-by-component; Spark is used only where its contracts serve the mapped interaction.

## Stop conditions

Supplied files unpinned or licence/ownership unstated → stop at intake. A needed value exists only in an example/profile of another system → stop and ask; never import it silently. Promotion requires a full extraction→build→verify cycle recorded under `benchmarks/results/`.
