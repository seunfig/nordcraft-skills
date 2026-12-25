---
name: spark-core-nordcraft
version: 1.0.0
kind: behaviour
status: candidate
authority: interactive-behaviour
workflows: [A, B]
use_when:
  - A component needs Spark primitives (overlays, menus, selection, disclosure)
  - An existing Spark integration is being audited
do_not_use_when:
  - The component is approved native-only and purely presentational
  - The task is clipboard serialization alone (use nordcraft-clipboard)
requires:
  - skills/nordcraft-governance/SKILL.md
conditional_references:
  provider:
    - references/provider.md
  button-bridge:
    - references/button-bridge.md
  controlled-state:
    - references/controlled-state.md
  portals:
    - references/portals.md
  transitions:
    - references/transitions.md
  scroll:
    - references/scroll-areas.md
  accessibility-ids:
    - references/accessibility-ids.md
  utilities:
    - references/utilities.md
  keyboard:
    - references/keyboard.md
  version-traps:
    - references/version-traps.md
  primitives:
    - references/primitives/<primitive>.md
requires_evidence:
  - Installed package compatibility (parts actually present)
  - Observed event payloads (never guessed)
compatibility:
  spark_core: "1.5.0"
last_verified: null
conflicts_with: []
---

# Spark Core v1.5.0 — Behaviour Reference

## Source and trust rule

Single source of truth for contracts: the official Spark Core docs (v1.5.0, 02.08.2025), summarised in `references/`. If a detail is not here, fetch the component's doc page before inventing it — especially event payload shapes, which the docs describe by name only. **Never attribute project conventions to Spark Core:** anything named `so-*`, `app-provider`, or a hard-coded short ID is a project artefact (worked examples: `examples/rubies/spark-wrapper-conventions.md`), not a Spark API. Short IDs are per-file; never copy them between files. The installed package defines what parts actually exist; where installed ≠ reference, investigate or decide explicitly — never invent.

## First principles

- **Minimal-to-zero styling:** Spark ships behaviour, ARIA, focus, and keyboard handling; you own all visual styling on the exposed parts.
- **Compound parts, slotted composition:** assemble only the parts needed (`Root`, `Trigger`, `Portal`, `Backdrop`, `Content`, `Close`, `ScrollArea`, `Item`, …). Not every component follows the overlay shape.
- **Uncontrolled by default, controllable when needed** — with the *documented per-component pair* (`open`/`default-open`, `value`/`default-value`, `checked`/`default-checked`, …; they differ, and some are undocumented — see `references/controlled-state.md`).
- **The `sc-button` bridge:** most triggers/closes must contain an `sc-button` or they will not be wired. Exceptions: Tooltip (any element), Context Menu trigger (area), sub-triggers (must contain a menu *item*). See `references/button-bridge.md`.
- **`sc-provider` wraps the app:** modal registration, scroll prevention, device formulas. See `references/provider.md`.
- **Portals differ by family:** Dialog-family renders to the top layer; Popover/Select/Tooltip default `absolute` (only `fixed` escapes clipping). Choose deliberately — `references/portals.md`.
- **Transitions hook documented classes** on Content (`.open`, `.open-transition`, `.closing`, `.close-transition`); Backdrop has no `.closing`. `references/transitions.md`.
- **Scroll in the scroll-area part**, never the Content root. **`aria-labelled-by`/`-described-by`** wired via `uuid()`-generated ids on your own title/description elements. `references/scroll-areas.md`, `references/accessibility-ids.md`.
- **Utilities:** Roving Focus, Swipe Handler, Visually Hidden, `addListener`, `uuid` — `references/utilities.md` plus per-page official references in `references/utilities/` (provider, roving-focus, swipe-handler, version, visually-hidden, add-listener, uuid). Install/guides overview: `references/guides.md`. Keyboard behaviour is per-component; never re-implement it — `references/keyboard.md`.

## Primitives (one reference each)

Each primitive file carries the baseline summary plus the **official v1.5.0 reference** fetched from sparkcoredocs.nordcraft.site (architecture tree, per-part attributes/events/classes, keyboard table). Oversized pages split into `<slug>-reference*.md` companions in the same folder — load tables only when wiring that part. Official docs remain the authority where this summary and the page disagree on detail; the installed package remains the authority on availability.

Overlays: [dialog](references/primitives/dialog.md) · [alert-dialog](references/primitives/alert-dialog.md) · [bottom-sheet](references/primitives/bottom-sheet.md) · [popover](references/primitives/popover.md) · [tooltip](references/primitives/tooltip.md) · [toast](references/primitives/toast.md)
Menus: [dropdown](references/primitives/dropdown.md) · [context-menu](references/primitives/context-menu.md) · [menubar](references/primitives/menubar.md)
Selection: [select](references/primitives/select.md) · [checkbox](references/primitives/checkbox.md) · [radio-group](references/primitives/radio-group.md) · [switch](references/primitives/switch.md) · [slider](references/primitives/slider.md) · [toggle](references/primitives/toggle.md) · [toggle-group](references/primitives/toggle-group.md)
Disclosure/nav: [accordion](references/primitives/accordion.md) · [collapsible](references/primitives/collapsible.md) · [tabs](references/primitives/tabs.md) · [toolbar](references/primitives/toolbar.md)
Display: [avatar](references/primitives/avatar.md) · [progress-bar](references/primitives/progress-bar.md) · [separator](references/primitives/separator.md) · [button](references/primitives/button.md)

## Build checklist (per instance)

Provider present · correct parts in documented nesting · `sc-button` where required · one state owner (controlled *or* uncontrolled, documented pair) · portal `position` chosen intentionally · styles on documented classes · aria ids wired · keyboard spot-checked · nothing relies on undocumented parts/payloads. Full traps: `references/common-mistakes.md`, `references/version-traps.md`. Doc map: `references/doc-map.md`.
