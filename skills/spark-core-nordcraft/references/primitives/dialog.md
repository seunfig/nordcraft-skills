# Dialog — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Dialog** (`/dialog`) — `root(default slot) › trigger(sc-button) + portal › backdrop + content › [scroll-area] , close(sc-button)`.
  Root: `default-open=false`, `modal=true`, `open` + `onOpenChange`. Content: `aria-*`, `role=dialog`,
  `open/close-autofocus=true`; events `onClickOutside/onEscapeKeydown/onOpenTransitionEnd/onCloseTransitionEnd`.
  Focus trapped when modal; Esc closes.
