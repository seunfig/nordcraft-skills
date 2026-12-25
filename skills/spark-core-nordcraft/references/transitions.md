> Extracted verbatim from `skills/spark-core-nordcraft/SKILL.md §` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

 ## 6. Transition classes & events (styling lifecycle)

Core classes on overlay **Content**: `open`, `open-transition` (during opening),
`closing` (closing in progress; use for asymmetric open/close motion), `close-transition`
(during closing). On **Backdrop**: `open`, `open-transition`, `close-transition` — **no `closing`**.
Positioned contents additionally get side classes `bottom|top|left|right` and transition variants
`{side}-in` / `{side}-out`. Menus items/buttons get state classes (`checked`, `disabled`, `pressed`,
`open` on sub-triggers, …) — see §9.

Events (Content parts): `onOpenTransitionEnd`, `onCloseTransitionEnd`, `onClickOutside`,
`onEscapeKeydown` (exact set varies; Collapsible uses `onExpandTransitionEnd`/
`onOpenTransitionEnd`, Popover adds `onOpenAutofocus`/`onCloseAutofocus` instead of transition-end
style names — check the page). The docs do **not** document an internal `transitionend`-unmount
mechanism; hook your CSS transitions to the classes above and use the transition-end events if
you must react.

Example pattern (project styling, not a Spark Core-prescribed recipe):

```css
/* on sc-*-content */  opacity: 0; translate: 0 8px;
&.open { opacity: 1; translate: 0 0; }
&.open-transition  { transition: opacity 300ms ease-out, translate 300ms ease-out; }
&.close-transition { transition: opacity 200ms ease-in,  translate 200ms ease-in; }
```

