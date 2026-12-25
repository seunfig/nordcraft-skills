# Select — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Select** (`/select`) — listbox. `root › trigger(sc-button + sc-select-icon.open) + portal › backdrop + content › arrow, [scroll-area], item › item-indicator + item-text`.
  Root: `default-open=false`, `default-value`, `direction`, `disabled`, `name`, `open=false`, `required`,
  `type=single|multiple` (multi since 1.2.0), `value`. Events `onOpenChange/onValueChange/onFocusChange` (1.4.2).
  Item: `disabled/id/text-value/value`, `onSelect`. Hidden form element is **not focusable** (fixed 1.2.8).
