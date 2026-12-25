# Menubar — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Menubar** (`/menubar`) — persistent desktop menu bar. Root: `default-value/value: boolean`, `direction`,
  `loop=false`. Extra level: `sc-menubar-menu` (`value` string = open menu id) › trigger(sc-button) +
  portal › content (`loop=true`). Sub-parts as above.

### Selection & form controls
