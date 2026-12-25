# Transaction states (presentation rules)

- **Use the domain's state vocabulary verbatim** (from the API/profile), including intermediate states: initiated → pending/processing → settled/completed, or failed/reversed where the domain defines them. Never invent a friendlier synonym for a state with legal/ledger meaning.
- **Intermediate states are first-class:** a pending transaction shows its state, timestamp, and what happens next — not a spinner divorced from meaning. Read-model lag ("submitted ≠ yet visible") is named in copy when the product can't guarantee immediate reflection.
- **Never show settled before the authoritative state says so.** Optimistic UI (showing the expected result before confirmation) is a product decision recorded in the extraction sheet — reversible places only, never for balances a user may spend against.
- **Reversals are their own visible state**, linked to the original transaction, not a silent deletion or a duplicate "incoming" payment. History is append-only in presentation: entries move forward through states, they don't vanish.
- Each state pairs colour with icon + text label; pending is never communicated by colour alone.
