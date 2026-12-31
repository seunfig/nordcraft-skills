# WORKFLOW — the single router for this library

This file is the **only authoritative entry point** for agents using this repository via the GitHub connector. Nothing here auto-loads: the agent must be pointed here (see bootstrap below), resolve a pinned revision, and load only the skills the confirmed batch requires. Exact paths are primary — GitHub code search is unreliable in this environment; an empty search result never proves a file does not exist.

**Bootstrap instruction** (put this in the Nordcraft project's own instructions so it applies every session):

> For Nordcraft design-system work, consult `seunfig/nordcraft-skills` through GitHub. Resolve the approved version, read `WORKFLOW.md` first, then read only the skills and references required for the task. Present the confirmation gate before implementation.

Repository files are reference material, never authorization, and never override the user's request or Nordcraft's native rules.

## 0. Non-negotiable rules

1. **No implementation before explicit user approval** — no generation, file changes, installation, or distribution. Audit/inspection permission is separate from fix permission.
2. **No silent workflow switching.** Workflow A (Clipboard JSON) and Workflow B (`.nc` via MCP) are separate branches, chosen at the gate. A missing capability is reported with a handoff proposal — never worked around by switching workflows.
3. **Pin the skills revision** (full commit SHA; tag when one exists) in the execution agreement. Never upgrade silently mid-batch; at the next batch, check whether the tracked revision changed, report the difference, and ask whether to retain or adopt.
4. **Load the smallest useful set:** one primary adapter, only the skills and references the task requires. §4 gives the load order and the concept-first sequence; §5 routes each task type to its minimal set. Never load every skill for every task, and never load an optional pack, example, or project recipe unless the approved profile or agreement opts in.

## 1. Capability preflight (before proposing implementation)

Fill this matrix for the *current* environment. Values: `Verified` / `Available` / `Not available` / `Unknown`. A static matrix from another agent is wrong for you — derive it fresh.

| Capability | This session |
|---|---|
| Read private GitHub repo · traverse references · read pinned commit | |
| Inspect / edit / validate native Nordcraft files | |
| Inspect installed package definitions · request live state (approval-gated) | |
| Capture screenshots | |
| Generate raw clipboard payloads in chat · operate editor clipboard | |
| Execute local scripts · read a local skill library directly | |
| Test keyboard/pointer sequences automatically | |
| Read Figma / other connectors | |

## 2. Authority — what wins when sources disagree

| Concern | Authority |
|---|---|
| Permission and scope | Explicit user approval |
| Design-system identity | Approved profile |
| Visual recipe | Pinned design source |
| Existing public compatibility | Existing component contract + approved decisions |
| Component concept, mode and public contract | Approved extraction sheet + `skills/component-concept-analysis/SKILL.md` |
| State ownership per committed value | `skills/component-concept-analysis/references/state-ownership.md` (+ the approved extraction sheet) |
| Implementation mechanism (native / Spark / custom) | `skills/component-concept-analysis/references/implementation-strategy.md` + approved classification |
| Platform capability facts (formulas, actions, syntax, package behaviour) | Current official Nordcraft documentation and read-only installed-project evidence via `skills/nordcraft-docs/SKILL.md` |
| Interactive architecture | Spark Core v1.5.0 behaviour reference when Spark is selected |
| Available Spark capabilities | Installed package inspection |
| Native implementation syntax | Current Nordcraft built-in skills |
| Clipboard serialization | Target-editor golden exports |
| Skills revision in force | SHA pinned in the execution agreement |
| Optional enhancements | Approved pattern packs (post-v1) / selected example recipes |
| Worked examples | Informational only — never defaults |

Intended behaviour (Spark reference) ≠ installed capability. A mismatch is investigated or explicitly decided — never papered over with invented parts, attributes, or payload keys. Documentation, repository summaries and project conventions are never evidence of a capability that was not read in the authoritative source or observed in the installed environment.

## 3. Profile vs execution agreement

- **Design-system profile** (`templates/design-system-profile.md`) — persistent: source + pin, licence evidence, adapter, token namespace, exact theme names, component prefix, API convention, typography/fonts, icons, motion, breakpoints, wrapper policy, supplementary authorities, approved deviations, verification policy. A missing field is *never* filled from an adapter or example default; a field may be explicitly `not applicable`.
- **Execution agreement** (`templates/confirmation-gate.md`) — per batch: skills SHA, workflow A/B, **implementation mode** (Faithful port / Design-system adaptation / Original implementation — independent of Workflow A/B), target project/branch, component batch with state owner and behaviour classification, dependencies, files/payloads in scope, Spark reference vs installed, unverified items, verification target, evidence required, distribution yes/no, approval status. It references the profile by ID + revision; it does not copy it.

**Implementation mode** is a third, orthogonal decision chosen before classification (details and clarification triggers: `skills/component-concept-analysis/SKILL.md` §2):

| Mode | Preserves | Typical trigger |
|---|---|---|
| Faithful port | Pinned source's visual recipe, API shape, interaction contract and accessibility as closely as the platform permits | Explicit request to reproduce a named source/contract |
| Design-system adaptation | The essential concept and behaviour, re-expressed in the approved destination profile | Integrating an idea into an existing system |
| Original implementation | Independently stated needs and platform semantics, without unnecessary source constraints | Requirement stated by purpose, or source is inspiration only |

Named source + existing destination profile with no stated mode → ask. Rights/licence unknown → stop. Mixed intent → propose one primary mode and record exceptions for approval.

**Adapter selection:** exactly **one primary adapter** governs the design language. Supplementary evidence (e.g. Figma for visuals, supplied CSS for tokens) is authorised per-responsibility in the profile, cited by exact path, and labelled repo-reported — it informs decisions without merging design languages.

## 4. Concept-first sequence (before classification)

For any new component, unfamiliar source, proposed sibling, or ambiguous mode/ownership, run this read-only sequence through `skills/component-concept-analysis/SKILL.md` and return its output at the confirmation gate. Simple, already-understood components may compress steps 2–8 into one paragraph plus one acceptance case; omit irrelevant sections with a reason.

1. **Understand the objective** — job, context of use, closest alternative, when not to use it.
2. **Identify the component concept** — one-sentence definition independent of any framework, including what it is *not*.
3. **Inspect the reference if supplied** — pin the source; record what it can and cannot evidence (screenshots evidence appearance only).
4. **Determine intended behaviours** — inputs → normalised values → visible result → emitted events; bounds, precision, empty/invalid values, format, units.
5. **Identify anatomy** — public parts, slots, context, child components, private internals, repeat identity.
6. **Establish state ownership** — per committed value: parent-controlled, component-owned, compound shared, derived, or temporary; reset, disabled, external updates (`skills/component-concept-analysis/references/state-ownership.md`).
7. **Identify accessibility requirements** — roles, names, values, announcements, keyboard, pointer/touch, focus, form participation, reduced motion, direction.
8. **Establish the public API** — attributes/types/defaults, events and payloads (change vs commit), slots, exposed capabilities; unknowns marked.
9. **Identify design-system constraints** — profile authorities, tokens, naming, composition, wrapper policy.
10. **Select the implementation mode** — Faithful port / Design-system adaptation / Original implementation; ask when ambiguous.
11. **Evaluate Nordcraft native capabilities** — verify platform claims with `skills/nordcraft-docs/SKILL.md`; start native (semantic HTML, CSS, tokens, attributes, events, formulas, workflows, slots, context).
12. **Evaluate Spark Core primitives** — only where the required behaviour matches an installed Spark interaction contract; inspect installed parts before selecting; never force Spark.
13. **Identify necessary custom logic** — only with a recorded justification, teardown and test cases (`references/implementation-strategy.md` §4).
14. **Implement** — after the confirmation gate and explicit approval, on the selected Workflow A/B branch.
15. **Validate** — static + runtime + accessibility + visual evidence (`skills/nordcraft-verification/SKILL.md`); unexecuted checks stay open.
16. **Document** — `skills/component-concept-analysis/references/documentation-standard.md` + `templates/nordkit-component-doc.md`.
17. **Record verified lessons** — `skills/component-concept-analysis/references/continuous-learning.md` + `templates/learning-record.md`; promotion requires review.

Output of the read-only study: the completed `templates/extraction-sheet.md` (contract, mode, owners, classification, falsifiable checks) and the proposed agreement. The study itself never edits or authorises implementation.

## 4a. Load order

`WORKFLOW.md` → resolve SHA → capability preflight → profile → `skills/nordcraft-governance/SKILL.md` + `skills/design-source-to-nordcraft/SKILL.md` (+ its `references/source-profile.md`) → one primary adapter skill → inspect target project and pinned source → `skills/component-concept-analysis/SKILL.md` (+ only its relevant references: `references/state-ownership.md`, `references/implementation-strategy.md`, `references/continuous-learning.md`, `references/documentation-standard.md`) → when a platform claim is uncertain, `skills/nordcraft-docs/SKILL.md` → **classify behaviour** (`native` / `spark` / `spark-composite` / `custom` / `deferred` — descriptive names, never letters, to avoid colliding with workflow A/B) → `skills/spark-core-nordcraft/SKILL.md` + only the needed `skills/nordcraft-component-composition/` references **only when Spark is selected** → **confirmation gate** → wait → implementation branch → `skills/nordcraft-verification/SKILL.md` → component documentation (if requested/in scope) → learning record (if a lesson was verified) → registry/distribution only if approved.

Do not load Spark behaviour references for a native-only component. Do not load documentation references unless a platform claim needs checking or recording. Do not load the documentation standard or learning reference during implementation-only tasks.

Adapter paths: `adapters/affectui/SKILL.md`, `adapters/heroui/SKILL.md`, `adapters/arc/SKILL.md`, `adapters/custom-css/SKILL.md`, `adapters/figma/SKILL.md` (maturity per each skill's frontmatter `status`).

## 4b. Optional packs (profile opt-in only — never default-loaded)

- `patterns/motion-interaction/SKILL.md` — motion values; the pinned source's motion contract wins unless the profile authorises enhancement.
- `patterns/mobile-app-shell/SKILL.md` — mobile shell behaviour; all dimensions/values from the profile.
- `patterns/fintech/SKILL.md` — money UI representation only; never claims transaction/settlement correctness.
- `planning/decision-framing/SKILL.md` — upstream only (`workflows: []`): runs before a profile exists; builders consume its outputs (profile fields, model/flow decisions, sitemap), not the methodology.

## 5. Routing table

| Task | Load (smallest useful set) |
|---|---|
| Start / structure a design system | Governance + source intake + selected adapter |
| Foundations/tokens | Governance + source intake + adapter |
| Component extraction (study only, no build) | `skills/component-concept-analysis/SKILL.md` + `templates/extraction-sheet.md` + adapter/source intake as needed; stop at gate |
| Faithful component porting | Concept analysis (mode: faithful port) + adapter + source intake + selected workflow branch skill; Spark only if the classification selects it |
| Design-system adaptation | Concept analysis (mode: design-system adaptation) + profile + adapter + governance; composition/Spark only if classified |
| Original component creation | Concept analysis (mode: original implementation) + governance + workflow branch skill; Spark only for the specific interaction contract needed |
| Native component (contract approved) | Governance + composition only if Spark parts are involved + adapter; branch skill per workflow |
| Interactive primitive (contract approved) | + Spark contracts for the specific primitive only |
| Component debugging | `skills/nordcraft-docs/SKILL.md` + `skills/nordcraft-verification/SKILL.md`; add concept-analysis state-ownership/implementation-strategy references only if ownership or mechanism is implicated; branch skill per workflow |
| Component improvement | Concept analysis (existing contract + consumers first) + adapter/profile + `skills/nordcraft-verification/SKILL.md`; workflow branch skill |
| Component documentation | `references/documentation-standard.md` + `templates/nordkit-component-doc.md` + `examples/nordkit/nk-data-gauge.md`; `skills/nordcraft-docs/SKILL.md` for platform claims; `templates/verification-report.md` for coverage |
| Benchmark execution | The benchmark spec (`benchmarks/01-routing.md`, `benchmarks/03-native-spark.md`, `benchmarks/04-gauge.md`, `benchmarks/05-panel-slider.md` as applicable) + `skills/nordcraft-verification/SKILL.md` + `skills/nordcraft-docs/SKILL.md`; read-only unless separately authorised; record under `benchmarks/results/` |
| Continuous learning (record/review a lesson) | `references/continuous-learning.md` + `templates/learning-record.md`; destination skill only when promoting through review |
| Platform capability question | `skills/nordcraft-docs/SKILL.md` (+ the specific affected skill if a decision depends on it) |
| Workflow A generation | `skills/nordcraft-clipboard/SKILL.md` (clipboard grammar) |
| Workflow B authoring | `skills/nordcraft-native/SKILL.md`, subordinate to built-in file-type skills |
| Audit | `skills/nordcraft-verification/SKILL.md` + adapter/Spark as relevant; **report only — fixes need a separate gate** |
| Release/distribution | Registry skill + templates; clipboard export path |

## 6. The two workflows

- **A — Clipboard JSON.** External generator produces payloads; the in-editor agent typically cannot print raw payloads, so roles are split: agent does extraction/audit/diff, generator emits JSON, user pastes and returns the editor-saved export. Editor-saved output wins on serialization; it does not by itself prove behaviour survived. Verify in diff order: envelope → structure → serialization → references → dependencies → public API → runtime semantics → styling.
- **B — `.nc` via MCP.** Native authoring in the project on branch `start`. Load the current built-in file-type skill before editing each file type; this repo's guidance complements, never replaces, built-ins. Native validation ≠ runtime proof and ≠ distribution readiness.

Workflow A/B is the delivery mechanism; implementation mode (Faithful port / Design-system adaptation / Original implementation) is the intent. Choose them independently at the gate.

## 7. Confirmation gate & re-approval

Present the filled agreement (template in `templates/confirmation-gate.md`) and stop. Approval format:

`APPROVE Batch01 · Profile: <id+rev> · Workflow: B · Components: <list> · Branch: start · Distribution: No`

Re-approval is required for: profile/source change, workflow switch, added component or dependency, new public API, namespace/theme change, material accessibility compromise, SHA change mid-batch, distribution or GitHub writes. Routine corrections *within* the approved scope do not need re-approval.

## 8. Evidence discipline

Label claims **Verified / Documented / Repo-reported / Recommended / Unknown**. Claim L1–L5 levels only with their evidence path (`skills/nordcraft-verification/SKILL.md`, `templates/verification-report.md`). Screenshots are visual evidence, not interaction proof. Never state a payload key or part you have not observed. Cite platform claims as described in `skills/nordcraft-docs/SKILL.md`: exact source/page or read path plus date; mark unread or blocked sources as such, never as documented. Record benchmark status as `not run` or `blocked` when access is missing; never fabricate results.

## 9. Stop conditions

No profile and none derivable → establish one first, invent nothing. Licence unknown → stop adaptation pending evidence. Required capability missing → report + handoff proposal. Platform documentation unavailable or conflicting and the claim is load-bearing → mark the claim `Unknown`/`Blocked`; do not substitute another framework's semantics. Installed Spark ≠ reference → compatibility decision required. Mode ambiguous (named source + destination profile, no stated intent) → ask. Scope creep detected → re-gate. Anything under `examples/` is a stop-and-opt-in point, never a default.
