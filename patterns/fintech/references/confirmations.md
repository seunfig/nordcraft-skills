# Confirmations & review steps

- **Review before commit:** amount, sender, recipient, fees, and total are summarised in plain language on one confirmation surface; the user confirms the *actual* values that will be charged/sent, not a vague "Continue".
- Confirmation dialogs are for genuinely destructive/irreversible actions sparingly — overuse trains click-through. Reversible actions prefer undo.
- The confirm action's label states the consequence ("Send ₦5,000"), not "OK"/"Yes".
- Double-submit prevention: once committed, the confirm control disables (with pending state) until the outcome is known; retries reuse the same client attempt identity so the UI never implies a second charge is safe/unsafe — that truth comes from the API contract.
- Backing out of review preserves entered data; re-entering review shows current values, not stale ones.
