# Slider — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Slider** (`/slider`) — `root › track › range` + one `thumb-wrapper › thumb` **per thumb**.
  Root: `default-value/value: number[]`, `min-value=0`, `max-value=100`, `step=1`, `min-step-between-thumbs=0`,
  `orientation`, `direction`, `inverted`, `disabled`, `name`, `thumbs-inside-track=true`;
  `onValueChange` + `onValueCommit` (final value). Arrows step; PgUp/PgDn & Shift+arrows = larger step; Home/End = min/max.
