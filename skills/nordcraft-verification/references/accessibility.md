# Accessibility checks (part of L5)

- **Contrast:** measured per role pair against the profile's floors (normal text 4.5:1, large text / boundaries / icons / focus 3:1). Ratios computed from token values are labelled externally calculated until measured from rendered output. Deliberate deviations recorded with ratios.
- **Names & descriptions:** overlay title/description wired via `aria-labelled-by` / `aria-described-by` with `uuid()`-generated ids; icon-only controls have accessible names (visually-hidden text where `aria-label` would be truncated).
- **Keyboard & focus:** full operability without pointer; focus visible on keyboard focus; focus order follows visual order; modal trap + focus return verified live (runtime checks).
- **Disabled/pending states:** checked for readability (not exempt from contrast); loading states keep the control focusable with `aria-busy`-style signalling where the primitive supports it — never claim an attribute the installed schema lacks.
- **Motion:** `prefers-reduced-motion` equivalent verified — gentler fades replace movement; opacity/colour comprehension cues may remain.
- **Targets:** sizes from the profile (touch contexts ≥ its minimum); colour never the sole carrier of state — pair with icon/text/shape.

## Filled-variant pair checking

For filled components (buttons/badges), evaluate the token pair actually
rendered per variant and theme — e.g. `--hui-accent-foreground` on
`--hui-accent` (snow in Light, eclipse in Dark), never a guessed pair like
snow-on-accent in Dark (2.1:1 by calculation, but not the pair the component
uses). Method: resolve foreground/background token values per theme from the
theme definitions, composite translucent backgrounds over the actual parent
surface, compute ratios, then confirm with rendered screenshots — token math
alone does not close an L5 claim. (Evidence: rubiesherov30 static study,
2026-12-25.)
