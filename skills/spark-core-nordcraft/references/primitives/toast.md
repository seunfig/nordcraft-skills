# Toast — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Toast** (`/toast`) — different shape: `sc-toast-provider (slot) › sc-toast-portal › sc-toast-region › sc-toast-content › sc-toast-close(sc-button)`.
  Provider attrs: `duration=4000` (per-toast overridable), `swipe-directions=[right]`. Region:
  `aria-label/labelled-by`, `hotkey-code=F8` (focus first toast), `spacing=0`.
  Trigger from anywhere via provider context **`showToast`** — params `title`, `message`,
  `color` (enum, default `neutral`), `role` (enum, default `status`; `alert` interrupts),
  `data` (arbitrary object, since 1.4.3). `sc-toast-data` context exposes
  `color/data/message/role/title` to content. Content classes: `open/open-transition/closing/close-transition`,
  `success|warning|critical`, `swipe-out-{top,bottom,left,right}`. Pauses on hover/focus/touch.

### Menus (shared item anatomy; prefixes differ)

Common parts per family (`sc-dropdown-*`, `sc-context-menu-*`, `sc-menubar-*`):
`item` (`disabled`, `text-value` for typeahead, `onSelect`), `link-item` (adds `href`, `download`,
`rel=noopener noreferrer`, `target=_blank`, `prerender`), `checkbox` (`checked`, `onCheckedChange`,
classes `checked/indeterminate/disabled`; indicator with `default` + `indeterminate` slots),
`radio-group` (`value`+`onValueChange`) › `radio-group-item` (`value`, `onSelect`, class `checked`) ›
indicator, `sub` (`default-open/open`, `onOpenChange`) › `sub-trigger` (must contain the family's
*item*) + `sub-portal` + `sub-content` (positioning family), `arrow`. Typeahead supported.
⚠ The v1.5.0 Dropdown architecture lists **no `sc-dropdown-group` / `sc-dropdown-separator`** —
don't emit them from docs alone; separators inside menus, if used, must be verified in the editor
(standalone `sc-separator-root` exists, §Display).
