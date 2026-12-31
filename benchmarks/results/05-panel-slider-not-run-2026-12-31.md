# Benchmark 05 — Compound panel slider — NOT RUN (blocked)

- **Status:** NOT RUN — BLOCKED (no authorised runtime access; nothing passed)
- **Date:** 2026-12-31
- **Spec:** `benchmarks/05-panel-slider.md` (revised this date; IDs S1–S8)
- **Target environment:** Nordcraft project `NORDKITV14`, branch `start`; pilot components
  `nk-slider-panel` and `nk-slider-panel-demo` (**Repo-reported** in `lessons/component-pilots.md`)
- **Skills revision at record time:** branch `skills/concept-first-pilots`, commit `d1403b7`
  (Phase 5 validation fix); this record is committed on the same branch
- **Executor:** repository maintainer session using the available MCP tool surface,
  read-only attempt only
- **Project edits / GitHub writes to target:** none

This record documents non-execution, the missing access, and the reproducible procedure. It
does not assert any pass or fail of the slider implementation.

## Access attempted and evidence

| Attempt | Result |
|---|---|
| `tools.nordcraft.branches_search({ projectShortId: "NORDKITV14" })` | Error: `The project NORDKITV14 does not exist, or you don't have access to it.` |
| `tools.nordcraft3.branches_search({ projectShortId: "NORDKITV14" })` | Same error |
| `tools.nordcraft3.projects_search({})` | Lists only `newrubies`, `sapphire_leia_organa_sure_spider`, `teal_qui_gon_jinn_important_cro_`; `NORDKITV14` is absent |

**Missing access:** a Nordcraft MCP session authorised to read project `NORDKITV14` on branch
`start` (plus separate authorisation for any test fixture edits/pages). No component source,
installed package parts, event declarations, runtime state, screenshots, form entries or
accessibility tree were available.

## Validation categories

| # | Category | Status | What is needed |
|---|---|---|---|
| 1 | Repository structural validation | Run locally outside this benchmark (see PR CI) | Reproducible via `python3 scripts/check_*.py` |
| 2 | Static skill evaluation | Not run | Agent trial session with pinned skills SHA and `benchmarks/05-panel-slider.md` |
| 3 | Documentation consistency | Not run | Compare documented API against inspected component |
| 4 | Component implementation inspection | **Blocked** — no access | Read-only read of `nk-slider-panel` and `nk-slider-panel-demo` on branch `start` |
| 5 | Browser runtime verification | **Blocked** — no access | Editor preview/browser session |
| 6 | Interaction verification | **Blocked** — no access | Keyboard, pointer, touch, drag, form submission capture |
| 7 | Accessibility verification | **Blocked** — no access | Names/values, focus identity, announcements, RTL |
| 8 | Visual verification | **Blocked** — no access | Theme × width × direction screenshots; contrast measurements |
| 9 | Regression testing | **Blocked** — no access | Pilot regressions from `lessons/component-pilots.md` |

## Reproducible execution instructions

1. Obtain authorised read-only MCP access to `NORDKITV14` branch `start`; record project,
   branch, editor build, installed `sparkcore` package build/version (if used), date, and the
   skills SHA in force.
2. Read `WORKFLOW.md`, `benchmarks/05-panel-slider.md`,
   `skills/component-concept-analysis/SKILL.md` with its `references/state-ownership.md` and
   `references/implementation-strategy.md`, and `skills/nordcraft-docs/SKILL.md`. If Spark is
   involved, also read `skills/spark-core-nordcraft/SKILL.md`, its `references/primitives/slider.md`
   and `references/controlled-state.md`.
3. Fill the capability preflight and execution agreement for read-only inspection first;
   request separate approval for fixture edits.
4. Inspect `nk-slider-panel` and `nk-slider-panel-demo` read-only: attributes/defaults,
   events and payloads (change vs commit), variables, formulas, workflows, lifecycle/actions,
   contexts/exposed capabilities, slots, and node structure. Verify which mechanism owns each
   committed value and what the installed Spark parts (if any) expose.
5. Confirm or prepare fixtures in an isolated demo (only with explicit approval) — see below.
6. Execute S1–S8 in the running preview, capturing logs and evidence per check. Test
   controlled and uncontrolled modes separately; test mouse and touch separately.
7. Fill `templates/verification-report.md` (L1–L5) and copy the outcome to
   `benchmarks/results/05-panel-slider-<date>-<agent>.md`. No check is passed without
   observed evidence.

## Required fixtures and scenarios

| Fixture / scenario | Purpose | Existing evidence | Status |
|---|---|---|---|
| Single-value slider, uncontrolled: initial `24`, edit, parent rerender | Retain edit; initial prop is not a reset (S1) | Pilot mentions `nk-slider-panel` stable wrappers and demo-constrained zoom track (**Repo-reported**) | Inspect/prepare |
| Controlled slider at `0`: reject then accept a proposal | Parent-owned source of truth (S1, S8) | — | Prepare/test |
| Zoom slider 25–400, step 5, page 50, buttons ±25 | Keyboard, large steps, bound-button disabling, move from 100 (S2) | `nk-slider-panel-demo` constrains zoom track (**Repo-reported**) | Inspect demo |
| Range slider 18–162 s, formatted `m:ss`, named form control, disabled state | Two handles, ordered pair, focus identity, format, form entry (S3) | — | Prepare/test |
| Centre-origin slider -3…3 step 0.1, signed formatting, named quality mapping 3→High | Signed values, centred fill, accessible custom label (S4) | — | Prepare/test |
| Pointer/touch harness: track press, drag, out-of-bounds drag, cancel, release, reduced motion, unmount mid-drag | Glide/stretch/commit semantics, reduced motion, teardown (S5) | — | Prepare/test |
| LTR/RTL × every theme × narrow/wide × long labels/values; notch clearance | Focus, contrast, overlap, bidirectional layout (S6) | Pilot notes primary-mark solid focus colour vs button gradient; contrast not yet measured | Inspect/test |
| Variants: ticks, fill vs line, custom label/value slot content, inc/dec controls | Variants and composition (S7) | — | Prepare/test |
| Two independent slider instances; disabled control; external update during drag | State isolation, disabled and external-update rules (S8) | — | Prepare/test |

If creating these fixtures requires project edits, stop and request separate authorisation.

## Expected results (contract summary)

| Check | Expected |
|---|---|
| S1 | Uncontrolled edit survives rerender; initial prop does not reset after init; controlled display follows parent on reject/accept; mode change and reset documented |
| S2 | `100` + plus → `125`; Right → `130`; Page Up → `180`; Home → `25`; End → `400`; one movement per input; bound buttons disabled; change/commit payloads recorded |
| S3 | Distinct handle names/focus identity; ordered pair; initial `0:18`/`2:42`; step buttons unaffected; named range submits both values; disabled contributes none |
| S4 | `-0.7 → 0 → +0.7` signed without float noise; centred origin; quality 3 displays "High" visually and accessibly |
| S5 | Glide only on track press; bounded value during out-of-bounds drag; restored track on cancel/release; commit at settle; reduced motion removes glide/stretch; no leaked listeners |
| S6 | LTR/RTL and themes render without overlap/clipping at narrow/wide; visible focus per handle; measured contrast passes; screen-reader output recorded separately |
| S7 | Ticks, fill/line variants, custom labels and inc/dec controls work through the public contract; slots have safe fallbacks; narrow layout intact |
| S8 | One owner per committed value; no mirrored state/circular events; two instances independent; disabled emits nothing; native/Spark/custom responsibilities match installed evidence |

## Manual verification checklist

- [ ] Access confirmed and environment recorded (project, branch, editor build, installed Spark package if any, skills SHA)
- [ ] Read-only component inspection completed; contract, events, payloads and owner recorded
- [ ] S1 uncontrolled retain/edit, default timing, controlled reject/accept and reset evidenced
- [ ] S2 step, page, Home/End, ± controls, bound disabling and payloads evidenced
- [ ] S3 range ordering, per-handle focus identity, formatting, form entries and disabled exclusion evidenced
- [ ] S4 signed values, centre origin, no float noise, custom label visible and accessible evidenced
- [ ] S5 mouse and touch press/drag/stretch/cancel/release, reduced motion and teardown evidenced
- [ ] S6 LTR/RTL, themes, widths, focus visibility, contrast measured, screen-reader output recorded
- [ ] S7 ticks, fill/line, inc/dec controls, slots and narrow layout evidenced
- [ ] S8 ownership, independence, disabled behaviour, external update and mechanism responsibilities evidenced
- [ ] No unapproved project edits; no fabricated results
- [ ] Result written to `benchmarks/results/05-panel-slider-<date>-<agent>.md` and verification report L1–L5 updated

## Exit criteria

Change status only when all S1–S8 checks have observed evidence in an authorised session or a
later approved fixture run. Until then this benchmark remains **NOT RUN — BLOCKED**, and
runtime claims about `nk-slider-panel` remain open.
