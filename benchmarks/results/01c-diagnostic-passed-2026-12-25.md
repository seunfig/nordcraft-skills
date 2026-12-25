# Benchmark checkpoint 01C-DIAGNOSTIC — PASSED (mounted-open manual evidence)

- Date: 2026-12-25 · Evidence: user manual capture from Firefox DevTools
  Inspector on the live `example-dialog` (dialog open, single session),
  ShiftUI preview (`start-heroui.nordcraft.site/design-guide`).
- Supersedes the BLOCKED diagnostic checkpoint
  (`01c-diagnostic-blocked-2026-12-25.md`) — blocked only on agent tooling
  limits (no pointer/keyboard, no portal-child state exposure).

## Observed mounted DOM values

| Element | Attribute | Observed |
|---|---|---|
| Dialog panel (`sc-dialog-content:root`, `role="dialog"`, `open`) | `id` | `_id_233_` |
| Dialog panel | `aria-labelledby` | `_id_231_` |
| Dialog panel | `aria-describedby` | `_id_232_` |
| Title `<h1>` ("Edit Profile", `so-dialog-title:root`) | `id` | `_id_231_` ✅ match |
| Description `<p>` ("Make changes…", `so-dialog-description:root`) | `id` | `_id_232_` ✅ match |

## Verdict

**Mounting hypothesis CONFIRMED.** The identical built-in `Id` initializer
produces distinct generated IDs in the mounted dialog and the panel's ARIA
references resolve to the exact title/description elements. The earlier
editor-snapshot `null` values were an unmounted/closed-portal observation
artifact — **not** initializer failure. 01C-FULL-01 is closed as
not-a-defect; the built-in `Id` form is now proven in both always-mounted
(field) and portal-mounted (dialog) contexts.

## Consequences for 01C-FULL (resumed gate)

- Dialog variables keep the built-in `Id` form unchanged; no Step-3
  package-qualified trial needed. Re-verify mounted values only if dialog
  files are touched again.
- FULL resumes: field consumer rewiring to canonical named formulas,
  duplicate retirement after rewiring, **including** the two
  password-provider bindings in `so-field-password-toggle`
  (finding 01C-FULL-02, agent-recommended inclusion accepted).
- Remaining runtime evidence: field label-click activation + ID stability
  across type/blur/refocus (user manual capture after repair).
