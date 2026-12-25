> Extracted verbatim from `skills/spark-core-nordcraft/SKILL.md §` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

 ## 11. Keyboard behaviour (summary — per-component tables in docs govern)

Spark Core implements the full WAI-ARIA pattern per component: triggers toggle with Enter/Space;
menus/selects/tabs/accordion/toolbars use arrows (+Home/End, typeahead in menus/selects);
`loop` attributes control wrap-around; Esc closes overlays and returns focus; modal Dialog/
Alert Dialog trap Tab. Direction (`ltr/rtl`) flips horizontal arrows where documented.
Never re-implement keyboard handling on top of a primitive — if keys misbehave, check the
component's documented table and your `loop`/`orientation`/`direction`/`manual-mode` attrs first.

