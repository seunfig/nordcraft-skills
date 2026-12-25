# Audit record — SHIFT DESIGN SYSTEM (Nordcraft Agent live audit)

- Date: 2026-12-25
- Skills revision pinned: `5e18e213d4e5e30181c60dbbc635a9a6a97e6393` (main)
- Project branch: `start` · Mode: read-only audit, no files modified
- Sources: (1) Nordcraft Agent live inspection (editor state + native validation),
  (2) static verification of `nordcraft-export-heroui-start.json` (branch export,
  2.0 MB, 260 components) performed outside the editor.

## Findings (Agent-reported, P1 unless noted)

| Finding | Evidence class |
|---|---|
| Field input ID resolves to null | Verified (live component state) |
| Label→input association invalid context references | Verified (native validation) |
| Required-state binding invalid context reference | Verified (native validation) |
| Field helper-text ID uses unresolved formula | Verified (native validation) |
| Dialog title/description IDs use unresolved formula (P1) | Verified (native validation) |
| Duplicate field formulas and workflows (P2) | Verified (component inspection) |
| Orphaned label/helper-text elements (P3) | Verified (native validation) |

Screen-reader/label-activation consequences: **not yet runtime-verified** (capability gap).

## Static verification from branch export (independent)

- Project-level formulas: only `hasValue`, `getOffsetTop`, `generateFieldStyles` — **no project `uuid`**.
- `sparkcore` package (manifest: no version, commit `0c34e12f8222ae18a3993952064d6cfe8d7315de`)
  contains an exported formula named `uuid` wrapping built-in `@toddle/Id`.
- `so-field` variable `inputId` and `so-dialog-content` variables
  `titleId`/`descriptionId` initialise via bare function call
  `{"name": "uuid", "type": "function", "arguments": []}` — consistent with the
  Agent's "exists in package, not project-level" diagnosis and the observed null.
- `so-field` duplication confirmed literally: random-ID exposed formulas duplicate
  the named ones (`1c9kdN` vs `inputId` → `Variables.inputId`; `EzaXLA` vs
  `fieldValue`; `WQB5-8` vs `isRequired`; `Bj5uWr` vs `describedBy`;
  `qUm4DY` vs `isControlled`), and 12 workflows include random-ID + named pairs.
- Themes: single `Default` theme container (internal light/dark variants) — profile
  must record exact names as observed, not assumed `Light`/`Dark`.
- Export file sections: components/actions/formulas/config/packages/themes
  (no pages section in this export).

## Pilot candidates baseline (Agent validation counts)

so-badge 0/0/0 · example-badge 0/0/0 · so-popover 0/0/1 info ·
so-popover-content 0/0/2 info · so-popover-close 0/0/0 · example-popover 0/0/0
(errors/warnings/info).

## Capability preflight (Agent, this session)

Verified: pinned GitHub read, native inspection, package inspection, structural
validation, live state. Available: native editing, screenshots.
Not available: automated keyboard/pointer testing, screen-reader testing,
clipboard operation. Unknown: package upgrade capability.

## Status

Pilot choice presented (A original / B expanded / C repair-first / D audit-only);
awaiting user approval. No implementation started. Recommended sequencing and
uuid-fix spike constraint recorded in the accompanying discussion (Badge →
Field spike → Field repair → Popover), each sub-batch separately gated.
