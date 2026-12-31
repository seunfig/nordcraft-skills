---
name: component-concept-analysis
version: 0.2.0
kind: planning
status: candidate
authority: component-concept-intake
workflows: [A, B]
use_when:
  - Studying an unfamiliar component, reference implementation, or proposed sibling before any implementation
  - Choosing between faithful port, design-system adaptation, and original implementation
  - Deciding state ownership, native-vs-Spark responsibility, or whether custom logic is justified
do_not_use_when:
  - The component contract, mode, and ownership are already approved and the task is implementation only
  - The task is a pure platform-documentation check (use nordcraft-docs)
requires: []
conditional_references:
  state:
    - references/state-ownership.md
  implementation:
    - references/implementation-strategy.md
  learning:
    - references/continuous-learning.md
  documentation:
    - references/documentation-standard.md
requires_evidence:
  - Pinned source or written requirement (or an explicit original-implementation brief)
  - Licence/rights evidence for any non-original source
compatibility: {}
last_verified: null
conflicts_with: []
---

# Component concept analysis

Use through `WORKFLOW.md` before classification for a new interaction, an unfamiliar source, a proposed sibling of an existing component, or any mode/ownership ambiguity. This study is **read-only**: it returns a contract, an implementation recommendation, and falsifiable checks — never edits and never authorizes a build. Output `templates/extraction-sheet.md`; for a simple, already-understood component use one paragraph and one acceptance case, and omit irrelevant sections with a reason.

## 1. What the component is — not how a framework wrote it

Separate the concept from every reference implementation:

| Question | Answer it without naming a framework |
|---|---|
| What is it? | One-sentence concept definition, including what it is *not* |
| What problem does it solve? | Job, context of use, closest alternative, when not to use it |
| How does it behave? | Inputs → normalised values → visible result → emitted events. Include bounds, precision, empty/invalid values, format and units |
| How does it look? | Visual parts, anatomy, geometry at endpoints and a non-default range, hierarchy, theme roles |
| How is state managed? | Committed value, derived values, temporary interaction state, owner(s), reset, disabled, external updates |
| How is it composed? | Public parts, slots, context, child components, repeat identity, private internals |
| How is it accessed? | Pointer, touch, keyboard, focus order/visibility, names, roles, values, announcements, form participation, reduced motion, reading/bidi direction |
| How does the reference implement it? | Observed source contract and mechanics — **evidence, not target architecture** |
| How should Nordcraft implement it? | Smallest fitting responsibility split (see `references/implementation-strategy.md`) |

**Reference sources** may be React, Vue, Svelte, Angular, plain HTML/CSS, Web Components, headless component libraries, design-system documentation, Figma specifications, screenshots, existing Nordcraft components, or a written description. The method is deliberately source-agnostic: add a new source by pinning what it provides and recording what it cannot evidence. Never import a framework's prop names, lifecycle hooks, DOM assumptions, or state patterns without deciding they belong to the public contract.

For every claim that comes from a reference, mark its basis: **Verified / Documented / Repo-reported / Recommended / Unknown**. A screenshot evidences appearance at rest, not interaction. A React prop is not automatically a Nordcraft attribute.

## 2. Choose the implementation mode (independent of Workflow A/B)

Select exactly one mode in the execution agreement; Workflow A (clipboard) or B (native) is chosen separately at the gate.

- **Faithful port** — the pinned reference governs visual recipe, API names/shape, interaction contract, and accessibility as closely as the target platform permits. Use when the explicit objective is to reproduce that component (or its contract must remain source-compatible). Platform constraints and omissions are recorded as explicit deviations; never claim parity without live evidence.
- **Design-system adaptation** — the *concept and essential behaviour* survive, while the approved destination profile governs identity, tokens, naming, composition, and visual conventions. Use when integrating the idea into an existing system. List what is borrowed, what changed deliberately, and do not import the source palette or imply source API compatibility.
- **Original implementation** — derive the component from independently stated user needs and platform semantics, without inheriting unnecessary reference constraints. Use when the requirement is described by purpose or the source exists only as inspiration. Record references honestly; never relabel an adaptation as original to bypass rights, attribution, or pinning.

Selection rules and when to ask:

1. Explicit user intent wins. A named source plus "match/port/replace exactly" points to faithful port; "in our system's style/API" points to adaptation; a need without a source points to original.
2. Named source + existing destination profile but no stated mode → **ask** whether to preserve the source contract or adapt it to the profile.
3. Rights/licence unknown → **stop** adaptation until evidence exists. Separate reuse from redistribution.
4. Source unavailable, incomplete, or only a screenshot → state what it can and cannot evidence; ask before filling gaps. Do not invent API or interaction from resemblance.
5. Mixed intent (for example source API with destination visuals) → propose a primary mode and record the specific exceptions for approval; do not silently blend modes.

## 3. Choose the smallest fit

Inspect existing consumers before proposing anything new:

- **Reuse** a matching contract; **configure** purely visual differences; **compose** independent released parts. Create a **sibling** only for incompatible semantics, interaction, or public contract, or explicit owner direction. Record why existing consumers remain safe.
- Classify each responsibility as **native / spark / spark-composite / custom / deferred**. Inspect installed public parts before selecting Spark; installed capability outranks the reference. Never force Spark where native Nordcraft capability is sufficient, and never recreate a complex accessible interaction from scratch without first evaluating a suitable primitive. Details and justification rules: `references/implementation-strategy.md`.
- Record rendering, calculation, and motion separately — an SVG meter with a browser animation action can still be a native component overall. Prefer derived formulas for presentation; justify every custom action and its teardown.
- Resolve state ownership explicitly before implementation: `references/state-ownership.md` reconciles parent-controlled, component-owned, shared/compound, derived, and temporary state. One writer per committed value; no mirrored copies.

## 4. Make a falsifiable prediction

For every critical behaviour, write the **setup → action → expected visible result → expected accessible/semantic result → evidence needed**. Cover at least: default inputs, boundary and out-of-range values, empty/invalid inputs, keyboard and pointer/touch, focus, disabled, change versus commit, controlled parent rejection/external update, reset, theme/width extremes, reduced motion, and teardown. Distinguish **not run**, **blocked**, **failed**, and **passed**; an untested claim stays open. See `benchmarks/04-gauge.md` and `benchmarks/05-panel-slider.md` for the benchmark shape.

Return to the `WORKFLOW.md` approval gate with the completed extraction sheet and proposed mode. After implementation and verification, record verified lessons with `references/continuous-learning.md` and `templates/learning-record.md`; document the component with `references/documentation-standard.md`.
