# Error recovery (money flows)

- Errors say **what happened** and **what the user can do next**, in plain language — no codes alone, no blame ("you entered" → "the amount must be…").
- **Distinguish kinds:** validation (fixable inline, entered data preserved), network/unknown outcome (→ `pending-and-retry.md`), domain refusal (insufficient funds etc. — state the fact and the next action), system failure (apologise, preserve work, give a support path).
- Entered data survives errors and navigation within the flow; retyping an amount or recipient after a failure is a defect.
- Error placement is adjacent to the field/action it concerns and also summarised where the flow has multiple fields; colour is never the only error signal.
- Recovery actions are real: "Try again" re-runs only safe operations; "Check status" queries rather than resubmits money movement.
- Empty states (no transactions yet) are designed, not blank: what this place will show, and the primary action, in plain language.
