# Context Menu — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Context Menu** (`/context-menu`) — right-click / long-press at pointer. Root: `direction`, `modal=true`
  (no open/default-open attrs documented). Trigger: `disabled` only. Portal default `position: fixed`.
  Content has **no `align/side`** (positioned at pointer; only `align-offset`, collision, `loop=false`);
  classes only `left/right (+-in/-out)` — no top/bottom.
