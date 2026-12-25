# Select — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Select** (`/select`) — listbox. `root › trigger(sc-button + sc-select-icon.open) + portal › backdrop + content › arrow, [scroll-area], item › item-indicator + item-text`.
  Root: `default-open=false`, `default-value`, `direction`, `disabled`, `name`, `open=false`, `required`,
  `type=single|multiple` (multi since 1.2.0), `value`. Events `onOpenChange/onValueChange/onFocusChange` (1.4.2).
  Item: `disabled/id/text-value/value`, `onSelect`. Hidden form element is **not focusable** (fixed 1.2.8).

## Official architecture (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-select-root // Slot: default
 sc-select-trigger // Slot: default — You need to place an sc-button here.
 sc-button // Slot: default
 sc-select-icon
 sc-select-portal // Slot: default
 sc-select-backdrop
 sc-select-content // Slot: default — Place your content here if you don't need scroll.
 sc-select-arrow // Slot: default — You can place an arrow here.
 sc-select-item // Slot: default
 sc-select-item-indicator // Slot: default
 sc-select-item-text // Slot: default
 sc-select-scroll-area // Slot: default — Place your content here if you need scroll.
```

Full per-part attribute/event/class/keyboard tables: `select-reference-a.md` and `select-reference-b.md` in this folder.
