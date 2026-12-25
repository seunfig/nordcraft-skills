# Receipts & transaction detail

- A receipt states: parties (masked per policy), amount + currency, fees if any, domain state *at issuance*, timestamps, and a stable reference/id the user can quote to support.
- **Issued-state vs current-state:** if the transaction later settles/reverses, the receipt view shows current state distinctly from the state when issued — never silently rewrite history.
- Share/copy actions copy the same values shown on screen (no divergent payload).
- Amounts/dates on receipts follow `amount-formatting.md`; never truncate identifiers the user may need (middle-truncate only with full value accessible).
- Download/print rendering, where offered, contains identical figures — verify, don't assume a separate template stays in sync.
