---
name: affectui
description: >-
  Port FREE, CLASSIC-style affectUI (affectui.com) components into Nordcraft using Arc-style
  source extraction: affectUI MCP (search/list/get_component/get_source), the shadcn registry
  JSON at affectui.com/r/<slug>.json, and the single-file TSX+injected-CSS source. Use when
  planning an affectUI port, extracting props/CSS/motion/DOM from affectUI source, mapping
  React/data-attribute behaviour to Nordcraft + Spark Core, aligning visuals with canonical
  affectUI source, or building affect-* components. Classic style ONLY — never use "-clean"
  slugs or clean-style source. Free/MIT items only; if an item is Pro, report it and stop.
  Never copy React/TSX directly or treat general UI conventions as affectUI ground truth.
  Serialization grammar lives in the `nordcraft` skill; primitive behaviour in `spark-core-nordcraft`.
status: candidate
workflows: [A, B]
kind: adapter
authority: design-source-adapter
compatibility: {affectui: "classic free tier; pin registry snapshot per extraction"}
---

# affectUI to Nordcraft (classic, free tier)

Rebuild affectUI's three layers natively in Nordcraft: theme tokens (`--aui-*` → Nordcraft css-variables), behaviour primitives where appropriate (Spark Core), and component composition. Do **not** translate React mechanically. **Classic style strictly**: the slug as listed (e.g. `button`), never the `-clean` variant. **Free items only** (75 MIT items at time of writing); if Arc MCP/registry marks an item Pro, report it and do not attempt to bypass the restriction (Pro `get_source` needs the user's access key in the MCP connection).

Environment note: in this setup the companion skills are named **`nordcraft`** (paste grammar) and **`spark-core-nordcraft`** (primitive contracts). Load/apply those; do not rely on this skill for Nordcraft workflow grammar.

## Required inputs before generation

Collect as much as available and label unavailable evidence explicitly:

1. **affectUI identity and public API:** slug (classic), description, props with defaults/requiredness, variants/sizes, composition, events/payloads, keyboard and ARIA rules — from `get_component(slug)` or `https://www.affectui.com/components/<slug>`.
2. **Registry source:** `https://www.affectui.com/r/<slug>.json` (shadcn registry item: `files[].content` is the full TSX with injected CSS), or MCP `get_source(slug)`. affectUI items are single self-contained `.tsx` files — styles, keyframes, and internal `--ui-*` variables are all in that one file. Repo: <https://github.com/kuratlielia/uiarc> is **Arc**, not affectUI — do not confuse sources.
3. **Visual recipe:** exact DOM nesting, `data-*` state attributes, internal CSS variables and their `--aui-*` globals with fallbacks, dimensions, borders, padding, typography, icon SVG paths, state selectors (`:hover`, `:active`, `:focus-visible`, `:disabled`, `[data-loading]`…), responsive/dark rules.
4. **Motion recipe:** numeric transition/animation durations, easings, transform deltas, keyframes, what triggers motion, WAAPI (`el.animate`) usage, and the reduced-motion branch. affectUI has **no animation library** — motion is CSS transitions/keyframes + occasional WAAPI/JS measurement. Extract numbers from source; do not guess.
5. **Behaviour mapping:** native element vs Spark primitive, controlled/uncontrolled pair, slots, portals, context, and where a required inner `sc-button`/wrapper part changes DOM/CSS.
6. **Existing project state and golden examples:** latest saved component/token exports. Never infer a previously generated paste was applied.

MCP is excellent for discovery and docs (`search_components` incl. `free_only`, `list_components`, `get_component`). For numeric CSS/motion values, MCP docs summaries are not always sufficient — read the registry/`get_source` TSX yourself rather than guessing. Do not transcribe raw React; extract a structured recipe (DOM map, class recipe, token map, motion values, icons, state logic).

## Source precedence

- **affectUI visual design and motion:** shipped TSX + injected CSS (registry/`get_source`) > component docs page > general library conventions. Watch for shipped-but-hidden code (e.g. elements the CSS hides) — extract what actually renders.
- **affectUI public props/events/composition:** verified affectUI MCP/spec plus current source; if they conflict, report the version and use current source for the target version.
- **Spark anatomy:** installed package and working `so-*` wrappers (e.g. the SPARK CORE DEMO project), cross-checked with https://sparkcoredocs.nordcraft.site/. `so-*` wrappers do not define affectUI's public API.
- **Nordcraft serialization:** current editor-saved golden JSON > `nordcraft` skill.

Never use “general UI component conventions” for props/composition. Verify from affectUI source first — e.g. affectUI's Select/Date Picker deliberately reuse the Text Field look; that is a source fact to confirm per component, not an assumption.

## Classic-style and free-tier rules (non-negotiable)

- Slug must **not** end in `-clean`. If `get_component` mentions a clean style exists, ignore it: use the classic slug for docs, registry URL, and `get_source`.
- Verify free status before designing (`search_components` with `free_only: true`, or the item's tier in `list_components`). Pro item → report slug + pricing pointer and stop; never reconstruct Pro source.
- If a classic item's docs page mentions `?style=classic`, that is the canonical variant to study.

## Project establishment (before the first component)

Do not start generating components from an empty project without this groundwork:

1. **Free-tier inventory / master register.** Enumerate every free classic item first (`list_components` per section + `search_components` with `free_only`), and record per item: slug, section/category, tier proof, behaviour class (A Spark / B Spark+composition / C native / D defer), dependencies, complexity, and lifecycle status: `Discovered → Free-verified → Source-extracted → Architecture-approved → Tokens-mapped → Implemented → Validated → Visually-verified → Documented → Released`. Pro items are excluded at identification; keep MIT licence notices for adapted free source. Build in dependency order (tokens → atoms → compounds → composites → pages), never alphabetically.
2. **Three-tier token architecture.** Tier 1 foundation tokens (raw palette, type scale/weights, spacing, radius, elevation, control sizes, durations/easings, z-layers) extracted from affectUI source values — do not impose a generic 4/8px system if source values differ. Tier 2 semantic tokens (`--aui-*` names preserved where affectUI defines them; additional Nordcraft system tokens are documented extensions). Tier 3 component-scoped variables (internal `--ui-*` recipes) stay inside components. Changing a Tier-2 token must propagate to every component using it — if it doesn't, the token is mislayered.
3. **Naming conventions.** Public components `affect-<slug>`; parts `affect-<component>-<part>`; internal helpers `affect-internal-*`; original compositions `pattern-*`; original blocks `block-*` (verified free affectUI blocks may keep source identity via `affect-block-*`); documentation components `docs-*`, documentation pages `Docs*`; theme variables `--aui-*`. Preserve affectUI's actual prop names (`variant`, `size`, `loading`, `disabled`, `open`, `value`…) — never invent `is*`/`show*` variants.
4. **Living documentation is part of the system, not an afterthought.** Every component ships with a docs example using the *actual production component* (no duplicated demo implementations): preview, variants/sizes/states, attributes/events tables, accessibility, motion, light/dark, source + deviations. Build the minimal docs shell with the first release, then grow it per family.
5. **Spark Core must be installed and `sc-provider` established before any Tier-2 compound** — inspect the installed package in the target project; do not assume the demo project's wrapper set exists there.

## Workflow

### 1. Extract and write a decision sheet

Complete `references/extraction-sheet.md` (copy its fields into your notes/response). Include:
- Public API target with affectUI prop names (prefer affectUI's own names — e.g. `variant`, `size`, `loading`, `icon` — over invented `is*` aliases).
- Source evidence: docs URL, registry URL, MCP tier check, exact source files read (usually one TSX).
- Composition decision and deliberate deviations, with reason and consumer impact.
- Node anatomy: root tag/component, every intermediate Spark part, slot names, fallback children, which node receives which style/state class.
- Controlled loop: controlling prop, event fired, consumer payload, where state lives (Spark vs consumer variables).
- Token delta in one batch-level css-variables paste, with token ownership (new, reused, fill/foreground pair, border/surface pair, internal/component-scoped variables).
- State/motion matrix: default, hover, active/press, focus-visible, disabled, loading/open/checked as applicable, **and reduced motion** (affectUI always ships one — preserve it).

### 2. Choose native vs Spark consciously

Native is often best when affectUI itself is native and visually specific (Text Field, Text Area, native checkbox rows, OTP input, sliders built on real inputs). Spark is preferred for behaviour-heavy overlays/menus and matching selection semantics (Dialog, Popover, Dropdown, Context Menu, Select, Tooltip, Switch, Checkbox, Radio Group where the affectUI model fits, Tabs/Segmented, Toggle Group, Accordion, Slider, Toast) when its wrapper surface does not compromise the affectUI API.

Do not choose `sc-*` simply because a similarly named `so-*` demo wrapper exists. Conversely, do not choose raw native controls for Dialog/Select/etc. and then recreate focus trapping and keyboard behaviour casually. Record the mapping and dropped behaviours. (Decision procedure details: `spark-core-nordcraft` skill.)

### 3. Re-token and restyle accurately

- Component names `affect-<slug>` (e.g. `affect-button`); theme tokens `--aui-*` (keep affectUI's global names in the theme so source recipes map 1:1); per-component internal variables (`--ui-btn-*` in source) become component-scoped `customProperties`/variant styles — do not leak them as theme tokens.
- No raw hex/px in component style rules except documented geometry (SVG paths, 1px hairlines). Put values in token definitions and reference `var(--aui-...)` (with fallback only while tokens are unverified; drop fallbacks once tokens are confirmed in the theme).
- Map affectUI tokens semantically, respecting role pairs: solid fill + its foreground, text-on-subtle tint vs fill, control border vs page, thumb vs track. Do not blindly reuse one token across different contrast pairs.
- Contrast floors: normal text 4.5:1, large text 3:1, non-text control boundaries and thumb/track pairs 3:1 — check light, dark, hover, checked, disabled. Darkening a fill token so white foreground passes is a correct deliberate deviation; record it, don't "restore canonical values" without re-measuring.
- Match exact source sizes when possible (affectUI Button: sm 32px / md 40px / lg 48px high). If Spark forces a deviation, document it instead of claiming parity.
- Dark mode: affectUI switches via ancestor `.dark`/`[data-theme="dark"]` redefining internal variables. In Nordcraft this becomes **theme values** (Light/Dark) on the `--aui-*` tokens — translate values, not the ancestor-selector mechanism.

### 4. Generate with companion skills

Load `spark-core-nordcraft` for every Spark-backed component and `nordcraft` for all serialization. Rules from verified affectUI source (see `references/affectui-verified-patterns.md`):

- `data-*` state attributes in source (`data-variant`, `data-size`, `data-loading`, `data-icon-only`) → Nordcraft `classes` formulas (`{"formula": ...}`) + variant styles.
- Unknown variant/size values fall back to defaults in affectUI source (e.g. `VARIANTS.includes(variant) ? variant : "primary"`) — replicate with a `switch` formula default, never leave an unknown value unstyled.
- Loading pattern (Button): stay focusable, set `aria-busy` + `aria-disabled`, swallow clicks in the click handler — do **not** use native `disabled` for loading. Icon-only needs `aria-label`; icon slots are `aria-hidden`.
- Events must emit the affectUI payload (e.g. bare boolean/value), translating Spark/DOM payloads at the wrapper boundary (verify extraction paths live; do not assert payload shapes statically).
- Motion: durations and easings are different tokens — keep them separate (`--aui-duration-*` vs `--aui-ease-*` style roles). Springs in affectUI are CSS `cubic-bezier` approximations already; WAAPI width-morphs (Button label morph) need a Custom action/`addListener` (Spark package has resize-observer helpers) or a documented CSS approximation — name approximations as approximations.
- Preserve reduced-motion variants (`prefers-reduced-motion` mediaQuery → no animation / 1ms transitions).
- Native input font-size anti-zoom pattern from verified projects: 14px desktop, 16px at `max-width: 640px` (width media query — **not** `pointer: coarse`, which flattens unconditionally in Nordcraft).

### 5. Validate and verify

Static self-check against the `nordcraft` skill (shape table, `apply`-only refs, workflow `parameters: []`, event `trigger` fields, context subscription both sides, tokens declared before use). Only after a batch passes:
1. Paste in editor; copy saved components back and diff (golden loop).
2. Verify live: keyboard, focus ring location, controlled state, callback payloads, `label[for]`/`id` agreement, `aria-describedby`/`aria-invalid` wiring, portals, light/dark at narrow width.
3. Store each source-verified approximation/deviation in the extraction sheet; do not redesign verified components unless new source proves a material difference.

## Canonical lessons worth retaining

- **Read current source before dramatic effects.** affectUI/Button's width-morph, shimmer label (`::after` with `attr(data-text)` + `background-clip: text`), and remount-by-key entrances are JS/CSS techniques — decide per component whether Nordcraft can replicate (variants/animations/Custom action) or must approximate, and document it.
- **Enum fallback is part of the API.** affectUI source defensively falls back unknown variant/size to defaults; Nordcraft `switch` defaults must do the same.
- **Contrast pairs are role-specific.** A token that passes as text-on-tint may fail as control border or thumb/track; measure each pair (see verified patterns).
- **Duration scopes are semantic.** affectUI duration roles (instant/exit/fast/standard/spring/considered — verify exact values per component/theme) must not be conflated with easing tokens.
- **API naming consistency.** Use affectUI prop names on new `affect-*` components; if an older component used a different convention, track it as a documented deviation instead of silently propagating both.

## Scope and port order

Classify each port: **A** Spark primitive + styling/wrapper · **B** Spark + custom composition/slots/state · **C** Pure Nordcraft custom element/formula/workflow composition · **D** Defer — complex physics, canvas, contenteditable, streaming simulations, or large visualizations; reassess from source rather than pretending Spark covers it.

Suggested batches (adjust to dependencies/project state): foundation tokens + button family → text fields (Text Field, Form Field, Text Area) → simple choice (Checkbox, Switch, Radio Group, Rating, Segmented Control, Toggle Group) → overlays (Dialog, Popover, Hover Card, Tooltip, Dropdown/Context Menu, Select/Combobox) → disclosure/navigation (Accordion, Tabs, Breadcrumb, Pagination, Stepper) → feedback/display (Toast, Badge, Avatar, Skeleton, Spinner, Progress/meter, Card, Empty State) → AI-product surfaces (Approval Card, Tool Call Card, Chat Composer, Agent Task Card, Thinking State, Message Actions…) as composites over the primitives above. Batch tokens once, related components together, then a single audit. Do not hardcode a universal schedule if project evidence shows another component blocking.

## References

- Read `references/extraction-sheet.md` before implementing a new family or doing a source-alignment pass.
- Read `references/affectui-verified-patterns.md` for source-verified component patterns, token/motion recipes, and contrast decisions.
