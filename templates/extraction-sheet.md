# Extraction Sheet — <component> (<source>)

Copy per component. Mark unavailable evidence `not available` — never guess.

## Identity, version, licence
- Source library / slug / edition-variant (adapter-specific restrictions from the selected adapter only):
- Tier verified: free/open-source (evidence + date):
- Licence at pinned revision: <verified licence + evidence location>:
- Version pin: package version · commit SHA/tag · docs version:
- Source files read (component + CSS/theme/utils):

## Public API target
| Source prop | Nordcraft attribute | Type / default | Required? | Controlled? | Deviation |
|---|---|---|---|---|---|
| … | … (preserve source names exactly) | … | … | … | … |

- Events + exact consumer payload · Variants/sizes/states + unknown-value fallback · Composition/slots · Keyboard + ARIA:

## Behaviour mapping
- Class A/B/C/D + reason · Native or Spark + why · Spark parts + `package:"sparkcore"` · Controlled pair · Portal position/classes · Dropped behaviours + reason:

## Styling / utility resolution
- Node-by-node DOM map (node → source selector/`data-*` → Nordcraft style/class):
- Utility resolution table (Tailwind/utility → resolved CSS value + evidence):
- Shared utilities resolved (`status-*` etc.):

## Tokens and contrast
- Token delta (one batch paste): · Reused: · Fill/foreground pairs: · Border/page + thumb/track pairs:
- Contrast ratios per profile theme (measured vs estimated labelled): · Deliberate deviations + why:

## Motion and states
| State/trigger | Change | Duration/easing | Reduced-motion | Approximation |
|---|---|---|---|---|
| … | … | … (only as read from source) | … | … |

## Deviations and verification
- API deviations: · Accessibility trade-offs: · Test scenarios (`testValue`s):
- Static gates: · Live checks required: · Golden files to copy back:

## Batch context for audit
- Changed components + superseded drafts that must NOT be pasted:
- Tokens added + confirmation state: · Documented keeps: · Expected verdict:
