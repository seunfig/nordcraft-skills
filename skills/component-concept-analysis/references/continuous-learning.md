# Continuous learning — capture, review, promotion

Purpose: capture engineering lessons after implementation, debugging, verification, or benchmark runs without turning one project's incident or preference into a universal rule. The record shape is `templates/learning-record.md`; project pilot observations live in `lessons/`; benchmark evidence lives in `benchmarks/results/`.

## 1. What to record

Record when an observation changes future decisions, corrects an earlier belief, reveals a platform limitation, or is required to reproduce a fix. Each record must contain:

- **Context** — project, branch, environment/editor/package builds (or `not recorded`), skills revision, date, evidence link.
- **Component or pattern** — exact public/internal name and location; do not generalize from a name alone.
- **Original objective** and **initial assumption** — what was expected before the observation.
- **Observed problem** — what actually happened, with the smallest reproducible setup and action.
- **Root cause** — confirmed evidence versus hypothesis, labelled as such.
- **Evidence** — files/read paths, saved rereads, validation output, screenshots, recordings, MCP responses. No invented test results, dates, URLs, or history.
- **Resolution** — exact correction, alternatives considered, scope and side effects.
- **Verification method and result** — action, expected, actual; mark `passed`, `failed`, `blocked`, `not run`. Static/runtime/accessibility/visual evidence are separate.
- **Generalisable lesson** — the reusable principle, if any, stated without project-specific token names or preferences.
- **Applicability** — project / primitive / platform / general; affected components; exceptions and counterexamples.
- **Confidence** — observed (one instance) / reproduced (multiple runs or independent instances) / independently verified (separate reviewer or test).
- **Related skills, references, benchmarks; source provenance; follow-up work.**

Keep component-specific decisions local to the extraction sheet/ADR. Only the "generalisable lesson" is a candidate for canonical guidance.

## 2. Evidence and claim labels

Use the repository's claim vocabulary: **Direct observation · Official documentation · Verified implementation · Inference · Recommendation · Hypothesis · Unverified assumption**. State which one applies; never present inference or a single observation as verified platform behaviour. A hypothesis remains a hypothesis until a test and evidence are recorded. Do not backfill plausible evidence.

## 3. Promotion process (never automatic)

Canonical skills, references, templates, and patterns are not rewritten automatically from a lesson. Promotion requires a reviewed pull request.

1. **Draft** — author records the lesson in `lessons/` or `benchmarks/results/` using the template. Confidence is usually `observed`.
2. **Review** — a second reviewer (human or a separate agent run) checks: evidence exists; reproduction steps work; root cause is distinguished from hypothesis; scope/applicability is not overstated; exceptions are stated; no secrets, private tokens, or third-party text are included.
3. **Reproduce / corroborate** — required before generalising beyond one project. Independent instances, separate benchmark runs, or platform documentation raise confidence. If it cannot be reproduced, keep it local and state the limitation.
4. **Promote** — only after review, make a separate change to the destination skill/reference/template/pattern; link the lesson; keep the lesson as historical evidence. Promotion must preserve backwards compatibility or document the change.
5. **Supersede** — when new evidence contradicts old guidance, record the superseding lesson and update the destination explicitly. Never silently rewrite history; keep the earlier record and mark its status.

## 4. Review checklist for promoting a lesson

- [ ] Every factual claim has evidence or an explicit claim label.
- [ ] Environment/revision recorded; limits of static evidence stated.
- [ ] Component-specific preference is not written as a platform rule.
- [ ] Counterexample/exception recorded and applicability bounded.
- [ ] Related skills/benchmarks updated in the same or linked change.
- [ ] Reviewer named (or `pending`), date recorded, destination reference named.
- [ ] No fabricated provenance, no copied restricted code/documentation.

## 5. Preventing rule drift

- Prefer extending an existing skill over creating a duplicate canonical instruction; cite the single source of truth.
- Contradictions found during review are reconciled in the owning skill (for example state ownership in `references/state-ownership.md`), not duplicated in each lesson.
- A lesson from one project cannot make a wrapper, token, or theme convention mandatory across the library.
- If evidence is insufficient to choose between competing rules, state both as conditional and mark `Unknown`; request the missing runtime/documentation evidence.
