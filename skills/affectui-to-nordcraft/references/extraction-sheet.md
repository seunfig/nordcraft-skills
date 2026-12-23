# Component Extraction and Decision Sheet Template (affectUI)

Copy these fields into your notes/response for every component. Mark unavailable evidence as `not available` — never fill with guesses.

## Identity and evidence

- affectUI name / slug (classic only — must not end in `-clean`):
- Free tier verified: yes/no; evidence (MCP `free_only` search / tier in `list_components`) and date:
- Docs page: `https://www.affectui.com/components/<slug>`
- Registry URL: `https://www.affectui.com/r/<slug>.json`
- Source files read (usually one `.tsx` with injected CSS; note shared imports):
- Version evidence (docs-vs-source discrepancies):
- Evidence gaps (`not available`, never guess):

## Public API target

| affectUI prop | Nordcraft attribute | Type / default | Required? | Controlled or uncontrolled | Mapping/deviation |
|---|---|---|---|---|---|
| ... | ... | ... | ... | ... | ... |

- Events and exact consumer payload:
- affectUI callback → primitive/DOM event → formula data path:
- Variants/sizes/states (include source fallback behaviour for unknown enum values):
- Composition (single component, slots, options array, or documented family):
- Keyboard interactions and ARIA:

## Behaviour mapping

- Tier: A / B / C / D, with reason.
- Native or Spark, and why:
- Spark parts and `package:"sparkcore"`:
- Required intermediate wrappers/slots/context providers:
- Controlled pair and default props:
- Portal position, open/close events, transition classes:
- Dropped behaviours and reason (only with source inspection):

## DOM and styling map

For each visible layer: node key, tag/component, parent, slot, relevant props, styles, state classes, and which affectUI CSS selector / `data-*` attribute it corresponds to. Specifically record where `checked`, `disabled`, `loading`, `indeterminate`, and `focus-visible` land. Record internal component variables (`--ui-*`) vs global `--aui-*` tokens separately.

## Tokens and contrast

- Token delta (additive, one batch css-variables paste):
- Existing `--aui-*` tokens reused:
- Fill/foreground pairs:
- Text/tint or text/page pairs:
- Control-border/page pairs and internal track/thumb pairs:
- Light/dark values and measured or estimated ratios; distinguish estimates from measurements:
- Deliberate deviations from affectUI source values and why:

## Motion and states

| State/trigger | CSS/DOM change | Duration/easing | Reduced-motion replacement | Approximation/deviation |
|---|---|---|---|---|
| ... | ... | ... | animation none / transition 1ms as appropriate | ... |

Include exact durations/easings/keyframes only if actually read from source. Note WAAPI/JS-measured effects (width morphs) and their Nordcraft approximation plan. Duration and easing are different concepts — record separately.

## Deviations and verification

- Documented API deviations (prop renames, split vs self-contained components, classic-only choices):
- Accessibility trade-offs (e.g. description visible but not programmatically linked):
- Test scenarios (editor `testValue`s and page-level composition):
- Static gate results:
- Live checks required: typing, callback payload, focus, DOM ids, slots, portal, Issues panel:
- Golden-example files to copy back after clean audit:

## Batch context for audit

- Components changed and obsolete/superseded drafts that must NOT be pasted.
- Tokens added and confirmation state (pending/applied, verified how).
- Seed tokens to keep and documented project keeps.
- Expected verdict and explicit non-blocking Low/Info items.
