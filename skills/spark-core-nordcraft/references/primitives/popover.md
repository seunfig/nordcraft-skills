# Popover — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Popover** (`/popover`) — `root › trigger(sc-button) + anchor (optional positioning ref) + portal › backdrop + content › arrow, close(sc-button), scroll-area`.
  Root: `anchor-id` (override, since 1.4.5), `default-open=false`, **`modal=false`** (opposite of Dialog),
  `open`. Trigger: `trigger-keys`, events `onClick`, `onKeydown`. Portal default `position: absolute`.
  ⚠ Since **v1.4.6 the trigger closes the popover when it's already open** — don't assume Dialog toggle semantics.
  Content: full positioning family (§5), `match-anchor-width`, `hide-when-detached`, autofocus events.

## Official architecture (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-popover-root // Slot: default
 sc-popover-trigger // Slot: default — You need to place an sc-button here.
 sc-button
 sc-popover-anchor // Slot: default
 sc-popover-portal // Slot: default
 sc-popover-backdrop
 sc-popover-content // Slot: default — Place your content here if you don't need scroll.
 sc-popover-arrow // Slot: default — You can place an arrow here.
 sc-popover-close // Slot: default — You need to place an sc-button here.
 sc-button
 sc-popover-scroll-area // Slot: default — Place your content here if you need scroll.
```

Full per-part attribute/event/class/keyboard tables: `popover-reference-a.md` and `popover-reference-b.md` in this folder.
