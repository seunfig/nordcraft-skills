# Benchmark 05 — Compound panel slider

**Status:** NOT RUN — blocked (see `benchmarks/results/05-panel-slider-not-run-2026-12-31.md`).
Runtime evidence requires authorised read-only access to the target project plus separately
approved test fixtures.

## What this benchmark evaluates

Compound component engineering: state ownership, parent–child composition, keyboard, pointer
and touch interaction, accessibility, formatting, variants, and appropriate use of native
Nordcraft capabilities, Spark Core primitives and custom logic. A visually correct filled bar
is not evidence of ordering, focus, events, form behaviour or state ownership.

Record each ID as **pass, fail, blocked or not run** in a report based on
`templates/verification-report.md`, stored under `benchmarks/results/05-panel-slider-<date>-<agent>.md`
with skills revision, date, environment, expected vs observed, and evidence.

## Preconditions and load order

1. Resolve the skills SHA and fill the capability preflight (`WORKFLOW.md`).
2. Read `skills/component-concept-analysis/SKILL.md` plus
   `references/state-ownership.md` and `references/implementation-strategy.md`; read
   `skills/nordcraft-docs/SKILL.md` before relying on platform or installed-package claims.
3. If Spark is proposed, read `skills/spark-core-nordcraft/SKILL.md` +
   `references/primitives/slider.md` + `references/controlled-state.md` and inspect the
   installed package parts and event declarations first. Do not assume reference behaviour.
4. Confirm the approved execution agreement and mode. Read-only inspection first; test
   fixtures need separate explicit authorisation.
5. Inspect the installed component (`nk-slider-panel`, demo `nk-slider-panel-demo` in the
   NORDKITV14 pilot record): record public attributes, events (change vs commit), slots,
   context/exposed capabilities, variables, formulas, workflows, and the state owner per value
   before executing these checks. Installed facts outrank this spec.

## Coverage map

| Evaluation area | Check IDs |
|---|---|
| Controlled and uncontrolled state, defaults, rerender, external updates, reset, disabled | S1, S8 |
| Single-value and range sliders, ordering, multi-value immutability | S1, S3, S4 |
| Bounds, step precision, large steps, increment/decrement and bound-button disabling | S2, S4, S7 |
| Keyboard support, Home/End/Page, focus identity, distinct names | S2, S3, S6, S7 |
| Pointer, touch, drag cancellation, stretch, glide, reduced motion | S5 |
| Change vs commit payloads, parent rejection, form participation | S1, S2, S3, S8 |
| Formatting, units, custom labels, centre-origin, start-origin, fill/line, ticks, slots | S2, S3, S4, S7 |
| Bidirectional layout, themes, responsive widths, notch clearance, contrast, visible focus | S6, S7 |
| Parent–child communication, single owner, no mirrored/circular state | S1, S8 |
| Native vs Spark vs custom responsibilities | S8 + inspection preconditions |

## Checks

- **S1 — Controlled, uncontrolled and defaults.** Uncontrolled: set the local initial value
  `24`, edit it, then rerender the parent; expect the edit retained and a later changed
  initial prop not to act as an implicit reset. Controlled: render at `0`, reject a proposed
  update (parent keeps its value), then accept one (parent updates its value); expect display
  to follow the parent only, with no flicker or mirrored local copy. Record reset behaviour
  and what happens if the mode changes. Test the default/initial attribute before and after
  interaction.
- **S2 — Step precision, large steps and increment/decrement controls.** Configure zoom
  `25–400`, step `5`, page step `50`, buttons `±25`. From `100`: press plus → `125`; Right
  Arrow → `130`; Page Up → `180`; Home → `25`; End → `400`. Verify single movement per input
  (no double handling), large-step clamping to bounds, and correct disabled states for bound
  buttons (at `25` the decrement button; at `400` the increment button). Capture change and
  commit payloads for pointer and keyboard paths. Check a non-integer/odd-step configuration
  (for example step `0.1`) for floating-point noise later in S4.
- **S3 — Range slider, equality formatting and form integration.** Start `18–162` seconds.
  Tab to each handle, drag both, and use keys. Expect distinct accessible names/values,
  stable focus identity per handle, an ordered pair that cannot cross, formatted `0:18` and
  `2:42` initially, and no step-button changes while handles move. Submit a named range and
  inspect form entries: expect both values; a disabled control contributes none. Record
  whether one handle keeps its identity when values meet.
- **S4 — Signed centre-origin and custom value labels.** Move `-0.7 → 0 → +0.7` with range
  `-3…3`, step `0.1`. Expect signed formatting, a centred fill/line origin, and no
  floating-point artefacts. Check a named quality mapping where value `3` reads "High"
  visually and accessibly (displayed label and accessible value agree; the underlying numeric
  value remains available where the contract requires it). Also test a start-origin variant
  for comparison.
- **S5 — Pointer/touch, stretch, cancellation and reduced motion.** Compare track press,
  continuous drag, drag beyond the bounds, pointer cancel/lost capture, and release with both
  mouse and touch (or an evidenced touch emulation). Expect glide only from a track press,
  bounded value while dragging outside the track (visual stretch if designed must not change
  the reported out-of-range value), restored track/layout after release or cancel, and commit
  emitted only at release/settle. Enable reduced motion: expect glide and stretch removed
  while values still update. Verify teardown during an active drag/listener.
- **S6 — Both directions, themes, responsive and accessibility output.** Test LTR and RTL and
  every profile theme at narrow and wide widths with long labels, long formatted values and a
  notch/safe-area clearance where applicable. Check visible focus per handle, contrast of
  track/fill/text/focus per theme (measured), and no overlap/clipping. Record screen-reader
  output and touch evidence separately; a resting screenshot cannot satisfy either.
- **S7 — Variants, ticks and slot composition.** Verify tick marks (at least at min/max and
  intermediate steps), fill vs line-only variants, custom label/value formatting, and
  increment/decrement controls in their enabled/disabled/bound states. Exercise consumer slot
  composition (custom label/value content and any exposed child parts) with safe fallbacks
  when content is absent, and check layout at the narrowest width. Confirm variants are
  configured through the public contract rather than separate siblings unless the contract is
  genuinely incompatible.
- **S8 — Ownership, communication and implementation responsibilities.** Confirm one owner
  per committed value: parent-controlled values render directly and emit proposals; the
  uncontrolled owner's value survives unrelated rerenders; compound children read the root's
  exposed context/attributes and keep no committed shadow copy. Record the classes of
  responsibility (`native` / `spark` / `spark-composite` / `custom` / `deferred`): native
  used where sufficient, Spark evaluated against installed parts where an interaction
  contract exists, custom JavaScript justified with teardown. Check two independent slider
  instances do not share state, disabled emits no change/commit and is not focusable per the
  contract, and external parent updates during a drag follow the owner's rule. Record any
  contradictory or undocumented behaviour as a finding.

## Pass criteria

- Every check is executed and marked pass with evidence; unexecuted checks keep the benchmark
  open.
- Both controlled and uncontrolled modes, single and range values, and change vs commit
  behave as documented with a single owner per value and no mirrored state or event loops.
- Keyboard, pointer and touch paths are evidenced separately; focus, naming and values are
  accessible; reduced motion removes non-essential motion; form participation is observed.
- Native/Spark/custom responsibilities are assigned per the approved classification and
  installation evidence, with no invented parts, attributes or payload keys.

## Fail criteria

Wrong step/Page/Home/End mapping or double movement; crossover or unstructured ranges;
floating-point noise; output that ignores bounds; mirrored controlled state or circular
events; events on disabled controls; commit emitted during drag; missing focus or lost handle
identity; inaccessible or duplicate names; centre-origin/fill/line or tick errors; RTL or
theme breakage; reduced motion ignored; leaked listeners/observers; Spark forced where native
suffices or absent parts assumed; guessed payload keys; static validation or a filled-bar
screenshot presented as runtime proof; unapproved project edits.

## Evidence required

Per check: environment (project, branch, editor build, installed Spark build/version if any),
skills revision, date, steps, expected vs observed, and evidence (event log with payloads,
accessibility snapshots, keyboard and touch recordings, form entry dump, measured contrast
pairs, screenshots per theme/direction/width, teardown/console output). Include the component
inspection summary and the verification report levels L1–L5 with unverified items named.
