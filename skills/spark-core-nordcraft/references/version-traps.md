> Extracted verbatim from `skills/spark-core-nordcraft/SKILL.md §` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

 ## 12. Version traps (from the official changelog — check before assuming)

- **1.5.0:** Dialog modal pointerdown fix; `sc-dropdown-scroll-area` added.
- **1.4.6:** Popover trigger now **closes** an open popover (behaviour change).
- **1.4.5:** Tabs `onValueChange` fired twice per click (fixed); Popover `anchor-id` added.
- **1.4.4:** Dialog could leave body scroll locked after unrender (fixed); Context Menu `onOpenChange`
  fix + link item added.
- **1.4.3:** Toast `showToast` gains arbitrary `data`; Dialog content gains `role` attribute.
- **1.4.2:** Select gains `onFocusChange`.
- **1.2.0:** Select multi-select (`type: multiple`) — remember `values` payload key.
- **1.1.0:** Toast provider introduced. **1.0.0:** initial release, 25+ primitives.
- Recurring themes to sanity-check when debugging: scroll-lock left on after unmount (1.2.5/1.2.8/1.4.4),
  click-outside misfires in nested portals (1.2.3–1.2.4), hidden select-in-dialog Esc propagation (1.2.1).

