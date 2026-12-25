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

