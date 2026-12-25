# Accessibility checks (part of L5)

- **Contrast:** measured per role pair against the profile's floors (normal text 4.5:1, large text / boundaries / icons / focus 3:1). Ratios computed from token values are labelled externally calculated until measured from rendered output. Deliberate deviations recorded with ratios.
- **Names & descriptions:** overlay title/description wired via `aria-labelled-by` / `aria-described-by` with `uuid()`-generated ids; icon-only controls have accessible names (visually-hidden text where `aria-label` would be truncated).
- **Keyboard & focus:** full operability without pointer; focus visible on keyboard focus; focus order follows visual order; modal trap + focus return verified live (runtime checks).
- **Disabled/pending states:** checked for readability (not exempt from contrast); loading states keep the control focusable with `aria-busy`-style signalling where the primitive supports it — never claim an attribute the installed schema lacks.
- **Motion:** `prefers-reduced-motion` equivalent verified — gentler fades replace movement; opacity/colour comprehension cues may remain.
- **Targets:** sizes from the profile (touch contexts ≥ its minimum); colour never the sole carrier of state — pair with icon/text/shape.
