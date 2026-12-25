# Arc (free) → Nordcraft: Study-to-JSON Plan

**Objective:** Use Arc (uiarc.dev) free components as the design source, translate them with the **spark-core-nordcraft** skill (behaviour/anatomy) + **nordcraft** skill (pasteable JSON grammar), and build a strong, token-driven design system in Nordcraft — one verified paste at a time.

**Access (free tier, confirmed live):** Arc MCP `https://uiarc.dev/api/mcp` — `search_components`, `list_components`, `get_component`, `get_install_command`, `get_skill`. Free items only (Pro source/skills excluded; that is enough to start).

---

## 1. How to study an Arc component (per-component intake protocol)

For every component, in this order:

1. **Find it** — `search_components` by intent (“confirm destructive action”) or `list_components` by category/tier.
2. **Read the spec** — `get_component(id)` and/or fetch `https://uiarc.dev/components/<id>/markdown`. Capture:
   - when to use / when **not** to use (and the recommended alternative)
   - props table (name, type, default) → becomes Nordcraft **attributes**
   - variants & sizes, all states (hover, focus-visible, disabled, loading, open…)
   - keyboard interactions, accessibility notes (aria, roles)
   - motion notes (springs → durations/easings/scales to approximate in CSS)
   - responsive behaviour, performance notes
   - dependencies (other Arc parts, icon sets, `motion` lib usage)
3. **Get the real source** — the shadcn registry item: `https://uiarc.dev/r/<id>.json` (same URL `get_install_command` returns). This is the ground truth for class names, token usage, structure, and motion values. The markdown is the summary; the registry source is the evidence.
4. **Get the shared foundation** — tokens/utilities the component imports (`foundation.css`, `lib/motion-tokens.ts`, `cn` utils). Extract only the tokens it actually uses.
5. **Write an extraction sheet** (one markdown file per component in the project): props→attributes mapping, variant→class-formula mapping, state→variable/condition mapping, motion→CSS mapping, Spark primitive decision (§2), Nordcraft-only constructions needed (§3), and explicit “dropped/simplified” list (e.g. ResizeObserver width-morph).

No component is generated from memory or screenshots — only from its markdown + registry source.

## 2. React → Spark Core mapping (decision rules)

Spark Core is the Radix-equivalent layer, so Arc’s Radix-based parts map structurally:

| Arc pattern | Spark Core target | Notes |
|---|---|---|
| Button / action button / split button (menu part) | `sc-button` standalone; split → `sc-button` inside `sc-dropdown-trigger` | Press scale → `active` variant transform |
| Dialog, Drawer, Bottom sheet, Share sheet | `sc-dialog-*` / `sc-bottom-sheet-*` | Wrapper owns uuid aria ids + transition CSS |
| Popover, hover card, confirm popover | `sc-popover-*` (portal `position` chosen deliberately) | `modal:false` default — different from Dialog |
| Dropdown / context / user menu | `sc-dropdown-*` / `sc-context-menu-*` / `sc-menubar-*` | Sub-triggers contain menu **items**, not buttons |
| Tooltip | `sc-tooltip-*` | Trigger wraps any element — no `sc-button` forced |
| Select, morph select | `sc-select-*` | `type: single\|multiple`; payload key `value` vs `values` |
| Combobox | Custom: input element + `sc-popover-*` list | No Spark combobox primitive — composition, Phase 3 |
| Switch, checkbox, radio group/cards, toggle group, segmented control | `sc-switch-*`, `sc-checkbox-*`, `sc-radio-group-*`, `sc-toggle-group-*`, `sc-tabs-*` (segmented) | Use exact controlled pairs from Spark §4 |
| Slider (incl. multi-thumb) | `sc-slider-*` | One thumb-wrapper per thumb |
| Accordion, expandable sections | `sc-accordion-*` / `sc-collapsible-*` | `value` is `string[]` |
| Tabs (sliding indicator) | `sc-tabs-*` + `sc-tabs-indicator` | `manual-mode` semantics preserved |
| Toast / toast stack | `sc-toast-provider` + `showToast` context call | `success/warning/critical` classes |
| Progress, usage meter | `sc-progress-bar-*` | Indicator auto-sizes from `value`/`max-value` |
| Avatar / avatar group | `sc-avatar-*` (image + fallback `render-delay`) | Groups = repeat composition |
| Separator, toolbar, scroll area | `sc-separator-*`, `sc-toolbar`, `sc-*-scroll-area` parts | — |
| Swipe actions, swipe-to-dismiss | `sc-swipe-handler` (`container-id`, `dismiss-factor/speed`) | Bottom Sheet internal swipe for sheets |
| Hold to confirm | Custom molecule: pointer events + `sleep`/`interval` workflow | No primitive — build carefully, test touch |
| Date picker, calendar, rating, tag input, editors, charts, tables | **No Spark primitive** — custom Nordcraft components (repeat grids, formulas, `addListener`/Custom actions where needed) | Phase 3+; scope honestly per component |
| Breadcrumb, pagination, cards, alerts, skeleton | Custom molecules over element nodes | Skeleton = pulse `animations` record |

Translation rules that always apply (Spark skill): triggers that require `sc-button` get `sc-button` (instance: `package: "sparkcore"`); controlled state uses the component’s documented pair only; portal `position` is chosen per component (Popover/Select/Tooltip default `absolute`); transitions hook `.open/.open-transition/.closing/.close-transition` (+ side `-in/-out` classes); scrollable overlay content goes in the scroll-area part; Dialog-family content gets uuid `aria-labelled-by/described-by` ids.

## 3. React → Nordcraft JSON translation rules (nordcraft skill)

- **Paste modes, in dependency order:** `css-variables` (tokens) → `files` (components, dependencies first) → `nodes` (into pages) → section pastes (variables/attributes/formulas/workflows into existing files).
- **Props → attributes** with `testValue`s; **state → variables**; **derived UI → formulas** (reference named formulas with `type:"apply"` only — `["Formulas",…]` paths do not exist); **effects → workflows** (definitions carry `parameters: []`; calls carry wrapped `{formula}` params — except `SetURLParameters`, which is bare).
- **Shape discipline:** consult the bare-vs-`{formula}` shape table before every paste; classes are wrapped, attrs/condition/repeat/SetVariable.data are bare.
- **Lists/repeats:** node `repeat` + `repeatKey`, read `ListItem.Item/Index` in nodes; `Args.item/index` only inside formula callbacks (`map/filter/find/…`).
- **Truthiness:** Nordcraft falsy = only `false/null/undefined` (`""` and `0` are truthy) — guards like “no label” must test `size(x) > 0` via `switch`, not `defaultTo`.
- **Events:** every handler is `{trigger, actions}` — `trigger` required (`"click"`, lifecycle `"Load"` / `"Attribute change"` copied from saved components).
- **Contexts:** provider exposes with `exposeInContext: true`; consumers must declare a `contexts` subscription and read `["Contexts", providerKey, formulaKey]`; cross-component workflow calls use `contextProvider`.
- **Motion:** CSS `variants` (`active` press scale, `hover`, `focus-visible`, `mediaQuery` incl. `prefers-reduced-motion`) + Spark transition classes + node `animations` records (`{position, key, value}` keyframes). Springs approximate to timed CSS transitions — note the approximation in the extraction sheet.
- **Styles:** Tailwind classes do not exist in Nordcraft — translate to `style` records manually, referencing **tokens** (`var(--token, fallback)`) never raw hex; dynamic values go through `customProperties` (`{formula, unit?}`), matching whatever field the target component already uses.
- **Icons:** record Arc/Lucide icon names; render via the project’s icon component or inline SVG element nodes — never emoji/unicode glyphs in controls.

## 4. Build order (phases — one verified paste at a time)

> **Harness note (from Nordcraft AI's in-project plan):** before Phase 0 components, produce a master register of all free classic items (slug, tier proof, A/B/C/D class, dependencies, complexity, lifecycle status Discovered→Released) via MCP `list_components`/`free_only` search, and adopt the three-tier token model (foundation → semantic `--aui-*` → component-scoped) plus naming conventions (`affect-*`, `affect-internal-*`, `pattern-*`, `block-*`, `docs-*`, `Docs*`) and a living docs shell from the first release. The in-editor Nordcraft agent implements/audits inside the project; this plan + the two skills govern source study, generation, and QA.

- **Phase 0 — Foundation:** token set from Arc’s foundation (semantic colors light/dark, radii, spacing, type scale) as one css-variables paste; `app-provider` component wrapping `sc-provider` (files paste); **Button** as the proof component (tokens → `sc-button` wrapper → variants/loading/reduced-motion). Paste, verify in editor, copy the saved Button back as a golden example.
- **Phase 1 — Tier-1 atoms (no Spark behaviour):** Badge, Avatar wrapper (over `sc-avatar`), Separator wrapper, Skeleton, Kbd, form-field shell (label + input element + error text — Spark has no text-field primitive), Input atom.
- **Phase 2 — Tier-2 Spark compounds:** Dialog, Bottom Sheet, Popover, Dropdown, Select, Tabs, Tooltip, Toast stack (provider + region), Switch/Checkbox/RadioGroup/ToggleGroup wrappers, Accordion, Slider wrapper. Each built to the Spark anatomy with its transition CSS recipe and correct controlled pair.
- **Phase 3 — Composites & blocks:** settings rows (label + switch + description), menu rows with icons, dialog forms, combobox composition, command-palette-lite (input + popover + repeated list), card compositions.
- **Phase 4 — Pages & screens:** routes with proper `route` declarations (`Route parameters` access), pages composed only from Tier 1–3 components, tables/lists via `repeat`.
- **Phase 5 — Polish:** motion pass (transition classes, animation records, reduced-motion variants), responsive variants, dark-theme token check, accessibility pass (focus, Esc, Tab traps, aria ids).

## 5. Verification protocol (every component, no exceptions)

**Before generating:** extraction sheet complete; Spark parts list copied from the component’s doc page; controlled pair selected; portal position chosen; shape-table check for every formula placement; dependencies listed (must exist before this paste).

**After pasting (in editor):** paste succeeds without repair; component renders with test values; states exercised manually (hover, focus-visible, disabled, loading, open/close, Esc, Tab trap where modal); light/dark token check; then **copy the saved component back and diff** — the saved version becomes the golden example for that component, and its envelope field names (`customProperties` vs legacy `styleVariables`, exact `trigger` strings) govern all future generations in that project.

**Failure handling:** if a paste breaks, diff envelope first (re-copy from editor), then shape-table wrapping, then `apply` keys — in that order — before changing structure.

## 6. Working artifacts (kept in the project workspace)

- `arc-specs/<id>.md` — extraction sheet per Arc component studied
- `tokens/` — the css-variables paste + token mapping table (Arc token → Nordcraft token)
- `pastes/` — generated JSON, one file per paste, numbered in dependency order
- `golden/` — editor-saved copies returned after each successful paste (regression references)
- `mapping.md` — the living Arc→Spark→Nordcraft mapping decisions and dropped/simplified list

## 7. Scope honesty

Free tier covers the start (122 components/15 blocks per Arc's homepage; the site's other counters vary by view, but free access itself was **verified live via MCP** — `search_components`/`get_component` return full specs, and the connection is authenticated at free tier). Spark Core covers the primitive layer; charts, calendars, editors, and motion-heavy specials are custom builds or later phases, not ports. Pro Arc source (100 components, most blocks/screens) and Pro skills stay out until/unless a Pro token is added. Paste envelopes are editor-observed — the golden-example loop is what keeps generated JSON honest over time.
