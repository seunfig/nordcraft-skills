# 01C-FULL gate — scope amendment (password-toggle subscriber)

- Skills SHA pinned for batch: `a9e54bb28285ecc4faa253aaae0184e3aa8dbd7b` (main, 0.2.0-dev)
- Agent finding: fifth legacy `inputId` subscriber is `so-field-password-toggle`,
  outside the originally named FULL file list; removing its legacy subscription
  requires a scope decision before editing.

## Static verification (branch export `nordcraft-export-heroui-start.json`)

Legacy exposed formula `1c9kdN` (→ `Variables.inputId`) is referenced by exactly:
`so-field-label`, `so-field-text`, `so-field-email`, `so-field-number`,
`so-field-password-toggle`. Legacy required-state `WQB5-8` and describedBy
`Bj5uWr` are referenced by `so-field-text`, `so-field-email`, `so-field-number` only.
`so-field-password-toggle` contains only the legacy input-ID binding
(no required/describedBy bindings; own formula: `toggleLabel`).

## Decision (user approval drafted 2026-12-25)

Include `so-field-password-toggle` in 01C-FULL scope, limited strictly to
rewiring its legacy subscription to the canonical exposed `inputId` formula.
Excluding it would leave the legacy formula undeletable and finding
01C-SPIKE-01 open. No other scope expansion authorised by this amendment.
Manual evidence plan (Agent-refined): in `example-field`, record label click
from outside the field, typing, blur + refocus without remount; show label
target + input ID before/after plus same-instance provider ID if visible.
