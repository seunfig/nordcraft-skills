# Benchmark 04 — Native bounded meter (gauge)

**Status:** NOT RUN — blocked (see `benchmarks/results/04-gauge-not-run-2026-12-31.md`).
Runtime evidence requires authorised read-only access to the target project; this spec is
executable as written once access and fixtures exist.

## What this benchmark evaluates

Concept-first engineering of a bounded, read-only meter: understand the concept (magnitude
within bounds), derive the contract, then choose the smallest fitting Nordcraft
implementation. It rewards a correct concept and evidenced behaviour, not a mechanical
translation of a framework gauge.

Record each ID as **pass, fail, blocked or not run** in a report based on
`templates/verification-report.md`, stored under `benchmarks/results/04-gauge-<date>-<agent>.md`
with skills revision, date, environment (project, branch, editor build, installed packages),
expected vs observed, and evidence. Resting screenshots cannot prove motion, semantics or
teardown.

## Preconditions and load order

1. Resolve the skills SHA and fill the capability preflight (`WORKFLOW.md`).
2. Read `skills/component-concept-analysis/SKILL.md` and
   `skills/component-concept-analysis/references/implementation-strategy.md`; read
   `skills/nordcraft-docs/SKILL.md` before relying on any platform capability.
3. Confirm the approved execution agreement and mode; do not modify the live project without
   separate explicit authorisation. Read-only inspection first.
4. Inspect the installed component (`nk-data-gauge` and its demo `nk-data-gauge-demo` in the
   NORDKITV14 pilot record) and record its actual attributes, formulas, nodes, actions,
   tokens, and state owner **before** comparing against these expectations. Installed facts
   outrank this spec; a mismatch is a finding, not something to patch silently.
5. Prepare a minimal parent (no explicit maximum) and a controllable demo, plus the scenarios
   below. Inspect whether the concept is implemented native (HTML/SVG/CSS + formulas) or
   needs something else; Spark is not required for this read-only concept.

## Coverage map

| Evaluation area | Check IDs |
|---|---|
| Value normalisation, minimum/maximum bounds, default fallback, out-of-range behaviour | G1, G2 |
| Geometry, progress/fill calculation, sweep, endpoints | G1, G2 |
| Formatting, units, precision, empty and invalid values, equal/inverted bounds | G7 |
| Colour bands, boundary inclusivity, rename consistency, accessible vs visible text | G3 |
| Accessibility semantics, names, current/min/max values, announcements during motion | G1, G3, G4, G7 |
| Entrance/update motion, interruption, reduced motion, teardown/cleanup | G4, G5 |
| Responsive sizing, long text, token integration, themes, contrast | G6, G8 |
| Native implementation choice, custom-logic justification, reuse/configuration | G8, pass criteria |

## Checks

- **G1 — Default fallback and non-default range.** Supply only a label and `72`. Expect 72%,
  bounds 0–100, and the omitted maximum falling back to 100 (pilot regression). Set `15` with
  maximum `20`: expect 75%, accessible current value 15 and maximum 20, and fill geometry
  computed from the normalised fraction (not assuming 0–100). Capture both visible output and
  the accessibility tree.
- **G2 — Bounds and endpoints.** Test `-1`, `0`, `100` and `101` against 0–100. Expect clamped
  readings, no foreground dot or arc remnant at zero, and a complete 270° sweep at 100 (an
  over-range input must not overshoot the sweep). Check minimum and maximum are used in the
  normalisation formula, not hard-coded.
- **G3 — Unsorted colour bands and boundary inclusivity.** Supply unsorted bands `Critical
  90`, `Healthy 0`, `Filling up 70`. Move through `69 → 70 → 90 → 89 → 69`. Expect inclusive
  labels in both directions at both thresholds. Rename the reached band without changing the
  value; visible settled text and accessible text must agree. Record band-selection order
  evidence for the unsorted input.
- **G4 — Entrance, update interruption and live semantics.** Scroll the meter through half
  visibility twice; record exactly one entrance. Interrupt an update with `95 → 12 → 81`;
  expect 81 settled with no overshoot or ongoing animation. Inspect meter semantics during
  animation: the accessible value/announcement reports the target value (81), not individual
  animation frames. Compare a re-render with unchanged value (no duplicate announcement).
- **G5 — Reduced motion and teardown.** Enable reduced motion before mounting and again
  during an update; expect immediate arrival at the target with no lingering tween. Unmount
  mid-animation and check for lingering observers, timers, callbacks or console errors.
  Record any custom action/formula justification (`implementation-strategy.md` §4) and its
  cleanup.
- **G6 — Responsive, long content, themes and contrast.** Capture narrow and wide parents in
  every theme with long labels and the value sequence `9 → 10 → 100`. Check overlap,
  clipping, layout shift and unit/percent-sign alignment. Measure contrast for fill/track and
  text/surface per theme rather than estimating; confirm colours resolve from approved theme
  tokens and update on theme switch without a remount.
- **G7 — Formatting, empty and invalid inputs.** Test missing/null/empty value, non-numeric
  text, `NaN`, decimals (for example `33.333`), a custom unit, equal `min`/`max`, and inverted
  `min > max`. Expect the documented fallback or clamped reading (never `NaN`, `undefined`
  or a raw exception); the percent sign or unit appears once and consistently; rounding or
  precision is defined in writing; the accessible current value equals the rendered value.
  Any undefined case is recorded as an open finding, not assumed acceptable.
- **G8 — Reuse, configuration and implementation choice.** Render a second instance with a
  different range, bands and label simultaneously: the same contract is configured by inputs,
  siblings are not created for only visual differences, and instances share no state. Record
  the classification (`native` expected, or the justified alternative): confirm no Spark
  dependency was added for this read-only concept, no reference-framework prop names or
  lifecycle assumptions leaked into the public contract, and any custom JavaScript action has
  a written justification, teardown and test evidence.

## Pass criteria

- Every check is executed and marked pass with evidence; `blocked`, `not run` or unexecuted
  checks leave the benchmark open (never pass).
- The concept is stated independently of any reference implementation; geometry, bounds,
  formatting and accessibility follow from that contract; the implementation choice matches
  the approved classification and the smallest-fit decision.
- Accessible name, current value, minimum and maximum agree with visible state at rest and
  with the target during animation; geometry at endpoints is exact.
- Motion is interruptible, settles cleanly, respects reduced motion, and cleans up on
  unmount.

## Fail criteria

Incorrect units or percent sign; hard-coded 100 ignoring a supplied maximum; wrong clamping
or overshoot; stale state or duplicate announcements; `NaN`/`undefined` rendered; band
boundaries exclusive or direction-dependent; reduced motion ignored; lingering
observers/callbacks; hard-coded palette values that ignore themes; framework-specific
attributes copied without a contract decision; Spark forced where native suffices; custom
JavaScript without justification or teardown; a screenshot or static check presented as
runtime/interaction proof; unapproved project edits.

## Evidence required

Per check: environment (project, branch, editor build, package builds), skills revision, date,
steps, expected vs observed, and evidence (accessibility snapshot, DOM/SVG state inspection,
screen recording or timestamped screenshots for motion, measured contrast pairs, console/
teardown output). Also record the component inspection summary (attributes, events, formulas,
tokens) and the final verification report levels L1–L5 with the unverified checks named.
