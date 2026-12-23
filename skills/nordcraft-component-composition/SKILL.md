---
name: nordcraft-component-composition
description: >-
  Build and compose Nordcraft components FAST by copying proven composition recipes from the
  Spark One / SPARK CORE DEMO starter (259 components, sparkcore package): thin pass-through
  wrappers, content+context wrappers, provider composition, loading-overlay buttons, field and
  toast patterns, showcase/test compositions. Use whenever building a new component, wrapping a
  Spark primitive, composing blocks/pages from primitives, or deciding anatomy/slots/attrs for a
  component — copy the recipe chain from references/recipes.md instead of designing anatomy from
  scratch. Behaviour contracts live in `spark-core-nordcraft`; paste grammar in `nordcraft`.
---

# Nordcraft Component Composition (recipe-driven)

Speed rule: **never design a component's anatomy from memory when a proven recipe exists.** The SPARK CORE DEMO export contains a complete, working wrapper layer (`so-*`, 145 components) over the `sparkcore` package (217 components: 152 public `sc-*` + private `_sc-*` engines). This skill turns that export into copy-adapt recipes. Full per-component dumps (nodes, packages, slots, attrs, events, classes, style keys, variant counts) are in `references/recipes.md` — read the relevant family there before building.

## Architecture priority (read before copying any recipe)

- **Canonical architecture: the SPARK CORE DEMO / Spark One export** (`recipes.md`) — package engines (`_sc-modal`, `_sc-popper`, `_sc-menu`), `so-*` wrapper chains, `app-provider` composition. When recipes conflict, this source wins. (Its theme/token *values* are demo-specific — do not copy its token scales, names, or fonts; token architecture follows `nordcraft-design-system-governance` + the chosen design source.)
- **Prototype only: the Rubies HeroUI RN export** (`rubies-recipes.md`) — a feature/flow prototype to *recreate properly* on the Spark One architecture (its stage/SPA-step shell, auth/keypad/chat flows, wallet views are product requirements, not architecture templates). Do not copy its structural anti-patterns: three coexisting bottom-sheet generations, duplicated Button attributes (`disabled`+`isDisabled`), native buttons drifting outside the atom layer, demo scaffolding mixed into app components. Extract the *behaviour/intent*, rebuild on the canonical chains.

## The 5-step fast composition method

1. **Pick the recipe family** (index in `references/recipes.md`): overlays (dialog/alert/bottom-sheet/popover), menus (dropdown/context/menubar), selection (select/tabs/checkbox/switch/radio/toggle/slider), disclosure (accordion/collapsible), feedback (toast/tooltip/progress), display (avatar/badge/separator/spinner/skeleton), forms (`so-field` family), buttons (`so-button-*`).
2. **Copy the chain exactly** — component-instance names with `"package":"sparkcore"` for `sc-*`, child order, slot names, and intermediate wrapper nodes. Do not flatten intermediate nodes (e.g. `sc-switch-container`, radio item-wrapper, popover anchor) — they carry context/props/layout. Fresh short node IDs; names/packages/slots are the contract.
3. **Bind attrs pass-through** — wrapper `attributes` mirror the primitive's relevant props (e.g. `so-dialog`: `open/modal/default-open` + `onOpenChange` event passthrough; `so-select`: `type/value/default-value` + `onValueChange`; `so-progress-bar`: `value/max-value/aria-label`). Never add DOM attributes to `sc-*` instances — their `attrs` are a prop schema (verified failure: `aria-describedby` rejected on `sc-checkbox-root`; Spark uses `aria-labelled-by`/`aria-describedby` spellings per its own schema).
4. **Style at the recipe's surface** — layout/sizing styles on instance roots; transition/state styles as `variants` on the exact node the primitive emits classes on (backdrop variants ≠ content variants; content wrappers in the demo carry the open/close-transition variant sets). Tokenize values (`var(--token, fallback)`), dynamic values via `customProperties`.
5. **Verify with the recipe checklist** (§Verification) — then paste/build, run the golden loop (copy saved version back, diff).

## Core patterns (the reusable shapes)

### Thin pass-through wrapper (most `so-*` roots)
Root = single `sc-*` component instance; wrapper attrs/events are the primitive's, forwarded bare. Slots: named (`trigger`, `content`) exactly as in the recipe; consumer children target them via their own `slot` property. No wrapper state when the primitive owns it (`so-dialog`, `so-select`, `so-separator` have zero variables). Add wrapper state only for wrapper-owned concerns (see Field).

### Content + context wrapper (dialog/sheet/popover/toast bodies)
Content component holds id variables + exposed formulas, binds them to the primitive's aria attrs, and a default slot for children:
- `so-dialog-content`: vars `titleId`/`descriptionId` (uuid-generated), formulas exposed in context, root `sc-dialog-content` with `aria-labelled-by`/`aria-described-by` bound to those vars.
- `so-dialog-title`: consumes the context (declared `contexts: {so-dialog-content: …}` subscription), sets `id` from the context formula key on its root heading component. **Keys, not names** — generate your own file-local keys, never transplant demo IDs (`ZA3oS6` etc. belong to that file).
- Toast variant: `so-toast` consumes **`sparkcore/sc-toast-data`** context (package provider) with its own `titleId`/`messageId` vars.

### Provider composition (`app-provider`)
Root = `sc-provider` instance; children: toast provider wrapping the default slot, plus global `<style>` element nodes (body/search global CSS as text children) and a scrollbar-styles component. Pattern: **one app-level provider component** owns global styles + toast region; pages compose content through its slot. Font `@font-face` declarations belong in this global-style layer (verify it applies app-wide in the editor).

### Button (loading overlay pattern)
`so-button-primary`: root = `sc-button` (attrs `id/type/disabled/aria-label`, event `onClick`), children = default slot (label, with text fallback child) + an absolutely-positioned overlay `<div>` (class `overlay`) containing `so-spinner`, shown via `condition` on the `loading` attribute. Wrapper attrs: `id/type/loading/disabled/aria-label`, event `onClick` passthrough. This is the proven Spark-root button — use it as the default candidate; native-root only with a recorded ADR exception (see `spark-core-nordcraft` §2).

### Field pattern (`so-field` family)
`so-field` root is a plain `<div>` + default slot, owning context state internally: vars `value/inputId/isFocused/descriptionIds`, exposed formulas, workflows for focus/input handling, events `onChange/onInput`. Type variants (`so-field-email/text/number/password`, `so-field-label/icon/info/password-toggle`) compose around it. Lesson: form-field context is *wrapper-owned state* — the one justified exception to "no wrapper variables"; consumers subscribe by formula keys and must tolerate standalone use (null-safe reads + local fallbacks).

### Toast pattern
`so-toast-provider`: `sc-toast-provider` (attrs `duration/swipe-directions`) → default slot + `sc-toast-portal` → `sc-toast-region` (`spacing`, `aria-label`) → `so-toast` template consuming `sc-toast-data`. Trigger anywhere via the provider's `showToast` context workflow (Spark skill §9 Toast); never hand-roll toast state.

### Showcase/test composition (for your own QA pages)
Demo pages compose via `example-container` → `showcase` (title + content) blocks with component instances inside named slots. Reuse this shape for comparison/test pages: one showcase block per variant group, headings stating what's being tested, results logged visibly. A test page you can't read from a screenshot is not a test instrument.

### Icon pattern
`icon-*` components are single-purpose components wrapping one SVG; `button-icon` wraps an icon component as button slot content. Inline SVG element nodes are fine; never emoji/unicode glyphs in controls.

## Speed rules

- **Copy chains, not screenshots.** If a part name/package/slot isn't in the recipe or Spark docs for that version, it doesn't exist — verify in the installed package before inventing (drift examples: `sc-switch-container` in package vs `sc-switch-content` in older docs).
- **Controlled XOR uncontrolled, decided once per wrapper:** pass through `open`+`onOpenChange` *or* `default-open`, per the primitive's documented pair (`spark-core-nordcraft` §4). Never mirror primitive state into wrapper variables unless the wrapper owns the API (Field pattern excepted, documented).
- **Slots are contracts:** named slots (`trigger`, `content`, `trigger-list`, indeterminate) must match consumer `slot` properties exactly; fallback children inside slots prevent blank renders.
- **Styles live where the recipe puts them:** instance `style` for layout, `variants` for state/transition classes, `customProperties` for values that must pierce into the primitive. Don't sprinkle styles on intermediate context nodes.
- **Dependencies first:** tokens → provider → atoms (`so-button-*`, icons, spinner) → compounds (`so-dialog`…) → compositions. A paste whose dependencies aren't installed is a broken install (see `nordcraft-registry` manifests).

## Verification checklist (per composed component)

- [ ] Recipe family read from `references/recipes.md`; chain matches (names, packages, slots, child order, intermediate nodes intact)
- [ ] Attrs bound are verified props of that primitive version — no invented DOM attrs on `sc-*`
- [ ] Controlled pair correct; change event forwarded with source-shaped payload (payload extraction flagged for live test when undocumented)
- [ ] Context: provider exposes (keys), consumer subscribes (same keys), standalone fallback safe
- [ ] Transition/state variants on the exact nodes the primitive emits classes on; reduced-motion branch present
- [ ] Paste/build accepted, states exercised live (open/close, Esc, focus, pending, disabled), golden copy-back diffed

## References

- `references/recipes.md` — extracted node-chain recipes for 52 demo components across all families (generate more from the export the same way for families not dumped). Source export: SPARK CORE DEMO project (`so-*` wrappers + `sparkcore` package of 217 components; package internals `_sc-modal`/`_sc-popper`/`_sc-menu` are engines — compose with public `sc-*` parts only).
- `references/rubies-recipes.md` — recipes from the "Rubies x Hero UI app" export (96 components): page-root provider + stage machine, SPA-step navigation shell, formula-styled Spark Button, three sheet generations, auth/keypad/phone flows. Architecture analysis: `docs/rubies-heroui-architecture.md` in the skills repo.
- Behaviour contracts: `spark-core-nordcraft` skill · Paste grammar: `nordcraft` skill · Governance: `nordcraft-design-system-governance` · Packaging: `nordcraft-registry`.
