# Avatar — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Avatar** (`/avatar`) — `root › image + fallback`. Image: `src`, `alt`, `cross-origin`, `referrer-policy`;
  event `onLoadingStatusChange`; renders only once loaded (by default). Fallback: `render-delay=0` (ms, anti-flash).
