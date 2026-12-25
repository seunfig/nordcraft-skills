> Extracted verbatim from `skills/spark-core-nordcraft/SKILL.md §` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

 ## 8. Accessibility IDs for overlay content

Dialog, Alert Dialog and Bottom Sheet **Content** accept `aria-labelled-by` and
`aria-described-by` (strings) so screen readers associate the overlay with its title/description;
Dialog Content also accepts `role` (default `dialog`, since v1.4.3). Spark Core provides no
Title/Description child components — supplying matching `id`s on your own heading/text elements
(typically generated with the `uuid` formula, §10) is the documented mechanism. Any
`so-dialog-title`-style context plumbing is a wrapper pattern (Appendix A).

