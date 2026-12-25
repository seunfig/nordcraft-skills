# Menubar — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Menubar** (`/menubar`) — persistent desktop menu bar. Root: `default-value/value: boolean`, `direction`,
  `loop=false`. Extra level: `sc-menubar-menu` (`value` string = open menu id) › trigger(sc-button) +
  portal › content (`loop=true`). Sub-parts as above.

### Selection & form controls

## Official architecture (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-menubar-root // Slot: default
 sc-menubar-menu // Slot: default
 sc-menubar-trigger // Slot: default — You must place an sc-button here.
 sc-button
 sc-menubar-portal // Slot: default
 sc-menubar-content // Slot: default
 sc-menubar-arrow // Slot: default
 sc-menubar-item // Slot: default
 sc-menubar-link-item // Slot: default
 sc-menubar-checkbox // Slot: default
 sc-menubar-checkbox-indicator // Slot: default — Place an element here that is rendered when checked.
 // Slot: indeterminate — Place an element here that is rendered when indeterminate.
 sc-menubar-radio-group // Slot: default
 sc-menubar-radio-group-item // Slot: default
 sc-menubar-radio-group-indicator // Slot: default
 sc-menubar-sub // Slot: default
 sc-menubar-sub-trigger // Slot: default — You must place an sc-menubar-item here.
 sc-menubar-item // Slot: default
 sc-menubar-sub-portal // Slot: default
 sc-menubar-sub-content // Slot: default — You can place the same elements as in the sc-menubar-content here.
```

Full per-part attribute/event/class/keyboard tables: `menubar-reference-a.md` and `menubar-reference-b.md` in this folder.
