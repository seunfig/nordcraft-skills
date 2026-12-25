> Extracted verbatim from `skills/spark-core-nordcraft/SKILL.md §` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

 ## 7. Scroll areas

When content can exceed the viewport, put it in the component's scroll-area part instead of
scrolling the Content root: `sc-dialog-scroll-area`, `sc-bottom-sheet-scroll-area`,
`sc-dropdown-scroll-area` (**added in v1.5.0**), `sc-popover-scroll-area` (also forwards `role`),
`sc-select-scroll-area`. Docs wording (Dialog/Dropdown/Popover/Select): *"allows scrolling in X,
which is in modal mode; all scrolling outside this container will be prevented."* Architecture
diagrams phrase it as: content directly in Content if you don't need scroll, in the scroll-area
if you do. Alert Dialog has no scroll-area part. (Swipe-vs-scroll interaction is Bottom Sheet /
Swipe Handler territory — see §10; the docs don't document a `scrollTop = 0` rule.)

