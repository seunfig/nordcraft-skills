# HeroUI Extraction and Decision Sheet

Copy these fields per component. Mark unavailable evidence `not available` — never guess. **No pin, no generation.**

## Identity, version, licence

- HeroUI component / slug:
- Platform: web (v3 only — never NextUI/v2/Native/Pro):
- Package version: · Commit SHA / release tag: · Docs version:
- Styling package version (matched): · Behaviour dependency (React Aria version):
- Licence verified at pinned revision: Apache-2.0 (quote evidence) · Tier: free OSS (verify — Pro excluded):
- Source files read: React implementation path · Component CSS path · Theme files · Shared utilities · Docs/MDX URL:

## Public API target

| HeroUI prop | Nordcraft attribute | Type / default | Required? | Controlled or uncontrolled | Mapping/deviation |
|---|---|---|---|---|---|
| ... | ... (preserve HeroUI names: `isDisabled`, `isPending`, `isIconOnly`, `fullWidth`, `onPress`…) | ... | ... | ... | ... |

- Events and exact consumer payload (HeroUI callback → Spark/DOM event → Nordcraft payload):
- Variants/sizes/states + source fallback for unknown enum values:
- Composition (compound parts, slots, render props → Nordcraft slots):
- Keyboard interactions and ARIA (React Aria contract):

## Behaviour mapping

- Tier: A / B / C / D, with reason.
- Native or Spark, and why:
- Spark parts + `package:"sparkcore"` · Controlled pair · Portal position · Transition classes:
- React Aria differences investigated (press/pending/focus-visible/collection/form/RTL) + gaps:
- Dropped behaviours and reason:

## DOM, styling and utility resolution

For each visible layer: node key, tag/component, parent, slot, props, resolved styles, state classes (`data-*` in source → Nordcraft classes/variants), upstream selector it came from.

Utility-resolution table (one row per Tailwind utility/utility-class used):

| Source utility | Resolved value | Evidence (config/theme file) |
|---|---|---|
| `h-10 md:h-9` | 40px → 36px at md (provisional until spacing config verified) | button.css + tailwind config |

Shared utilities resolved (`status-focused`, `status-disabled`, `status-pending`, …): definitions + Nordcraft equivalents:

## Tokens and contrast

- Upstream → Nordcraft token map (`--accent` → `--hui-accent`, …) complete for this component:
- Token delta (one batch css-variables paste): · Existing tokens reused:
- Fill/foreground, text/tint, border/page, thumb/track pairs + Light/Dark ratios (measured vs estimated labelled):
- Deliberate deviations from upstream values and why:

## Motion and states

| State/trigger | CSS/DOM change | Duration/easing | Reduced-motion replacement | Approximation/deviation |
|---|---|---|---|---|
| pressed (not expanded) | scale .97 (size-dependent .98/.96) | 250ms --ease-smooth | transitions disabled | expanded-trigger suppression via aria-expanded |

Record numeric durations/easings/keyframes only as read from CSS/theme sources. Note expanded-trigger and hover-capability rules.

## Deviations and verification

- Documented API deviations (prop renames are deviations — HeroUI names preserved by default):
- Accessibility trade-offs:
- Test scenarios (editor `testValue`s, page compositions):
- Static gate results:
- Live checks required: payloads, focus, controlled loops, portals, Issues panel:
- Golden-example files to copy back after clean audit:

## Batch context for audit

- Components changed and obsolete/superseded drafts that must NOT be pasted.
- Tokens added and confirmation state.
- Seed tokens / documented keeps.
- Expected verdict and acceptable Low/Info items.
