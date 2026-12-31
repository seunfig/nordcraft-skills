---
name: component-concept-analysis
kind: planning
status: experimental
workflows: [A, B]
description: Convert an unfamiliar component into a testable, framework-independent contract before choosing its implementation.
requires: []
---
# Component concept analysis

Use through WORKFLOW.md before classification for a new interaction, unfamiliar source or proposed sibling of an existing component. Study is read-only. Output templates/extraction-sheet.md, not a build. For simple components use one paragraph and one acceptance case; omit irrelevant sections with reasons.

## 1. Separate intent from delivery

Choose one intent in the agreement, independently of clipboard A or native B:

- **Faithful port**: pinned source governs recipe, API and behavior; map platform constraints explicitly. Never claim parity without evidence.
- **Design-system adaptation**: with profile approval, the destination governs identity, tokens and public conventions. List borrowed responsibilities and every deliberate difference. Do not import another design system's palette or imply source compatibility.
- **Original**: derive from independently specified user needs and platform semantics. Record references honestly. Do not relabel a source adaptation as original to bypass rights or pinning requirements.

Unknown rights block adaptation. Separate reuse from redistribution. Resolve any profile conflict before building.

## 2. Remove framework names from the brief

Describe the job and closest alternative. Identify visible parts, semantic parts and optional children. Trace inputs → normalized values → display → emitted events. Identify each state owner. Specify pointer, touch, keyboard, focus and accessible output. Explain geometry at both endpoints and a non-default range, visual hierarchy and theme roles. Specify motion trigger, interruption, settling, cleanup and reduced motion. Test missing inputs, zero, invalid ranges, long text and narrow containers. Identify dependencies by responsibility, not source package name.

## 3. Choose the smallest fit

Inspect existing consumers first. Reuse a matching contract; configure purely visual differences; compose independent parts. Create a sibling only for incompatible semantics, interactions or public contract, or explicit owner direction. Record why existing consumers remain safe.

Classify native / spark / spark-composite / custom / deferred. Inspect installed public parts before selecting Spark. Record rendering, calculations and motion separately: an SVG meter with a browser animation action can still be native. Prefer derived formulas for presentation; justify each browser action and its teardown.

## 4. Resolve state ownership

One writer per committed value. Controlled: render parent input and emit a proposed change; test a parent rejecting it. Uncontrolled: one primitive or wrapper owns edits, not both. If a wrapper owns local state it controls the primitive. Initial input is not a continuous reset signal. Never mechanically mirror a controlled value into local state. Document reset and mode changes. Transient focus, pointer position and animated frames do not own business data.

## 5. Make a falsifiable prediction

For each critical behavior write setup, action, expected visible and semantic results, and evidence needed. Distinguish untested from failed. See benchmarks/04-gauge.md and benchmarks/05-panel-slider.md. Return to the workflow approval gate; this skill never authorizes edits.
