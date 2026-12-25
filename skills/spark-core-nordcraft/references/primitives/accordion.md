# Accordion — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Accordion** (`/accordion`) — `root › item › trigger(sc-button+icon) + content-wrapper › content`.
  Root: `type=single|multiple` (default `single`), `collapsible=false` (single only: click active item to close),
  `value/default-value: string[]`, `orientation=vertical`, `direction`, `disabled`; `onValueChange`.
  Icon & content-wrapper get `.open`. (Icon added v1.4.0.)
