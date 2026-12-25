# Benchmark checkpoint 01C-FULL — PARTIAL (zero errors, runtime pending)

- Date: 2026-12-25 · Agent: Nordcraft in-editor AI · Skills SHA:
  `bdd5b2fd9f2c42eb4e5fe6d64a4061e16a14f9dc` · Workflow B · Branch `start`
- Files modified: 8 (so-field, so-field-label, so-field-info,
  field-input-container, so-field-text, so-field-email, so-field-number,
  so-field-password-toggle) · Validated: 10 · Rollbacks: none

## Criteria

| # | Criterion | Verdict |
|---|---|---|
| 1 | Whole-family validation zero errors | **PASS** (11 errors → 0; warnings 24→8, info 37→24 — not "clean", itemised below) |
| 2 | Same generated ID across provider/label/input, one live snapshot | **PARTIAL** (provider + exposed agree; label target resolves in isolated preview; text-input ID in same mount unknown — separate previews are separate mounts and prove neither agreement nor mismatch) |
| 3 | Manual association/focus/stability evidence | **PENDING USER** |
| 4 | Per-file diff + rollback report | **PASS** (rollback order: provider first, then 7 consumers, revalidate 10 files) |

No L4 claimed. Canonicalisation: 6 duplicate provider formulas + 6 workflows
retired after rewiring all subscribers (inputId ← label/text/email/number/
password-toggle; fieldValue/isRequired/describedBy ← text/email/number;
isFocused ← input-container/field-info); project-wide searches confirmed zero
remaining legacy keys. 01C-FULL-02 closed at validation level (all 4
password-toggle bindings pass; password provider untouched; runtime toggle
behaviour not exercised).

## Remaining diagnostics (all pre-existing, dispositioned)

Warnings (8): orphan label slot (field-label), orphan default text +
**unknown global uuid initializer** (field-info — see below), unused legacy
type formula + toggle workflow (field-password, provider cleanup excluded),
orphan label text (password-toggle), unused `loading` variable + orphan title
(example-field). Info (24): legacy-name metadata on retained named
formulas/workflows, attributes never supplied by instances (`value`,
`defaultValue`, `inputMode`) — contract preserved, not unresolved subscriptions.

## New findings

- **Field-info initializer defect (confirmed static):** `so-field-info` still
  uses a bare `uuid` initializer the validator reports returns `null` — risks
  helper-text description association independently of the repaired
  input/label association. Needs its own narrow gate (proven built-in `Id`
  form); excluded from FULL by Agent correctly.
- **Alert-dialog inventory:** `so-alert-dialog-content` shares the bare-`uuid`
  pattern for both `titleId`/`descriptionId`; possible legacy consumer-ref
  mismatches flagged for a separate gate. No edits, no mounted verdict.

## Manual evidence requested (closes criteria 2–3)

In Play mode on `example-field` (Full name variant), one continuous mount:
label `for` vs text-input `id` (identical non-empty strings expected);
label-click focuses input; ID unchanged after typing, blur, and label
refocus (no remount); provider `inputId` state if editor exposes it.
Optional: password visibility toggle regains focus.
