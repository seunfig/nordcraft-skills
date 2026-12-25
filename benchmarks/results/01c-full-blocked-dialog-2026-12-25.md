# Benchmark checkpoint 01C-FULL — BLOCKED at dialog gate (SHIFT DESIGN SYSTEM)

- Date: 2026-12-25 · Agent: Nordcraft in-editor AI · Skills SHA:
  `a9e54bb28285ecc4faa253aaae0184e3aa8dbd7b` · Workflow B · Branch `start`
- Sources: Agent live report + updated branch export
  `nordcraft-export-heroui-start(1).json` (commit `60410338…`, static diff
  vs prior export: exactly 2 components differ — `so-field`, `so-dialog-content`).
- Modified: dialog ID initializers only (retained, reversible). Field
  rewiring/dedupe: **not started**. Rollbacks: 0.

## What happened

Identical spike-proven built-in `Id` initializer applied to `titleId` and
`descriptionId`: validation warnings 2→0, saved + reread confirmed — but live
snapshot showed both variables and exposed formulas as `null`. Agent stopped
per gate. No alternative form attempted.

Updated export serialization (both components):
`{"type":"function","name":"@toddle/Id","arguments":[],"display_name":"Id"}`.

## Hypotheses (ranked, unverified)

1. **Mounting/portal evaluation (most plausible):** `so-dialog-content` sits
   inside the Spark portal (`example-dialog` host; title/description consume
   its context). Portal content plausibly mounts only when open, so a
   closed/unmounted snapshot reads `null` regardless of initializer validity.
   Contrast `so-field` (always-mounted `example-field` instances evaluated live).
2. **Stale editor snapshot** after save.
3. **Context-specific initializer failure** (least supported: validation passed;
   identical form evaluated live in `so-field`).

Resolution requires a mounted, open dialog observation (diagnostic gate);
do not generalise either result across mounting contexts until then.

## Completed inventory (from Agent report)

Legacy subscribers: `inputId` ← label, text, email, number, password-toggle
(5); `fieldValue`/`isRequired`/`describedBy` ← text, email, number (3 each);
`isFocused` ← input-container, field-info (2). `so-field-password` already
consumes the named contract. Workflow legacy→named mapping verified by
action lists (blurField, focusField, emitInput, emitChange,
registerDescription, syncControlled).

## Finding 01C-FULL-02 — password-toggle additional errors (P1, scope decision)

Beyond its legacy ID subscription (in FULL scope), `so-field-password-toggle`
has 4 baseline errors: 2 field-ID resolution, 1 password-provider named
input-type formula, 1 password-provider named toggle workflow. The latter two
are outside the current amendment and may block zero-error family validation;
explicit scope decision required before FULL resumes.

## Open register

01A-01 badge contrast (P1, excluded) · 01C-SPIKE-01 consumer context (P1,
not started) · 01C-FULL-01 dialog live IDs null (P1, blocking) ·
01C-FULL-02 password-toggle provider bindings (P1, scope decision).
