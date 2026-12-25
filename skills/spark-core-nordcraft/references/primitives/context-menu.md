# Context Menu — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Context Menu** (`/context-menu`) — right-click / long-press at pointer. Root: `direction`, `modal=true`
  (no open/default-open attrs documented). Trigger: `disabled` only. Portal default `position: fixed`.
  Content has **no `align/side`** (positioned at pointer; only `align-offset`, collision, `loop=false`);
  classes only `left/right (+-in/-out)` — no top/bottom.

## Official architecture (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-context-menu-root (Slot: default)
 sc-context-menu-trigger (Slot: default)
 sc-context-menu-portal (Slot: default)
 sc-context-menu-content (Slot: default)
 sc-context-menu-item (Slot: default)
 sc-context-menu-link-item (Slot: default)
 sc-context-menu-checkbox (Slot: default)
 sc-context-menu-checkbox-indicator (Slot: default) — Place an element here that is rendered when checked.
 (Slot: indeterminate) — Place an element here that is rendered when indeterminate.
 sc-context-menu-radio-group (Slot: default)
 sc-context-menu-radio-group-item (Slot: default)
 sc-context-menu-radio-group-indicator (Slot: default)
 sc-context-menu-sub (Slot: default)
 sc-context-menu-sub-trigger (Slot: default) — You must place an sc-context-menu-item here.
 sc-context-menu-item (Slot: default)
 sc-context-menu-sub-portal (Slot: default)
 sc-context-menu-sub-content (Slot: default) — You can place the same elements as in the sc-context-menu-content here. You can also place an sc-context-menu-arrow.
 sc-context-menu-arrow (Slot: default)
```

Full per-part attribute/event/class/keyboard tables: `context-menu-reference-a.md` and `context-menu-reference-b.md` in this folder.
