> Project-specific wrapper conventions (Appendix A of the baseline Spark skill). Example only — never a Spark Core requirement, and short IDs are per-file.

## Appendix A — Rubies wrapper conventions (PROJECT-SPECIFIC, not Spark Core)

> Everything in this appendix comes from the Rubies projects (`rubiessparkonesample`,
> `rubiesv3coreradixengine`), **not** from Spark Core docs. It is a legitimate wrapper
> architecture — the official Guides do recommend wrapping primitives — but do not present
> it as Spark Core behaviour, and do not copy its per-file short IDs into other projects.

- **3-tier hierarchy:** Tier 1 `sc-*` primitives → Tier 2 button bridge → Tier 3 `so-*` compounds
  (`so-dialog`, `so-bottom-sheet`, `so-tabs`, `so-dropdown`, …) that own trigger slots, portals,
  backdrops and content slots so feature pages never touch raw primitives.
- **Rubies buttons** root on `sc-button` so they work inside any Spark Core trigger/close slot;
  standalone Rubies buttons may still need it inside trigger slots (§2 exceptions still apply).
- **UUID accessibility context:** `so-dialog-content` / `so-bottom-sheet-content` generate
  `titleId`/`descriptionId` with the `uuid` formula, expose them to descendant title/description
  wrappers, and bind them to `aria-labelled-by`/`aria-described-by` on the primitive (§8 mechanism).
  Use *your file's own* exposed formula names — never transplant IDs like `ZA3oS6`/`yQS7q6`.
- **Wrapper state sync:** wrappers that own internal open/value state sync from attributes in
  `@lifecycle onLoad` / `onAttributeChange` (guard omitted attributes — in Nordcraft an omitted
  attribute arrives as `null`). See §4 wrapper warning on double-control.
- **Naming:** Rubies wraps `sc-provider` in its own `components/app-provider`. The requirement is
  only that `sc-provider` wraps the app (§3).
- **Do not resurrect:** mechanisms with no doc or editor evidence (e.g. calling `fhkO9x(id)` from a
  button's `onLoad` to register with `sc-trigger-button-context`) — if a Rubies-internal package
  build genuinely requires such a handshake, document it from that package's source, in this
  appendix, with the file/class it was verified in. Until then, the documented contract is §2.

