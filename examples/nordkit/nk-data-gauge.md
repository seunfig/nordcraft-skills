# nk-data-gauge — bounded gauge display

> **Worked example for the Nordkit documentation standard** (`skills/component-concept-analysis/references/documentation-standard.md`, template `templates/nordkit-component-doc.md`).
> **Status: evidence-limited draft — not a published API reference.** Every field below is either sourced to repository evidence or explicitly marked `Unknown — evidence needed`. This example intentionally shows how to document a component when repository evidence is thin: unknown attributes, payloads, and test results are not invented.
> Evidence sources: `lessons/component-pilots.md` (NORDKITV14 / branch `start`, skills reference `14209ce`, editor and installed package builds not established) and `benchmarks/04-gauge.md` (target acceptance contract only — not evidence that the installed component already satisfies it). Claim labels: **Repo-reported** (one project observation), **Recommended** (target contract), **Unknown**.

## 1. Summary and status

| Field | Value |
|---|---|
| Component name / path | `nk-data-gauge` (project component; demo exists as `nk-data-gauge-demo`) |
| Purpose (job) | **Repo-reported:** bounded gauge display in the NORDKITV14 pilot; supplies a default maximum of 100 when the maximum input is omitted. |
| Concept definition | **Recommended target contract (benchmark 04):** a read-only single-value meter communicating magnitude/progress within bounds; it is not an input control and does not require Spark Core. The installed component's full contract beyond the pilot observations is **Unknown**. |
| Use when | Presenting a bounded scalar value visually with optional label/unit/caption — exact published guidance **Unknown — evidence needed**. |
| Do not use when / alternative | Input/slider use: see `nk-slider-panel` pilot notes; formal guidance **Unknown — evidence needed**. |
| Implementation status | Implemented in NORDKITV14 / `start` (pilot); repository evidence does not establish lifecycle beyond that. |
| Verification status | **Not verified at runtime.** Repository pilot observations only; benchmark 04 **NOT RUN / BLOCKED** (see `benchmarks/results/04-gauge-not-run-2026-12-31.md`). |
| Evidence limits | Only one project observation record exists in this repo; editor/package builds not recorded; no saved component export or full attribute list inspected. |
| Version / source | Not versioned — project-local. |
| Last updated / skills revision | 2026-12-31 (doc example) · pilot reference `14209ce`. |

## 2. Anatomy

- **Repo-reported:** rendered SVG structure containing a **track**, a **foreground**, a **percentage unit**, and a **caption**. After save, these were rebound/corrected because the saved SVG structure required correction; the cause of the initial omission was not established.
- Public parts / slots / child components: **Unknown — evidence needed** (no saved composition or export in repo).
- Private internals: **Unknown**.

## 3. Installation and dependencies

- Theme/tokens required: **Unknown** — no token names recorded for this component.
- Provider / parent context required: **Unknown**.
- Components / packages / actions / formulas required: **Unknown** (Spark usage not recorded; benchmark 04 recommends no Spark requirement for the concept).
- Source/licence/attribution: project-local NORDKITV14 component; licence **Unknown**.
- Install method: **Not recorded** (project-local component).

## 4. Usage

**Unknown — evidence needed.** The repository records that `nk-data-gauge-demo` exercises the 15/20 (non-default maximum) case, but no saved composition snippet exists in this repo. Inspect and copy the saved composition from NORDKITV14 / `start` before publishing a usage example.

## 5. API

### Attributes

| Attribute | Type | Default | Required | Description | Notes / evidence |
|---|---|---|---|---|---|
| Gauge maximum (exact attribute name not recorded) | **Unknown** | `100` when omitted | optional | Upper bound reference | **Repo-reported:** `lessons/component-pilots.md`; explicitly compare minimal parent at 72 with explicit 0–100 and 0–20 parent at 15 |
| Other public attributes (value, label, minimum, bands, formatting) | **Unknown** | **Unknown** | **Unknown** | Benchmark 04 defines a target contract (label, value, min, max, bands, unit) but does not prove the installed component exposes these names | **Unknown — inspect NORDKITV14 / `start` `nk-data-gauge` before documenting** |

### Events

| Event | Trigger | Payload | Evidence |
|---|---|---|---|
| Events, if any, are not recorded in repository evidence | **Unknown** | **Unknown** | Do not assume none exist; inspect saved component |

### Slots, child components, exposed capabilities

**Unknown — evidence needed.**

## 6. State ownership

- Owner model: read-only display in the benchmark target contract; installed state ownership details **Unknown**.
- Controlled / uncontrolled usage, reset, disabled: **Unknown / not observed**.
- External value updates: benchmark 04 tests updates and interruption; installed behaviour **not verified**.

## 7. Variants, sizes, colours, and tokens

- Variants/sizes/colours: **Unknown**.
- Design tokens / CSS custom properties: **Unknown** — no token names recorded for this pilot.
- Theme contrast: **Not measured** for this component; benchmark 04 G6 requires measurement per theme.

## 8. Interaction and accessibility

- The concept is non-interactive; **expected** accessible meter semantics (name, current value, bounds) are defined in benchmark 04 G1–G4 as acceptance criteria, **not as verified installed behaviour**.
- Keyboard/pointer/touch/focus: **Not applicable for a read-only meter unless the installed component adds interaction — Unknown**.
- Form integration and bidi: **Unknown**.
- Reduced motion: benchmark 04 G5 requires immediate target under reduced motion and no lingering observers/callbacks; **not verified**.
- Responsive behaviour: benchmark 04 G6 tests narrow/wide, long labels, 9 → 10 → 100; **not verified**.
- Evidence status: static repo pilot observations only; runtime/accessibility/visual checks **not run**.

## 9. Edge cases, limitations, troubleshooting

- **Repo-reported edge:** omitted maximum must fall back to 100; the demo also exercises a 0–20 range at 15. Verify minimal parent (no explicit max) at 72 against explicit 0–100, and 0–20 at 15.
- **Repo-reported failure:** saved SVG structure required correction (track, foreground, percentage unit, caption rebound); after any edit, reread saved children and verify both paths, percentage sign, and caption render together.
- Known limitations: **Unknown beyond the pilot notes**; invalid/empty input behaviour, NaN handling, and band thresholds are **Unknown** (benchmark 04 G2/G3/G7 define checks to run).
- Troubleshooting: if parts do not render together after save, reread saved children first (pilot lesson); root cause of initial omission was not established.

## 10. Implementation decisions and source references

- Classification (native / spark / spark-composite / custom / deferred): **Unknown — not recorded in pilot evidence.** Benchmark 04 evaluates an appropriate native implementation choice (SVG + derived formulas) and does not require Spark.
- Key decisions: optional maximum with explicit 100 fallback (observed need); saved SVG structure requires post-save reread (observed need). ADR links: **None recorded**.
- Source references: `lessons/component-pilots.md` (pilot observations, NORDKITV14 / `start`, skills reference `14209ce`); `benchmarks/04-gauge.md` (acceptance contract, not implementation evidence).
- Deviations: **Unknown**.

## 11. Verification and test coverage

| Scenario | Method | Result | Evidence |
|---|---|---|---|
| Pilot observations (optional max, saved SVG structure) | Repo pilot record | Repo-reported observation; cause not established | `lessons/component-pilots.md` |
| Benchmark 04 acceptance checks G1–G8 | Runtime / accessibility / visual harness | **NOT RUN — BLOCKED** (NORDKITV14 access unavailable 2026-12-31) | `benchmarks/04-gauge.md`, `benchmarks/results/04-gauge-not-run-2026-12-31.md` |
| Full attribute/event inspection | Read-only component inspection | **Not run** | Needs access to NORDKITV14 / `start` |

- Open findings: verify fallback, rendering, meter semantics, clamping, bands, motion interruption, reduced motion, responsive/theme/contrast, invalid values, reuse.

## 12. Version history

| Version | Date | Change | Migration note |
|---|---|---|---|
| Not versioned | — | Pilot component in NORDKITV14 / `start`; doc example recorded 2026-12-31 | None |
