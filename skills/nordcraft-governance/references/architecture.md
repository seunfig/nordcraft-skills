> Extracted verbatim from `skills/nordcraft-design-system-governance/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

## The three methodologies (keep them separate)

- **Design methodology** — what we build and how it should look/feel (source library intent: affectUI classic, Arc, or original).
- **Implementation methodology** — how it is built (native editor authoring and/or paste-JSON generation; Spark Core where behaviour warrants).
- **Distribution methodology** — how verified assets travel (editor-saved clipboard exports + manifests in a registry repo; see `nordcraft-registry`).

Conflating these is how systems rot: a paste format is a *distribution* choice, not an authoring mandate; the editor is the *authoring/verification* surface; skills are the *knowledge* layer.

## Seven-layer architecture

Build bottom-up, validate top-down. Each layer depends only on layers below it.

1. **Foundations** — colour palette, typography, spacing, radius, elevation, iconography, motion tokens (raw values).
2. **Semantic tokens** — backgrounds, surfaces, foregrounds, borders, interactive/feedback states, focus (meanings, aliased to foundations).
3. **Behaviour primitives** — native HTML where affectUI/source is native; Spark Core where overlay/focus/keyboard/selection behaviour warrants; shared actions/formulas.
4. **UI components** — actions, inputs, selection, navigation, overlays, feedback, data display. Public API = source library's prop names.
5. **Composites** — form compositions, interactive cards, search patterns, AI interfaces, product patterns.
6. **Blocks** — auth, settings, dashboards, app navigation, AI workspaces. A block must never redefine a button or a global colour.
7. **Documentation & playground** — foundations galleries, component catalogue with *live production components* (no duplicate demo implementations), states playground, accessibility notes. Built from the first release, grown per family.

