# Benchmark checkpoint 01C-SPIKE — so-field ID generation (SHIFT DESIGN SYSTEM)

- Date: 2026-12-25 · Agent: Nordcraft in-editor AI · Skills SHA pinned:
  `5e18e213d4e5e30181c60dbbc635a9a6a97e6393` · Workflow B · Branch `start`
  · Modified: `so-field` variable `inputId` initializer only (1 line)
  · Rollbacks: 0 · Consumers/APIs/tokens/packages: untouched

## Verdict: PARTIAL — reference form proven, integration unverified

Candidate 1 (no fallback needed): variable initial value set directly to the
built-in standard-library formula **`Id`** (zero arguments, no wrapper, no
package qualification), after consulting built-in component + stdlib-formulas
skills. Editor persisted the form on reread.

| Criterion | Result | Evidence |
|---|---|---|
| Edited reference validates, no new errors | **PASS** | "Unknown global UUID formula" warning removed; errors 0→0 |
| Live input ID non-null | **PASS** | Variable + both exposed ID formulas resolved to same generated string (`_id_<digits>_`) |
| Stable across re-renders | **UNVERIFIED** | No controlled same-instance re-render observed; documented intent only |
| Label click focuses input | **BLOCKED FOR VERIFICATION** | Pre-existing consumer context errors persist; automated click testing unavailable |

Validation delta: warnings 8→7 (resolved: unknown UUID formula), info 26→26
(2 attributes never supplied, 12 formula + 12 workflow legacy-name notices).
Remaining 7 warnings are pre-existing unused exposed formulas/workflows
(legacy input-ID subscribed by 5 consumers, legacy required-state by 3,
`isFocused`, `blurField`, `focusField`, `syncControlled`,
`registerDescription`) — deferred to 01C-FULL dedupe.

## Finding 01C-SPIKE-01 (P1) — consumer context integrity

Post-spike validation: `so-field-label` 1 error/2 warnings;
`so-field-text` 2 errors/2 warnings — unknown-context-formula bindings for
label→input association, input identifier, required state. Provider now
generates correctly; consumers still don't resolve it. Minimum fix (01C-FULL):
rewire consumer subscriptions to the canonical exposed `inputId` formula;
regression: rendered label/input share the identifier + label click focuses
input. Whether activation actually fails in-browser remains **Unknown**
(static evidence only).

## Library consequence

Proven form committed to `skills/spark-core-nordcraft/references/utilities.md`
("Verified pattern — generating an ID in a variable initializer"), including
the caution that the Workflow A (clipboard) serialization is unverified until
a golden export diff proves it. The invalid bare-`uuid` pattern is now a
documented anti-pattern with live evidence.

## Manual evidence requested from user (closes spike leftovers)

On existing `example-field`, without refresh/remount: record input identifier
if present → type → blur → refocus → compare (stability); click label (not
input) → confirm caret in input; if either fails, DevTools attributes for
label + input. Short recording sufficient.
