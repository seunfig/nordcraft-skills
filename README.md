# nordcraft-skills

Agent skills for building production-grade, accessible, token-driven design systems natively in **Nordcraft**, using **Spark Core** behaviours and **any design system the user brings** (affectUI, HeroUI, Arc, custom CSS, or Figma-derived tokens) via a per-project design-system profile.

> **Status:** restructuring toward a general, source-agnostic library (see `WORKFLOW.md` for the single router and `MIGRATION.md` for the phased path/rename map). Baseline tag `v0.0.0-baseline` preserves the pre-refactor library at `d99346b`. Skill renames in `MIGRATION.md` are **not** in effect until their phase lands — paths in the table below are the current ones.

Connect this repository to your Nordcraft project agent (GitHub connection) so the in-editor agent can read and follow these skills. Each skill lives in `skills/<name>/SKILL.md` (open_skill-style layout); reference files sit next to their skill.

## Skills

| Skill (`skills/…`) | Role |
|---|---|
| `nordcraft-clipboard` | Clipboard paste-JSON grammar (Workflow A): paste modes (files/nodes/sections/css-variables), formulas (apply-only, positional args, 98 `@toddle/*` formulas), workflows/actions, bare-vs-`{formula}` wrapping, contexts (subscription + provider-keyed reads), routes, APIs, truthiness, golden examples. Inner shapes verified against `nordcraftengine/nordcraft` core types; paste envelopes are editor-observed. |
| `spark-core-nordcraft` | Spark Core **v1.5.0** behavioural reference: all 25 primitives, controlled/uncontrolled attribute pairs, portal positioning, transition classes/events, `sc-provider`, `sc-button` contract, utilities (`sc-roving-focus`, `sc-swipe-handler`, `addListener`, `uuid`), changelog traps, and a clearly-labelled Rubies wrapper appendix (project conventions, not Spark Core API). |
| `adapters/affectui` | Port **free, classic-style** affectUI components (affectui.com) into Nordcraft: MCP/registry source intake, extraction sheets, native-vs-Spark decisions, `--aui-*` token tiers, contrast pairs, motion recipes, A/B/C/D classification. Classic only — never `-clean` slugs; free/MIT only. Includes `references/` (extraction sheet + verified patterns). |
| `nordcraft-native` | Nordcraft MCP `.nc` Diff DSL skill (Workflow B; subordinate to Nordcraft built-in file-type skills). |
| `nordcraft-governance` | Nordcraft-native governance: seven-layer architecture, three-tier tokens, profile-derived theme contract, naming, lifecycle statuses, semver/deprecation for paste-distributed assets. |
| `nordcraft-verification` | Verification levels L1–L5 with separate Workflow A/B evidence paths, runtime/a11y/visual checks, audit severity, worst-case data. |
| `nordcraft-registry` | Packaging & distribution: dependency manifests, editor-saved exports as artifacts, compatibility fixtures, validation levels L1–L5, release/upgrade rules, two-repo model. |
| `adapters/heroui` | HeroUI **v3 web** (free Apache-2.0 core) ports: version-pinned extraction across React + styles package + themes, Tailwind utility resolution, React Aria → Spark mapping, `--hui-*` token namespace. Pro/NextUI/v2/Native excluded. |
| `adapters/arc` · `adapters/custom-css` · `adapters/figma` | Experimental adapter stubs (intake/planning-ready; implementation readiness not claimed). |
| `design-source-to-nordcraft` | **Source-agnostic** porting methodology: profile any design source (licence, tokens, style system, behaviour base, API conventions), then run the invariant extract→map→generate→validate pipeline. Dedicated adapters above outrank it for their library; Arc profile included. |
| `nordcraft-component-composition` | Recipe-driven fast composition mined from the SPARK CORE DEMO export: proven `so-*` wrapper chains (dialog/popover/select/tabs/toast/field/button…), provider composition, loading-overlay and context patterns — copy the chain, bind attrs, style at the recipe surface. |
| `component-concept-analysis` | Concept-first component engineering (planning, read-only): framework-independent concept study, three implementation modes (faithful port, design-system adaptation, original implementation) with selection rules and clarification triggers, state-ownership reconciliation, native-first/Spark-when-needed implementation strategy, continuous-learning and Nordkit documentation standard references. Output: `templates/extraction-sheet.md`. |
| `nordcraft-docs` | How to locate, interpret, verify and cite authoritative Nordcraft documentation: source trust order, category routing, formula/action/composition/package verification, conflicts and stale information, undocumented behaviour and limitation records, unavailable-documentation handling, and avoiding invented platform capability. |

## Workflow & templates

**Start with [`WORKFLOW.md`](WORKFLOW.md)** — the single router for what to load for each task: concept-first sequence and implementation modes, extraction/porting/adaptation/original/debugging/improvement tasks, documentation, benchmark execution, continuous learning, release and upgrade. Canonical record shapes live in [`templates/`](templates/) (component manifest, verification report, release checklist, migration guide, source inventory, extraction sheet, learning record, and the Nordkit component documentation standard `templates/nordkit-component-doc.md` with an evidence-limited example at `examples/nordkit/nk-data-gauge.md`).

Phase 5 material: concept analysis in `skills/component-concept-analysis/SKILL.md` (references for state ownership, implementation strategy, continuous learning and documentation standard), platform documentation guidance in `skills/nordcraft-docs/SKILL.md`, and benchmark specs `benchmarks/04-gauge.md` + `benchmarks/05-panel-slider.md`. Runtime results for benchmarks 04/05 are **not run (blocked)** — see `benchmarks/results/04-gauge-not-run-2026-12-31.md` and `benchmarks/results/05-panel-slider-not-run-2026-12-31.md`.

## How the pieces fit

- **affectUI / Arc / HeroUI** (external sources, via their MCPs/registry/docs) — *what to build, how it should look/behave*. HeroUI v3 (free OSS, React Aria + Tailwind Variants) is a third source option: its semantics map strongly onto Spark Core, its BEM CSS (`heroui-inc/heroui` `packages/styles`) is the visual recipe, and its Pro tier stays out of scope like affectUI/Arc Pro.
- **`spark-core-nordcraft`** — *how interactive behaviour works* (headless primitives, accessibility, keyboard, focus).
- **`nordcraft-clipboard`** (Workflow A) / **`nordcraft-native`** (Workflow B) — *how to implement*, selected per batch at the confirmation gate.
- **`examples/build-plans/arc-to-nordcraft-plan.md`** — the study-to-JSON workflow: inventory → tokens → atoms → Spark compounds → composites → pages, with the golden-example verification loop (paste → test → copy saved component back → diff). Worked example, not a default.

## Ground rules (all skills agree)

1. Editor-saved golden JSON outranks docs and skills when they conflict; re-copy from the editor when pastes fail.
2. Tokens before components; dependencies before consumers.
3. Named formulas via `type:"apply"` only; contexts need provider exposure **and** consumer subscription, read by provider key + formula key.
4. Nordcraft truthiness: only `false`/`null`/`undefined` are falsy (`""`, `0`, `[]` are truthy).
5. Spark event payloads are undocumented — inspect the installed component live, never guess payload keys.
6. Project conventions (e.g. Rubies `so-*` wrappers) are labelled as such and are never presented as Spark Core / Nordcraft APIs.
7. One writer per committed value; state ownership is chosen per value (`skills/component-concept-analysis/references/state-ownership.md`), with no mirrored controlled props.
8. Native Nordcraft capabilities first; Spark only where an installed primitive provides the required interaction contract; custom JavaScript only with a recorded justification and teardown.
9. Claims stay evidence-labelled (Verified / Documented / Repo-reported / Recommended / Unknown). Runtime checks that were not executed are `not run` or `blocked`, never passed.
