# Nordkit component documentation standard

How to document a Nordkit component (`nk-*`) for both human developers and AI agents. The reusable template is `templates/nordkit-component-doc.md`; a completed, evidence-limited worked example is `examples/nordkit/nk-data-gauge.md`. Document what is evidenced; mark gaps explicitly — never invent APIs, defaults, payloads, tokens, or test results to fill a section.

## 1. Structure: essential vs optional

**Essential sections (always present; write `Not applicable — <reason>` or `Unknown — evidence needed` rather than omitting silently):**

| # | Section | Minimum content |
|---|---|---|
| 1 | Component name & purpose | Exact component name, one-paragraph job, when to use / not use, closest alternative |
| 2 | Concept definition | Framework-independent definition: what it is, what it is not, visual/behavioural essence |
| 3 | Implementation status | Lifecycle state (Discovered … Released), verification level with evidence path, evidence limits |
| 4 | Anatomy | Public parts/slots/child components; visual structure; private internals named as private |
| 5 | Installation / dependencies | Required tokens/themes/provider/components/packages in install order; source/licence; or `project-local — no install recorded` |
| 6 | Basic usage | Minimal, copy-ready composition or clearly labelled illustrative snippet; state whether verified |
| 7 | Attributes | Table: name · type · default · required · description · notes. Do not list unverified names as real |
| 8 | Events & payloads | Event names, trigger, payload fields and source (documented/observed); mark unobserved payloads Unknown |
| 9 | Slots / child components / exposed capabilities | Contract for each; how consumers target them |
| 10 | State ownership | Owner model, controlled/uncontrolled support, defaults, reset, disabled, external updates |
| 11 | Accessibility & interaction | Roles/names/values, keyboard, pointer/touch, focus, reduced motion; mark runtime unverified separately |
| 12 | Implementation decisions & source references | ADR/decision summary, source pin/reference, deviations; no unverified claims |
| 13 | Verification & test coverage | What was tested, how, result (pass/fail/blocked/not run), evidence location; open checks |
| 14 | Known limitations & troubleshooting | Evidence-backed limitations, workarounds, failure modes; unknown sections marked |

**Optional / conditional sections (include only when relevant to the component; otherwise omit with one-line `Not applicable`):**

- Variants, sizes, colours (component family with visual options)
- Design tokens & CSS custom properties (when the component consumes/exposes them)
- Controlled usage and uncontrolled usage (expanded examples when both modes exist)
- Responsive behaviour, bidirectional (RTL/LTR) support, form integration
- Interaction details beyond the summary; composition examples; edge cases
- Version history (required once released/versioned; for unversioned pilots record `Not versioned`)
- Wiring/diagram notes and migration notes (when replacing an earlier contract)

The 39 documentation concerns from the repository brief map onto these sections: 1–4 → sections 1–3/12; 5–7 → 5/Anatomy; 8–10 → 7; 11–12 → 8; 13–15 → 9; 16–18 → 10; 19–22 → optional variants/tokens; 23 → tokens/CSS vars; 24–26 → 11; 27–29 → optional responsive/RTL/reduced motion; 30 → form integration; 31 → usage/composition; 32–34 → limitations/troubleshooting; 35–38 → 12–13; 39 → version history.

## 2. Evidence rules

1. Every statement carries either a source reference (file, benchmark result, extraction sheet, MCP read) or an explicit label: **Verified / Documented / Repo-reported / Recommended / Unknown**.
2. Static study ≠ runtime verification. Screenshots do not prove keyboard, focus, events, or form behaviour.
3. Unknown attribute names, defaults, events, or tokens are written as `Unknown — not evidenced` with the follow-up needed; they are never guessed.
4. Update the document only from saved, verified evidence; include the pinned skills revision and date for any new claim.
5. Keep one document per public component; internal parts may share a family page but must be marked internal.

## 3. Minimum viable documentation for simple components

A presentational leaf still needs: name/purpose, concept definition, status, anatomy, usage, API (attributes/slots or explicit `none`), accessibility notes, verification status, source/decision references. Omit irrelevant sections explicitly instead of padding them. A simple Badge page should be short; a compound Slider page needs state, keyboard, ranges, and form sections.

## 4. Review checklist

- [ ] All essential sections present or explicitly not applicable/unknown.
- [ ] API names/types/defaults match saved project evidence; no invented fields.
- [ ] State ownership matches `references/state-ownership.md`.
- [ ] Accessibility claims distinguish static vs runtime evidence.
- [ ] Verification status honest (not run / blocked not reported as passed).
- [ ] Source/licence/attribution and implementation decisions recorded.
- [ ] Works for a human scanning the page and an agent looking for exact contract values.
