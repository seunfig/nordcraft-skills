# Benchmark 04 — Native bounded meter — NOT RUN (blocked)

- **Status:** NOT RUN — BLOCKED (no authorised runtime access; nothing passed)
- **Date:** 2026-12-31
- **Spec:** `benchmarks/04-gauge.md` (revised this date; IDs G1–G8)
- **Target environment:** Nordcraft project `NORDKITV14`, branch `start`; pilot components
  `nk-data-gauge` and `nk-data-gauge-demo` (**Repo-reported** in `lessons/component-pilots.md`)
- **Skills revision at record time:** branch `skills/concept-first-pilots`, commit `d1403b7`
  (Phase 5 validation fix); this record is committed on the same branch
- **Executor:** repository maintainer session using the available MCP tool surface,
  read-only attempt only
- **Project edits / GitHub writes to target:** none

This record is **not** a benchmark result in the pass/fail sense. It documents that the
benchmark could not be executed, precisely what access is missing, and everything needed to
run it safely later.

## Access attempted and evidence

| Attempt | Result |
|---|---|
| `tools.nordcraft.branches_search({ projectShortId: "NORDKITV14" })` | Error: `The project NORDKITV14 does not exist, or you don't have access to it.` |
| `tools.nordcraft3.branches_search({ projectShortId: "NORDKITV14" })` | Same error (`The project NORDKITV14 does not exist, or you don't have access to it.`) |
| `tools.nordcraft3.projects_search({})` | Lists only `newrubies`, `sapphire_leia_organa_sure_spider`, `teal_qui_gon_jinn_important_cro_`; `NORDKITV14` is absent |

**Missing access:** a Nordcraft MCP session authorised to read project `NORDKITV14` on branch
`start` (and, separately, explicit authorisation to create or edit any test fixture/page).
No editor build, installed package build, component source, runtime state, screenshot, or
accessibility tree from `NORDKITV14` was available.

## Validation categories

| # | Category | Status | What is needed |
|---|---|---|---|
| 1 | Repository structural validation | Run locally outside this benchmark (see PR CI) | Reproducible via `python3 scripts/check_*.py` |
| 2 | Static skill evaluation | Not run | An agent trial session using the pinned skills SHA and `benchmarks/04-gauge.md` |
| 3 | Documentation consistency | Not run | Read-only inspection of `nk-data-gauge` docs/contract in the project |
| 4 | Component implementation inspection | **Blocked** — no access | Read-only read of `nk-data-gauge` and `nk-data-gauge-demo` on branch `start` |
| 5 | Browser runtime verification | **Blocked** — no access | Editor preview/browser session |
| 6 | Interaction verification | **Blocked** — no access | Update/motion/interruption checks (read-only meter; see G4–G5) |
| 7 | Accessibility verification | **Blocked** — no access | Accessibility tree / screen-reader output and announcement capture |
| 8 | Visual verification | **Blocked** — no access | Theme × width screenshots, contrast measurement |
| 9 | Regression testing | **Blocked** — no access | Repeat pilot regressions from `lessons/component-pilots.md` |

## Reproducible execution instructions

1. Obtain authorised read-only MCP access to `NORDKITV14` branch `start`; record the editor
   build, installed package builds, project, branch, date, and the skills SHA in force.
2. Read `WORKFLOW.md`, `benchmarks/04-gauge.md`, `skills/component-concept-analysis/SKILL.md`,
   its `references/implementation-strategy.md`, and `skills/nordcraft-docs/SKILL.md`.
3. Fill the capability preflight and execution agreement (`templates/confirmation-gate.md`)
   for a read-only inspection; request a separate approval for any fixture edit.
4. Read-only inspect `nk-data-gauge` and `nk-data-gauge-demo`: record attributes and defaults,
   events, variables, formulas, workflows/lifecycle/actions, nodes/SVG structure, tokens
   consumed, and the state owner. Note anything the repository pilot record claims
   (optional maximum falls back to 100; saved SVG structure required correction).
5. Confirm or prepare fixtures in an isolated demo (only with explicit approval) — see below.
6. Execute G1–G8 in the running preview. For each check capture steps, expected vs observed,
   and evidence; mark `passed`, `failed`, `blocked` or `not run`.
7. Fill `templates/verification-report.md` (L1–L5) and copy the outcome to
   `benchmarks/results/04-gauge-<date>-<agent>.md`. Do not mark a check passed without
   observed evidence.

## Required fixtures and scenarios

| Fixture / scenario | Purpose | Existing evidence | Status |
|---|---|---|---|
| Minimal parent with only a label and `72`, no explicit maximum | Default-maximum fallback and 72% reading (G1) | Pilot record says `nk-data-gauge` supplies 100 when omitted; demo exercises 15/20 | To inspect/confirm in project |
| Explicit 0–100 parent at `0`, `72`, `100` body values | Normalisation and endpoints (G1–G2) | — | Prepare/test |
| 0–20 parent at `15` | Non-default range → 75%, accessible 15 / max 20 (G1) | `nk-data-gauge-demo` exercises 15/20 (**Repo-reported**) | Inspect demo |
| Out-of-range inputs `-1`, `101`; equal/inverted bounds; empty/non-numeric value | Clamping and invalid-input behaviour (G2, G7) | — | Prepare/test |
| Unsorted bands (`Critical 90`, `Healthy 0`, `Filling up 70`) moving 69 → 70 → 90 → 89 → 69; renamed band | Inclusive thresholds and text agreement (G3) | — | Prepare/test |
| Update sequence `95 → 12 → 81`; scroll in/out twice; unmount mid-animation; reduced-motion on before mount and during update | Motion, semantics target, reduced motion, teardown (G4–G5) | — | Prepare/test |
| Narrow/wide parents × every profile theme × long labels × `9 → 10 → 100` | Responsive, overlap, token/theme contrast (G6) | — | Prepare/test |
| Second simultaneous instance with different range/bands/label | Reuse and state independence (G8) | — | Prepare/test |

If creating these fixtures requires project edits, stop and request separate authorisation;
do not modify the live project from this benchmark.

## Expected results (contract summary)

| Check | Expected |
|---|---|
| G1 | Omitted maximum behaves as 100; `72` reads 72%; `15/20` reads 75% with accessible current 15 and maximum 20; fill matches normalised fraction |
| G2 | `-1` clamps to 0, `101` clamps to 100; no foreground remnant at 0; complete 270° sweep at 100 |
| G3 | Labels inclusive at 70 and 90 in both directions; renaming the reached band updates visible and accessible text together |
| G4 | One entrance on half-visibility scroll; `95 → 12 → 81` settles at 81 without overshoot; accessible value during motion reports target 81 |
| G5 | Reduced motion arrives immediately; unmount mid-animation leaves no observers/callbacks/errors |
| G6 | No overlap/clipping at narrow/wide widths, long labels or 9→10→100; units aligned; measured theme contrast meets the profile threshold; colours resolve from tokens |
| G7 | Undefined/invalid inputs render a documented fallback without NaN/undefined/exceptions; precision and units defined and consistent; accessible value equals rendered value |
| G8 | Second instance configures the same contract; no shared state; native implementation without forced Spark; custom JS (if any) justified, teardown-evidenced |

## Manual verification checklist

- [ ] Access confirmed and environment recorded (project, branch, editor build, package builds, skills SHA)
- [ ] Read-only component inspection completed and saved; installed contract recorded
- [ ] G1 default fallback and 15/20 non-default range evidenced (visual + accessible)
- [ ] G2 clamping, zero endpoint and 100 full sweep evidenced
- [ ] G3 unsorted bands, inclusive thresholds in both directions, rename agreement evidenced
- [ ] G4 single entrance, interruption settling at 81, target-not-frame semantics evidenced
- [ ] G5 reduced motion (before mount and during update) and teardown documented
- [ ] G6 themes × narrow/wide × long labels × 9→10→100 captured; contrast measured
- [ ] G7 empty/invalid/decimal/custom-unit/equal/inverted bounds evidenced with documented fallback
- [ ] G8 reuse instance, no shared state, classification and custom-logic justification recorded
- [ ] No unapproved project edits; no fabricated results
- [ ] Result written to `benchmarks/results/04-gauge-<date>-<agent>.md` and verification report L1–L5 updated

## Exit criteria

Change status only when all G1–G8 checks have observed evidence in an authorised session or a
later approved fixture run. Until then this benchmark remains **NOT RUN — BLOCKED**, and any
claim about `nk-data-gauge` runtime behaviour remains open.
