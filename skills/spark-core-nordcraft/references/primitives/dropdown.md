# Dropdown — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Dropdown** (`/dropdown`) — ARIA menu button. Root: `default-open=false`, `direction=ltr`, `modal=true`, `open`.
  Portal `position` default `fixed`. Content `loop=false`. Adds `sc-dropdown-scroll-area` (v1.5.0).

## Official architecture (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-dropdown-root // Slot: default
 sc-dropdown-trigger // Slot: default — You must place an sc-button here.
 sc-button
 sc-dropdown-portal // Slot: default
 sc-dropdown-content // Slot: default
 sc-dropdown-arrow // Slot: default
 sc-dropdown-scroll-area // Slot: default
 sc-dropdown-item // Slot: default
 sc-dropdown-link-item // Slot: default
 sc-dropdown-checkbox // Slot: default
 sc-dropdown-checkbox-indicator // Slot: default — Place an element here that is rendered when checked.
 // Slot: indeterminate — Place an element here that is rendered when indeterminate.
 sc-dropdown-radio-group // Slot: default
 sc-dropdown-radio-group-item // Slot: default
 sc-dropdown-radio-group-indicator // Slot: default
 sc-dropdown-sub // Slot: default
 sc-dropdown-sub-trigger // Slot: default — You must place an sc-dropdown-item here.
 sc-dropdown-item // Slot: default
 sc-dropdown-sub-portal // Slot: default
 sc-dropdown-sub-content // Slot: default — You can place the same elements as in the sc-dropdown-content here.
```

Full per-part attribute/event/class/keyboard tables: `dropdown-reference-a1.md` and `dropdown-reference-a2.md` and `dropdown-reference-b.md` in this folder.
