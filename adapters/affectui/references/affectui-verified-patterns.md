# affectUI-Verified Patterns (source-read, classic style)

These patterns were extracted by reading actual affectUI registry/MCP source. They illustrate the method; always re-verify against current source for a new component — never treat this file as a substitute for reading the component.

## Button (classic) — full exemplar

Source: `https://www.affectui.com/r/button.json` → `registry/button/button.tsx` (single file, styles injected via a hoisted `<style>` tag).

**Public API:** `variant` (`primary|secondary|ghost|destructive`, default `primary`), `size` (`sm|md|lg` = 32/40/48px high, default `md`), `loading` (bool), `icon`, `iconRight`, native button props (`disabled`, `type` default `"button"`, `onClick`…).

**Source-verified behaviours to replicate:**
- Unknown `variant`/`size` values fall back to defaults (`VARIANTS.includes(...)` guards in source) — replicate with `switch` defaults in Nordcraft; never render an unknown enum unstyled.
- `loading`: swaps left icon for an inline SVG spinner, shimmers a copy of the label, sets `aria-busy` + `aria-disabled`, **keeps focus** (does not use native `disabled`), and swallows clicks in the handler. Label shimmer is a `::after` with `content: attr(data-text)` + gradient `background-clip: text` sweeping at `calc(var(--ui-btn-load) * 1.6)` (load var = 650ms); label dims via `color-mix(currentColor 55%, transparent)`.
- Press: `:active` → `transform: scale(0.97)` (not while disabled/loading). Transitions: colors/border/opacity 160ms ease; transform 160ms with `--ui-btn-ease: cubic-bezier(0.22, 1, 0.36, 1)`.
- Morph: JS measures rendered width (`getBoundingClientRect`) and animates width with WAAPI (480ms, `cubic-bezier(0.25, 1, 0.5, 1)`); changed label/icon parts remount by key and blur/translate in (label 480ms, icon 520ms keyframe entrances). Nothing animates on first render. → Nordcraft: approximate with CSS transitions/animations records; true width-morph needs a Custom action/`addListener` (Spark package has resize-observer helpers) — document the approximation.
- Icon-only (no label): button becomes square (`width: var(--h)`, padding 0), centered icon. Icon slots are `aria-hidden`; icon-only buttons need `aria-label`. Broken icon images are hidden (`visibility: hidden` on error) instead of showing a broken glyph — replicate if using `<img>` icons.
- Label truncation: ellipsis with the full text exposed as `title` on hover when actually truncated (JS scrollWidth check) — approximate or drop with a documented deviation.
- Variants in source CSS: primary = dark two-stop gradient (padding-box) + lighter edge gradient (border-box) + 1px ring shadow; secondary = surface fill + border line + subtle shadow; ghost = muted text, gray fill on hover; destructive = danger-tint fill + danger label, hover deepens via `color-mix`. Disabled: whole-button `opacity: 0.4` in classic source.
- Sizes are pure CSS-variable overrides: sm `--h:32px --px:12px --gap:6px --fs:13px --icon:16px`, radius −2px; lg `--h:48px --px:20px --gap:10px --fs:15px --icon:20px`, radius +2px; base radius = `var(--aui-radius, 12px)`.
- Dark mode: ancestor `.dark`/`[data-theme="dark"]` redefines the internal `--ui-btn-*` variables (primary inverts to light gradient/dark text). In Nordcraft, express as Light/Dark **values** on the `--aui-*` tokens — do not recreate ancestor-selector theming.

**Token layering (general affectUI pattern):** global `--aui-*` theme tokens (with fallbacks in source, e.g. `--aui-ink`, `--aui-surface`, `--aui-border`, `--aui-danger`, `--aui-focus`, `--aui-radius`, `--aui-font`) → per-component internal `--ui-<component>-*` variables → `data-*` state selectors. In Nordcraft: `--aui-*` become theme css-variables; internal vars become `customProperties`/variant-scoped styles on the component root.

## Motion system (from Button + catalog-wide CSS)

- affectUI ships **no animation library**: motion is CSS transitions/keyframes, occasionally WAAPI (`el.animate`) for measured effects like width morphs.
- Every component ships a `prefers-reduced-motion` branch (animations off, transitions ~1ms). Preserve it as a Nordcraft `mediaQuery: {"prefers-reduced-motion": "reduce"}` variant.
- Verified Button numbers: 160ms color/transform transitions; 480ms width morph (`cubic-bezier(0.25,1,0.5,1)`); 480/520ms label/icon entrances; 900ms linear spinner; 1040ms shimmer sweep (650ms × 1.6).
- Durations and easings are separate variables in source; keep them separate in Nordcraft tokens. A CSS cubic-bezier is an approximation of any spring feel — name it as such.

## Catalog patterns (from docs index — verify per component in source)

- **Classic + clean duality:** most items exist as `<slug>` (classic) and `<slug>-clean`. This skill uses **classic only**. `get_component` notes when a clean style exists — ignore it.
- **Text-field look reuse:** Select and Date Picker are documented as “in the Text Field's look” — confirm the shared class/token recipe in source before building them as separate visuals.
- **Dialog family:** Dialog = modal on dimmed backdrop, content scrolls under fixed header/footer, focus kept inside, sheet form on phones, AlertDialog variant with red confirm. Map sheet-on-phones via breakpoint/mediaQuery variants over the same Spark dialog/bottom-sheet anatomy decision recorded in the extraction sheet.
- **Agent-product surfaces** (Approval Card, Tool Call Card, Chat Composer, Agent Task Card, Thinking State, Message Actions, context-window and trace visualizations): mostly Class C/D ports — cards/rows/timelines built from repeat lists + variables + workflows over streaming/WS APIs (`client.onMessage`). Extract their static anatomy from source; live/streaming behaviour needs explicit workflow/API design, not paste transliteration.
- **App shells** (flat/floating/inset/island): layout compositions of sidebar + work area; port as Nordcraft page/component structure with tokens, not as Spark primitives.

## Contrast lessons (general, verified in practice)

- Never reuse a text token as a control border or track without measuring that pair: text-on-surface, border-on-page, and thumb-on-track are three different contrast pairs (floors: 4.5:1 text, 3:1 large text & non-text boundaries).
- Fill tokens and text tokens are different roles: a danger lightness that works as text on a tinted surface may fail as a fill behind white text (and vice versa). Define paired tokens (`--aui-danger` fill + `--aui-danger-foreground`, `--aui-danger-text` for text-on-tint) and record deliberate deviations from source values with measured ratios.
- Check hover/checked/disabled states, not just resting state — hover fills routinely fail pairs that pass at rest.
