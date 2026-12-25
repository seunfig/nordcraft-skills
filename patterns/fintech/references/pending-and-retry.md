# Pending, timeout & retry

- **Pending is a state with a next step:** show what is pending, since when, and what the user can do (wait, check status, leave and return). Auto-refresh behaviour, if any, is stated — silent indefinite spinners are a defect.
- **Timeout ≠ failure.** A request that times out has an *unknown* outcome: copy must say so and offer a status check, never assert failure (which invites a double payment) or success.
- **Retry only where the contract says retry is safe** (idempotent reads, attempt-keyed writes). The UI offers "Check status" before "Try again" for money movement unless the API guarantees idempotency — and that guarantee is recorded in the extraction sheet.
- **Partial failure:** if one leg succeeded and another failed (multi-step flows), say exactly which part is done; never present all-or-nothing copy for a partial outcome.
- Lists including pending entries show the pending state inline (not just on a detail screen) so balances/history don't appear to contradict themselves.
