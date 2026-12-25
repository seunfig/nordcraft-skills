> Extracted verbatim from `skills/spark-core-nordcraft/SKILL.md §` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

 ## 10. Utilities, action, formula

- **Provider** — §3.
- **Roving Focus** (`sc-roving-focus`, non-visual): attrs `element-id` (**required** — container to
  attach listeners), `focus-selector` (CSS selector for focusables), `direction=ltr`, `orientation=horizontal`,
  `loop=true`, `disabled=false`, `single-tabfocus=false` (only one Tab stop; rest via arrows);
  event `onFocusElement`. Use for custom groups (menus/toolbars) needing arrow-key roving.
- **Swipe Handler** (`sc-swipe-handler`, non-visual): attrs `container-id` (**required**),
  `directions=[bottom]`, `disabled=false`, `dismiss-factor=0.5` (fraction of size needed),
  `dismiss-speed=1` (px/ms velocity alternative); events `onSwipeOut` (dismissed), `onSnapBack` (returned).
  Bottom Sheet's swipe uses this machinery internally; reach for the utility directly for drawers/sheets.
- **Visually Hidden** (`sc-visually-hidden`): hides slotted content visually, keeps it in the
  accessibility tree — use instead of `aria-label` for long/complex descriptions.
- **Version** (`sc-version`): displays the installed package version (workaround for no native
  package versioning). Use to verify deployments.
- **Action `addListener`**: attaches a JS listener — args `element`, `listener` (e.g. `"touchstart"`);
  event `onTrigger`. This is the *documented* escape hatch for events Spark Core doesn't expose.
- **Formula `uuid`**: nanoid-style **20-digit** unique ID. Canonical use: generate ids for
  `aria-labelled-by`/`aria-described-by` targets (§8). For more control the docs point to the nanoid package.
  **See the verified-pattern caution below before referencing it from project code.**

## Verified pattern — generating an ID in a variable initializer (2026-12-25)

> Evidence: Benchmark spike 01C-SPIKE, SHIFT DESIGN SYSTEM, Workflow B (native editor).
> Record: `benchmarks/results/01c-spike-field-id-2026-12-25.md`, skills SHA
> `5e18e213d4e5e30181c60dbbc635a9a6a97e6393`. Editor build not recorded — re-verify
> when the editor changes.

- **Do not** initialise an ID variable with a bare unqualified `uuid` function call
  (`{"name": "uuid", "type": "function", "arguments": []}`). Verified failure: the
  `sparkcore` package exports a `uuid` formula (wrapping built-in `@toddle/Id`), but
  that name does **not** resolve as an unqualified project-level reference — live
  value was `null` and validation reported an unknown global UUID formula.
- **Proven form (native editor):** set the variable's initial value *directly* to the
  built-in standard-library formula **`Id`** (capital I, lowercase d), zero arguments,
  Formula type/source = built-in standard library. No project wrapper formula and no
  package qualification. Result in the spike: warning removed, live variable and both
  exposed ID formulas resolved to the same generated string (`_id_<digits>_` pattern).
- **Store it once** in the variable initializer; do not call the ID formula per-render.
  Stability across same-instance re-renders is documented intent ("consistent
  identifier") but was **not** empirically demonstrated in the spike — include a
  same-instance stability check in verification.
- **Workflow A caution:** the clipboard/export serialization of this reference is
  **unverified** — do not generalise the JSON shape from the editor label without a
  golden export diff (Benchmark 02 path).


### Form 2 — package-qualified `uuid` (official production pattern)

The Nordcraft Documentation project's `dialog-content` generates
`titleId`/`descriptionId` with the fully qualified reference:
`{"name": "uuid", "type": "function", "package": "sparkcore", "arguments": []}`.
That `"package": "sparkcore"` qualifier is exactly what SHIFT's invalid copies
were missing. Evidence class: shipped production code (static); live-prove in
your target project/pin before batch use (spike discipline). Both forms —
built-in `Id` direct and package-qualified `uuid` — are legitimate; the bare
unqualified `uuid` name is not a proven form in any observed project.
