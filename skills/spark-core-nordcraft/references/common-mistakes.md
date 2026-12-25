> Extracted verbatim from `skills/spark-core-nordcraft/SKILL.md §` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

 ## 13. Common mistakes (docs-derived)

1. Putting a raw `<button>` (or a non-`sc-button` component) in a trigger slot that requires `sc-button` (§2) — and conversely forcing `sc-button` into Tooltip/Context-Menu/sub-triggers.
2. Assuming every portal is top-layer: Popover/Select/Tooltip default `absolute` (§5).
3. Assuming uniform controlled pairs: Tooltip has no documented `default-open`; Switch has no documented
   `default-checked`; Accordion/Toggle Group/Slider values are arrays (§4).
4. Styling `.closing` on Backdrop (doesn't exist there), or ignoring `{side}-in/-out` classes on positioned content (§6).
5. Scrolling the overlay Content root instead of its scroll-area part; or expecting a scroll-area in Alert Dialog (§7).
6. Forgetting `sc-provider` at the app root, or registering modals without unique ids (§3).
7. Inventing parts the docs don't list for that version (e.g. `sc-dropdown-group/separator`) or payload keys
   (`Event.isOpen` etc. are **undocumented** — verify in the editor).
8. Reaching for Radix-React habits: `data-state`, `asChild`, `forceMount`, render-props — none exist here;
   state is exposed as classes + `on*Change` events + slots.
9. Manual-mode confusion in Tabs: `manual-mode=true` means focus ≠ activation (§9 Tabs).
10. Treating project wrapper components/IDs as Spark Core API (Appendix A).

