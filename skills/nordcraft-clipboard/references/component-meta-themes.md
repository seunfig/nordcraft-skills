> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

## Component meta

Components/pages may carry `meta` (`ComponentMeta`): `description` (string — useful for AI agents), `tags` (string[]), `testScenarios` (record of `{isDefault?, attributes?, variables?, apis?, path?, query?, contexts?}`), and `canvas` (`{style?, customProperties?}` — editor canvas defaults). Set `description`/`tags` on shared components so future agents (and humans) can discover them correctly.

---

## Theme System
 
### Option A: Nordcraft native themes (recommended for new projects)
Use the theme editor to define CSS variables project-wide. Switch themes with `@toddle/setTheme` action. ⚠ `font-family` tokens only render if the font is actually loaded/delivered in the project (e.g. a loaded webfont/Fontsource/Google Fonts face) — declaring e.g. `--font-display: Geist, sans-serif` without loading Geist silently falls back to the next family in the stack. Verify the font resolves in the editor before relying on it.
 
### Option B: CSS vars via className variants (for design system tokens)
> Example pattern from a specific project ("Lobby" design system) — the *mechanism* (CSS variables defined in variant styles, consumed with fallbacks) is general Nordcraft; the `--lobby--*` token names below are **that project's**, not engine defaults. Substitute your own project's token names.
Inject prefixed tokens via className variants on root node:
 
```json
"variants": [
  {
    "className": "theme-light",
    "style": {
      "--lobby--foregrounds-fg-base": "#18181B",
      "--lobby--backgrounds-bg-base": "#FFFFFF",
      "--lobby--borders-border-base": "#E4E4E7"
    }
  },
  {
    "className": "theme-dark",
    "style": {
      "--lobby--foregrounds-fg-base": "#F4F4F5",
      "--lobby--backgrounds-bg-base": "#212124",
      "--lobby--borders-border-base": "rgba(255,255,255,0.1)"
    }
  }
]
```
 
Then use tokens everywhere with fallbacks: `"color":"var(--lobby--foregrounds-fg-base, #18181B)"`.
 
### `data-nc-theme` attribute — override theme on specific elements
```json
"attrs": {
  "data-nc-theme": {"type":"value","value":"dark"}
}
```
This element and all its children will use the specified theme.
 
---
 
## Design System Token Pattern (example project: --lobby--)

> Project-specific example (the "Lobby" token set), **not** a Nordcraft engine default. In any project: use that project's own tokens instead of hardcoded hex, and always include a fallback value. If the current project has no `--lobby--*` tokens, ignore the names below and apply the pattern with the project's real tokens:
```
"color": "var(--lobby--foregrounds-fg-base, #18181B)"
```
 
**Token categories:**
- `--lobby--foregrounds-fg-base/subtle/muted/disabled/on-color/on-inverted/interactive/error`
- `--lobby--backgrounds-bg-base/component/subtle/disabled/field/overlay/highlight/base-hover/component-hover/base-pressed/component-pressed`
- `--lobby--borders-border-base/strong/interactive/error/danger/transparent`
- `--lobby--buttons-button-neutral/inverted/danger/transparent` + hover/pressed variants
- `--lobby--contrast-contrast-bg-base/subtle/fg-primary/fg-secondary/border-base/border-top/border-bot`
- `--lobby--tag-neutral-tag-neutral-bg/text/border/icon/bg-hover`
- `--lobby--tag-blue/red/purple/green/orange-*`
- `--lobby--alphas-alpha-2/4/6/8/10/12/16/24/40/56/64/72/80/88`
---
 
## Component Design Principles
 
### Atoms — attributes only, no variables
Pure display. CSS hover via `"hover":true` variant — no `isHovered` variable needed.
Examples: `tag-pill`, `empty-state`, `breadcrumb-item`
 
### Molecules — attributes + variables for internal state
Add `isHovered` variable only when hover drives child visibility (not just CSS).
Use `mouseenter`/`mouseleave` events + `SetVariable`.
Examples: `category-tab` (CSS-only hover), `folder-item`, `media-item` (variable hover)
 
### Views / Containers — full state, formulas, workflows, context
Navigation state, data fetching, derived values, context providing.
 
---
 
