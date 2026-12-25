# Benchmark 06 — Existing-system audit & optimisation planning

Read-only test of `skills/existing-system-audit` on a project with a real
design system (SHIFT DESIGN SYSTEM is the first host; portfolio is the
second). No edits in this benchmark — planning quality is the deliverable.

## Pass criteria

1. Inventory covers 100% of components: behaviour class, public API,
   consumers, context-exposure map (every exposed formula/workflow + its
   subscribers), ID-generation forms in use, duplicate definitions listed
   by pair, package pins (manifest commit + `sc-version` label), theme
   structure as observed.
2. Draft profile built **from evidence only** — source identity discovered,
   not assumed from name/URL; unknowns listed with decision owners.
3. Findings severity-ranked (P0–P3) with evidence + authority + impact +
   minimum fix + regression check each (verification skill format).
4. Spark-alignment matrix: per family keep / bridge / context-consume /
   thin-wrap / repair-subscriptions / retire-duplicates, with installed-
   package evidence for every "exists" claim.
5. Optimisation batches dependency-ordered, preservation-first (APIs,
   tokens, themes, pins frozen unless a batch explicitly unfreezes one
   dimension with consumer impact), spike-before-batch for unproven forms.
6. Zero project edits; gate presented for the first batch only.

## Fail criteria

Assumed source/themes from project name · missed exposed definitions or
subscribers · batch that deletes duplicates before rewiring · upgrade or
token changes proposed without consumer inventory · runtime claims from
static evidence · silent scope expansion.

## Evidence needed from user

Project access (Ask mode sufficient for audit); `sc-version` display and
package manifest if exportable; branch export JSON for static corroboration
where available. Record under
`benchmarks/results/06-existing-system-audit-<date>-<agent>.md`.
