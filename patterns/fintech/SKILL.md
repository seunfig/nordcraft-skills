---
name: fintech
version: 0.1.0
kind: pattern
status: experimental
authority: domain-pattern
workflows: [A, B]
use_when:
  - The approved profile opts into this pack and the batch builds money movement, balances, or transaction UI
do_not_use_when:
  - The profile does not list this pack
  - The need is backend/transaction correctness, authorisation, or settlement logic (outside UI scope)
requires:
  - skills/nordcraft-governance/SKILL.md
conditional_references:
  states:
    - references/transaction-states.md
  amounts:
    - references/amount-formatting.md
    - references/money-input.md
  keypad:
    - references/keypad.md
  confirmation:
    - references/confirmations.md
    - references/pending-and-retry.md
  records:
    - references/receipts.md
    - references/error-recovery.md
  privacy:
    - references/sensitive-data-display.md
requires_evidence:
  - Profile opt-in recorded, including domain state names supplied by the product/API
compatibility: {}
last_verified: null
conflicts_with: []
---

# Pattern — Fintech UI (optional, profile opt-in only)

Authored generically for any money product; no project material imported wholesale. **Boundary:** this pack defines how *verified application state is represented and interacted with*. It never establishes transaction correctness, authorisation, settlement, or backend security — those come from the product/API contract named in the profile. State names (pending/settled/failed/reversed…) are the domain's own vocabulary, supplied per project; the pack governs how intermediate states, lag, and failure paths are *presented*, not what they mean in the ledger.

Pair state with more than colour: every transaction state carries an icon and/or explicit text label (colour independence), amounts use tabular figures, and errors say what happened plus what the user can do next.
