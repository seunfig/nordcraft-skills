# Tabs — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Tabs** (`/tabs`) — `root › list › trigger(sc-button, value)… + indicator(optional, auto-positions/sizes)`, `content(value)…`.
  Root: `value/default-value`, `direction=ltr`, `manual-mode=false` (false = activate on focus; true = only on click/Enter/Space),
  `orientation=horizontal`; `onValueChange`. List: `loop=true`, aria-labels. Trigger: `disabled`, `value`.
  Content shown when its `value` matches active tab. ⚠ v1.4.5 fixed double `onValueChange` per click.
