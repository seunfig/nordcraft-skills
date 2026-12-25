# Tooltip — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Tooltip** (`/tooltip`) — `root › trigger (any element) + portal › content › arrow`. Root:
  `delay-duration=700`, `disable-hoverable-content=false`, `disabled=false` (since 1.3.1), `open` only
  (no `default-open` documented). Opens on hover/focus/long-press; portal default `absolute`.
  Content: positioning family, side classes. Focus trigger → opens; leaving trigger → closes.
