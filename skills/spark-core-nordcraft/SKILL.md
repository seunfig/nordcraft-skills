---
name: spark-core-nordcraft
description: >-
  Spark Core v1.5.0 reference for Nordcraft/toddle: the 25 Radix-style headless primitives
  (Dialog, Bottom Sheet, Popover, Dropdown, Select, Tabs, Accordion, Toast, Tooltip, menus,
  selection controls and utilities), their compound part anatomies, controlled/uncontrolled
  attribute pairs, portal positioning, transition classes/events, Provider context, Roving Focus,
  Swipe Handler, addListener and uuid. Use whenever building, wrapping, styling or debugging any
  sc-* Spark Core component or sc-provider in Nordcraft — even if the user only says "dialog",
  "sheet", "dropdown", "popover", "tabs", "select", "toast" or "make it accessible" in a
  Spark Core project. Every fact here is sourced from the official v1.5.0 docs; project-specific
  Rubies wrapper conventions are quarantined in the Appendix and are NOT Spark Core facts.
---

# Spark Core v1.5.0 — Nordcraft Reference (`spark-core-nordcraft`)

## 0. Source, trust rule, and how to use this skill

- **Single source of truth:** official docs <https://sparkcoredocs.nordcraft.site/> (mirror of
  <https://spark-pro.dev/spark-core>), version **v1.5.0 (02.08.2025)**. The Nordcraft mirror still
  contains toddle-era text (install via the toddle packages section, "View original documentation").
  Treat component names/contracts as identical; treat install-path wording with care in Nordcraft.
- This skill summarises those docs. If a detail you need is **not here**, fetch the component's doc
  page before inventing it — especially **event payload shapes**, which the docs describe by name
  only (e.g. `onOpenChange`, `onValueChange` payloads are undocumented). Inspect the actual
  installed component/instance in the editor to confirm payload keys.
- **Never attribute project conventions to Spark Core.** Anything named `so-*`, `app-provider`,
  `packages/sparkcore/…`, or a hard-coded short ID (`ZA3oS6`, `fhkO9x`, …) is a *project* artefact,
  not a Spark Core API. See Appendix A. Short IDs are per-file; never copy them between files.
- Docs gaps exist (flagged below where relevant). Do not fill a gap by analogy to Radix React —
  e.g. do not assume a `default-*` attribute exists because a sibling component has one.

## 1. First principles (official)

- **Minimal-to-zero styling:** components ship with minimal to no built-in styles. You own all
  visual styling via the parts' exposed styles/classes. Spark Core owns behaviour, ARIA
  attributes/roles, focus management and keyboard navigation.
- **Compound parts, slotted composition:** each component decomposes into atomic parts
  (`Root`, `Trigger`, `Portal`, `Backdrop`, `Content`, `Close`, `ScrollArea`, `Item`, …).
  Assemble only the parts you need; optional parts (Backdrop, Arrow, Indicator) are truly optional.
  Not every component has every part — Toast, Tabs, Checkbox etc. do not follow the overlay shape.
- **Uncontrolled by default, controllable when needed:** behaviour wiring is internal, so a
  component works with no state in the parent. Control it only when external state must drive it
  (see §4 for the exact attribute pairs — they differ per component).
- **Wrapping is recommended, not mandated:** the official Guides ("Wrap Those Components") advise
  wrapping imported primitives in your own components. Any wrapper architecture (e.g. Rubies
  `so-*`, Appendix A) is your project's choice, not a Spark Core requirement.
- **Install:** packages section → search "Spark Core" → install. Then wrap the app in
  `sc-provider` (§3) before using primitives.

## 2. The `sc-button` contract

- Most triggers/closes are wrappers that **must contain an `sc-button`**; the docs repeat
  *"You need to place an sc-button here"* for: Dialog, Alert Dialog, Bottom Sheet and Popover
  triggers + closes; Dropdown trigger; Tabs trigger; Accordion & Collapsible triggers;
  Select trigger; Menubar trigger; Toast close. The button automatically receives ARIA attributes
  and acts as trigger/close — a raw HTML button in those slots will not be wired by the trigger.
- **Exceptions — do not force `sc-button` everywhere:**
  - Tooltip trigger wraps *any* element (hover/focus/long-press), no `sc-button` requirement.
  - Context Menu trigger is an area listening for right-click/long-press, no `sc-button`.
  - Sub-triggers must contain a **menu item**, not a button
    (`sc-dropdown-sub-trigger` → `sc-dropdown-item`, likewise context-menu/menubar).
  - Standalone `sc-button` outside a trigger is a normal button (see Button entry, §9).
- `sc-button` reference: attrs `aria-label`, `aria-labelled-by`, `direction` (enum, default `ltr`),
  `disabled` (false), `id`, `type` (default `button`); event `onClick` (click, Enter, Space);
  classes `disabled`, `trigger-open` (when used as a trigger whose content is open).

## 3. Provider (`sc-provider`) — required app wrapper

Docs: *"a required wrapper for applications using Spark Core components"*; place the whole app in
its default slot. It manages modal/overlay behaviour and scroll prevention, and exposes context:

| Context | Kind | Doc-sourced behaviour |
|---|---|---|
| `sc-provider / registerModal` | workflow | Register a modal by unique `id` (required). ≥1 registered modal **prevents page scrolling**. |
| `sc-provider / unregisterModal` | workflow | Remove by the same `id`; scrolling restored when none remain. |
| `sc-provider / openModals` | formula | Array of IDs of currently registered open modals (since v1.2.2). |
| `sc-provider / scrollbarCorrection` | formula | Padding applied to `<body>` while scroll is prevented, so removing the scrollbar causes no layout shift. |
| `sc-provider / isIphone` · `isAndroid` · `isIpad` | formulas | Device-detection booleans for platform-specific behaviour. |

Notes: the docs state *that* scrolling is prevented, not the exact CSS mechanism — don't assert
`overflow:hidden` specifics as documented fact. A Rubies wrapper named `app-provider` around
`sc-provider` is a project convention (Appendix A), not required by Spark Core.

## 4. Controlled vs uncontrolled — per-component attribute pairs

Use exactly the pair the component documents. Controlled ⇒ must wire the change event.

| Pattern | Components | Uncontrolled | Controlled | Change event |
|---|---|---|---|---|
| `open` | Dialog¹, Alert Dialog, Bottom Sheet², Popover, Dropdown, Collapsible, Context Menu (no open attrs listed — trigger-driven; `modal` default `true`), Tooltip (⚠ no `default-open` listed), submenu `Sub` parts | `default-open` | `open` | `onOpenChange` |
| `value` (string) | Tabs, Radio Group, menu Radio Groups (internal) | `default-value` | `value` | `onValueChange` |
| `value` (string[]) | Accordion (`type single\|multiple`, `collapsible`), Toggle Group (`type`), Slider (`number[]`) | `default-value` | `value` | `onValueChange` (+ Slider `onValueCommit`) |
| `checked` | Checkbox (`default-checked` ✓), Switch (⚠ docs list **no** `default-checked`), menu Checkbox items (controlled only listed) | `default-checked` | `checked` | `onCheckedChange` |
| `pressed` | Toggle | `default-pressed` | `pressed` | `onPressedChange` |
| `open`+`value` | Select (`type: single\|multiple`; multiple ⇒ `value` is array) | `default-open`, `default-value` | `open`, `value` | `onOpenChange`, `onValueChange`, `onFocusChange`; payload key **`value`** (single) / **`values`** (multiple) |
| Menubar root | `value: boolean` / `default-value: boolean`, `loop` (false) | `default-value` | `value` | `onValueChange`; per-menu `sc-menubar-menu value` (string id) |

¹ Dialog root also has `modal` (boolean, default `true`).
² Bottom Sheet docs list root `default-open` as type `string` and `open` boolean default `false` —
a docs inconsistency; verify in the editor, don't assume symmetry.

Wrapper warning: if you build a wrapper component with its own internal state, syncing
`Attributes.open/value/checked` → internal variable in `onAttributeChange`/`onLoad` is the
*wrapper's* job (Appendix A). Don't double-control: either pass the attribute straight through to
the `sc-*` root and handle its change event, or own the state in the wrapper — not both blindly.

## 5. Portals, positioning and collision (where the old skill was wrong)

Portals do **not** all behave alike. `position` default decides top-layer vs absolute:

| Component family | Portal behaviour (docs) |
|---|---|
| Dialog, Alert Dialog, Bottom Sheet, Context Menu, Menubar, Toast | Portal renders into the **CSS top layer** (stacking/clipping solved by the portal). Dropdown/Sub portals default `position: fixed`. |
| Dropdown, Popover, Select, Tooltip (and subs) | Portal `position` enum, default **`absolute`** (Dropdown: `fixed`). Only `fixed` goes to the top layer and prevents clipping — at the cost of slight lag on scroll. Choose deliberately. |

Positioned **Content** parts (Dropdown, Popover, Select, Tooltip, Menubar/Context sub-contents)
share the positioning attribute family — defaults differ, so check the component page:

- **Defaults:** `side: bottom`; `align`: `start` (Dropdown, Context/Menubar sub-content) vs `center`
  (Popover, Select, Tooltip); offsets `side-offset: 0`, `align-offset: 0` (numbers, px);
  `arrow-padding: 0`; `avoid-collisions: true`; `collision-padding: 0` (Popover also accepts a
  partial padding object `{top,left,…}`).
- **Extras by component:** `fallback-sides` (alternative sides on collision; Popover/Select/Sub
  contents), `loop` (Dropdown content default `false`; Menubar content `true`; Tabs list `true`),
  `hide-when-detached` (Popover/Select/Tooltip, false), `sticky: partial|always` (Popover/Select),
  `match-anchor-width` (Popover/Select — content width = anchor width),
  `update-position-strategy: optimized` (Popover/Select; `always` updates every frame — use sparingly),
  `close-autofocus`/`open-autofocus` (default `true` where listed).
- **Arrow** parts (`sc-*-arrow`) must be rendered inside their Content; they receive side classes
  (`bottom|top|left|right`) for pointing direction.

## 6. Transition classes & events (styling lifecycle)

Core classes on overlay **Content**: `open`, `open-transition` (during opening),
`closing` (closing in progress; use for asymmetric open/close motion), `close-transition`
(during closing). On **Backdrop**: `open`, `open-transition`, `close-transition` — **no `closing`**.
Positioned contents additionally get side classes `bottom|top|left|right` and transition variants
`{side}-in` / `{side}-out`. Menus items/buttons get state classes (`checked`, `disabled`, `pressed`,
`open` on sub-triggers, …) — see §9.

Events (Content parts): `onOpenTransitionEnd`, `onCloseTransitionEnd`, `onClickOutside`,
`onEscapeKeydown` (exact set varies; Collapsible uses `onExpandTransitionEnd`/
`onOpenTransitionEnd`, Popover adds `onOpenAutofocus`/`onCloseAutofocus` instead of transition-end
style names — check the page). The docs do **not** document an internal `transitionend`-unmount
mechanism; hook your CSS transitions to the classes above and use the transition-end events if
you must react.

Example pattern (project styling, not a Spark Core-prescribed recipe):

```css
/* on sc-*-content */  opacity: 0; translate: 0 8px;
&.open { opacity: 1; translate: 0 0; }
&.open-transition  { transition: opacity 300ms ease-out, translate 300ms ease-out; }
&.close-transition { transition: opacity 200ms ease-in,  translate 200ms ease-in; }
```

## 7. Scroll areas

When content can exceed the viewport, put it in the component's scroll-area part instead of
scrolling the Content root: `sc-dialog-scroll-area`, `sc-bottom-sheet-scroll-area`,
`sc-dropdown-scroll-area` (**added in v1.5.0**), `sc-popover-scroll-area` (also forwards `role`),
`sc-select-scroll-area`. Docs wording (Dialog/Dropdown/Popover/Select): *"allows scrolling in X,
which is in modal mode; all scrolling outside this container will be prevented."* Architecture
diagrams phrase it as: content directly in Content if you don't need scroll, in the scroll-area
if you do. Alert Dialog has no scroll-area part. (Swipe-vs-scroll interaction is Bottom Sheet /
Swipe Handler territory — see §10; the docs don't document a `scrollTop = 0` rule.)

## 8. Accessibility IDs for overlay content

Dialog, Alert Dialog and Bottom Sheet **Content** accept `aria-labelled-by` and
`aria-described-by` (strings) so screen readers associate the overlay with its title/description;
Dialog Content also accepts `role` (default `dialog`, since v1.4.3). Spark Core provides no
Title/Description child components — supplying matching `id`s on your own heading/text elements
(typically generated with the `uuid` formula, §10) is the documented mechanism. Any
`so-dialog-title`-style context plumbing is a wrapper pattern (Appendix A).

## 9. Component index — all 25 primitives (v1.5.0)

Docs: <https://sparkcoredocs.nordcraft.site/docs/<slug>>. "Root attrs" lists only the
decision-relevant ones; always confirm the full table on the component page before wiring.

### Overlays & floating content

- **Dialog** (`/dialog`) — `root(default slot) › trigger(sc-button) + portal › backdrop + content › [scroll-area] , close(sc-button)`.
  Root: `default-open=false`, `modal=true`, `open` + `onOpenChange`. Content: `aria-*`, `role=dialog`,
  `open/close-autofocus=true`; events `onClickOutside/onEscapeKeydown/onOpenTransitionEnd/onCloseTransitionEnd`.
  Focus trapped when modal; Esc closes.
- **Alert Dialog** (`/alert-dialog`) — like Dialog but no `modal`/`role`/scroll-area documented;
  focus always trapped; Esc closes (per docs). Root: `default-open`, `open`, `onOpenChange`.
- **Bottom Sheet** (`/bottom-sheet`) — Dialog-shaped anatomy; mobile slide-up. Content adds
  `disable-swipe=false`, `aria-*`, autofocus attrs. Root pair per §4 note ². Swipe dismissal via
  internal swipe handling (see Swipe Handler utility for the standalone version).
- **Popover** (`/popover`) — `root › trigger(sc-button) + anchor (optional positioning ref) + portal › backdrop + content › arrow, close(sc-button), scroll-area`.
  Root: `anchor-id` (override, since 1.4.5), `default-open=false`, **`modal=false`** (opposite of Dialog),
  `open`. Trigger: `trigger-keys`, events `onClick`, `onKeydown`. Portal default `position: absolute`.
  ⚠ Since **v1.4.6 the trigger closes the popover when it's already open** — don't assume Dialog toggle semantics.
  Content: full positioning family (§5), `match-anchor-width`, `hide-when-detached`, autofocus events.
- **Tooltip** (`/tooltip`) — `root › trigger (any element) + portal › content › arrow`. Root:
  `delay-duration=700`, `disable-hoverable-content=false`, `disabled=false` (since 1.3.1), `open` only
  (no `default-open` documented). Opens on hover/focus/long-press; portal default `absolute`.
  Content: positioning family, side classes. Focus trigger → opens; leaving trigger → closes.
- **Toast** (`/toast`) — different shape: `sc-toast-provider (slot) › sc-toast-portal › sc-toast-region › sc-toast-content › sc-toast-close(sc-button)`.
  Provider attrs: `duration=4000` (per-toast overridable), `swipe-directions=[right]`. Region:
  `aria-label/labelled-by`, `hotkey-code=F8` (focus first toast), `spacing=0`.
  Trigger from anywhere via provider context **`showToast`** — params `title`, `message`,
  `color` (enum, default `neutral`), `role` (enum, default `status`; `alert` interrupts),
  `data` (arbitrary object, since 1.4.3). `sc-toast-data` context exposes
  `color/data/message/role/title` to content. Content classes: `open/open-transition/closing/close-transition`,
  `success|warning|critical`, `swipe-out-{top,bottom,left,right}`. Pauses on hover/focus/touch.

### Menus (shared item anatomy; prefixes differ)

Common parts per family (`sc-dropdown-*`, `sc-context-menu-*`, `sc-menubar-*`):
`item` (`disabled`, `text-value` for typeahead, `onSelect`), `link-item` (adds `href`, `download`,
`rel=noopener noreferrer`, `target=_blank`, `prerender`), `checkbox` (`checked`, `onCheckedChange`,
classes `checked/indeterminate/disabled`; indicator with `default` + `indeterminate` slots),
`radio-group` (`value`+`onValueChange`) › `radio-group-item` (`value`, `onSelect`, class `checked`) ›
indicator, `sub` (`default-open/open`, `onOpenChange`) › `sub-trigger` (must contain the family's
*item*) + `sub-portal` + `sub-content` (positioning family), `arrow`. Typeahead supported.
⚠ The v1.5.0 Dropdown architecture lists **no `sc-dropdown-group` / `sc-dropdown-separator`** —
don't emit them from docs alone; separators inside menus, if used, must be verified in the editor
(standalone `sc-separator-root` exists, §Display).

- **Dropdown** (`/dropdown`) — ARIA menu button. Root: `default-open=false`, `direction=ltr`, `modal=true`, `open`.
  Portal `position` default `fixed`. Content `loop=false`. Adds `sc-dropdown-scroll-area` (v1.5.0).
- **Context Menu** (`/context-menu`) — right-click / long-press at pointer. Root: `direction`, `modal=true`
  (no open/default-open attrs documented). Trigger: `disabled` only. Portal default `position: fixed`.
  Content has **no `align/side`** (positioned at pointer; only `align-offset`, collision, `loop=false`);
  classes only `left/right (+-in/-out)` — no top/bottom.
- **Menubar** (`/menubar`) — persistent desktop menu bar. Root: `default-value/value: boolean`, `direction`,
  `loop=false`. Extra level: `sc-menubar-menu` (`value` string = open menu id) › trigger(sc-button) +
  portal › content (`loop=true`). Sub-parts as above.

### Selection & form controls

- **Select** (`/select`) — listbox. `root › trigger(sc-button + sc-select-icon.open) + portal › backdrop + content › arrow, [scroll-area], item › item-indicator + item-text`.
  Root: `default-open=false`, `default-value`, `direction`, `disabled`, `name`, `open=false`, `required`,
  `type=single|multiple` (multi since 1.2.0), `value`. Events `onOpenChange/onValueChange/onFocusChange` (1.4.2).
  Item: `disabled/id/text-value/value`, `onSelect`. Hidden form element is **not focusable** (fixed 1.2.8).
- **Checkbox** (`/checkbox`) — `root › content › indicator (slots: default=checked, indeterminate)`.
  Root: `checked`, `default-checked=false`, `disabled`, `name`, `required`, `tabindex=0`, `value="on"`,
  aria-labels; `onCheckedChange`. Content/indicator classes `checked`, `indeterminate`. Space toggles.
- **Radio Group** (`/radio-group`) — `root › item-wrapper(required) › item › indicator`.
  Root: `default-value/value`, `direction`, `disabled`, `loop=true`, `name`, `orientation=vertical`, `required`;
  `onValueChange`. Item-wrapper carries `value`, `disabled`, aria-labels. Arrows move **and check**.
- **Switch** (`/switch`) — `root › content › thumb`. Root: `checked` (+`onCheckedChange`), `disabled`, `name`,
  `required`, `tabindex=0`, `value="on"`, aria-labels. ⚠ No `default-checked` in docs — verify before using.
  Classes `checked/disabled` on content & thumb. Space/Enter toggle.
- **Slider** (`/slider`) — `root › track › range` + one `thumb-wrapper › thumb` **per thumb**.
  Root: `default-value/value: number[]`, `min-value=0`, `max-value=100`, `step=1`, `min-step-between-thumbs=0`,
  `orientation`, `direction`, `inverted`, `disabled`, `name`, `thumbs-inside-track=true`;
  `onValueChange` + `onValueCommit` (final value). Arrows step; PgUp/PgDn & Shift+arrows = larger step; Home/End = min/max.
- **Toggle** (`/toggle`) — single `sc-toggle` button. `pressed`/`default-pressed=false` + `onPressedChange`;
  classes `pressed`, `disabled`.
- **Toggle Group** (`/toggle-group`) — `root › item(value)`. Root: `type=single|multiple`, `value/default-value: string[]`,
  `orientation`, `direction`, `loop=true`, `roving-focus=true`, `disabled`; `onValueChange`. Item classes `pressed/disabled`.

### Disclosure & navigation

- **Accordion** (`/accordion`) — `root › item › trigger(sc-button+icon) + content-wrapper › content`.
  Root: `type=single|multiple` (default `single`), `collapsible=false` (single only: click active item to close),
  `value/default-value: string[]`, `orientation=vertical`, `direction`, `disabled`; `onValueChange`.
  Icon & content-wrapper get `.open`. (Icon added v1.4.0.)
- **Collapsible** (`/collapsible`) — accordion-of-one. Root: `default-open=false`, `open`, `disabled`;
  events `onOpenChange/onOpenTransitionEnd/onExpandTransitionEnd`. Same trigger/icon/content-wrapper anatomy.
- **Tabs** (`/tabs`) — `root › list › trigger(sc-button, value)… + indicator(optional, auto-positions/sizes)`, `content(value)…`.
  Root: `value/default-value`, `direction=ltr`, `manual-mode=false` (false = activate on focus; true = only on click/Enter/Space),
  `orientation=horizontal`; `onValueChange`. List: `loop=true`, aria-labels. Trigger: `disabled`, `value`.
  Content shown when its `value` matches active tab. ⚠ v1.4.5 fixed double `onValueChange` per click.
- **Toolbar** (`/toolbar`) — single `sc-toolbar` container for toggle groups/separators/buttons/links.
  Attrs: `orientation`, `direction`, `loop=true`, aria-labels. Roving arrow-key focus; Tab enters at first control.

### Display & primitives

- **Avatar** (`/avatar`) — `root › image + fallback`. Image: `src`, `alt`, `cross-origin`, `referrer-policy`;
  event `onLoadingStatusChange`; renders only once loaded (by default). Fallback: `render-delay=0` (ms, anti-flash).
- **Progress Bar** (`/progress-bar`) — `root › indicator` (auto-sizes from `value`/`max-value`).
  Root: `value`, `max-value`, `aria-label`, `aria-valuetext`. No controlled/uncontrolled pair — it's presentational.
- **Separator** (`/separator`) — single `sc-separator-root`: `orientation=horizontal`, `decorative=false`
  (decorative=true removes it from the accessibility tree). Class `orientation-vertical`.
- **Button** (`/button`) — see §2. Standalone `sc-button` is also a valid plain button with
  `type=submit|reset` support for forms and `onClick` on Enter/Space.

## 10. Utilities, action, formula

- **Provider** — §3.
- **Roving Focus** (`sc-roving-focus`, non-visual): attrs `element-id` (**required** — container to
  attach listeners), `focus-selector` (CSS selector for focusables), `direction=ltr`, `orientation=horizontal`,
  `loop=true`, `disabled=false`, `single-tabfocus=false` (only one Tab stop; rest via arrows);
  event `onFocusElement`. Use for custom groups (menus/toolbars) needing arrow-key roving.
- **Swipe Handler** (`sc-swipe-handler`, non-visual): attrs `container-id` (**required**),
  `directions=[bottom]`, `disabled=false`, `dismiss-factor=0.5` (fraction of size needed),
  `dismiss-speed=1` (px/ms velocity alternative); events `onSwipeOut` (dismissed), `onSnapBack` (returned).
  Bottom Sheet's swipe uses this machinery internally; reach for the utility directly for drawers/sheets.
- **Visually Hidden** (`sc-visually-hidden`): hides slotted content visually, keeps it in the
  accessibility tree — use instead of `aria-label` for long/complex descriptions.
- **Version** (`sc-version`): displays the installed package version (workaround for no native
  package versioning). Use to verify deployments.
- **Action `addListener`**: attaches a JS listener — args `element`, `listener` (e.g. `"touchstart"`);
  event `onTrigger`. This is the *documented* escape hatch for events Spark Core doesn't expose.
- **Formula `uuid`**: nanoid-style **20-digit** unique ID. Canonical use: generate ids for
  `aria-labelled-by`/`aria-described-by` targets (§8). For more control the docs point to the nanoid package.

## 11. Keyboard behaviour (summary — per-component tables in docs govern)

Spark Core implements the full WAI-ARIA pattern per component: triggers toggle with Enter/Space;
menus/selects/tabs/accordion/toolbars use arrows (+Home/End, typeahead in menus/selects);
`loop` attributes control wrap-around; Esc closes overlays and returns focus; modal Dialog/
Alert Dialog trap Tab. Direction (`ltr/rtl`) flips horizontal arrows where documented.
Never re-implement keyboard handling on top of a primitive — if keys misbehave, check the
component's documented table and your `loop`/`orientation`/`direction`/`manual-mode` attrs first.

## 12. Version traps (from the official changelog — check before assuming)

- **1.5.0:** Dialog modal pointerdown fix; `sc-dropdown-scroll-area` added.
- **1.4.6:** Popover trigger now **closes** an open popover (behaviour change).
- **1.4.5:** Tabs `onValueChange` fired twice per click (fixed); Popover `anchor-id` added.
- **1.4.4:** Dialog could leave body scroll locked after unrender (fixed); Context Menu `onOpenChange`
  fix + link item added.
- **1.4.3:** Toast `showToast` gains arbitrary `data`; Dialog content gains `role` attribute.
- **1.4.2:** Select gains `onFocusChange`.
- **1.2.0:** Select multi-select (`type: multiple`) — remember `values` payload key.
- **1.1.0:** Toast provider introduced. **1.0.0:** initial release, 25+ primitives.
- Recurring themes to sanity-check when debugging: scroll-lock left on after unmount (1.2.5/1.2.8/1.4.4),
  click-outside misfires in nested portals (1.2.3–1.2.4), hidden select-in-dialog Esc propagation (1.2.1).

## 13. Common mistakes (docs-derived)

1. Putting a raw `<button>` (or a non-`sc-button` component) in a trigger slot that requires `sc-button` (§2) — and conversely forcing `sc-button` into Tooltip/Context-Menu/sub-triggers.
2. Assuming every portal is top-layer: Popover/Select/Tooltip default `absolute` (§5).
3. Assuming uniform controlled pairs: Tooltip has no documented `default-open`; Switch has no documented
   `default-checked`; Accordion/Toggle Group/Slider values are arrays (§4).
4. Styling `.closing` on Backdrop (doesn't exist there), or ignoring `{side}-in/-out` classes on positioned content (§6).
5. Scrolling the overlay Content root instead of its scroll-area part; or expecting a scroll-area in Alert Dialog (§7).
6. Forgetting `sc-provider` at the app root, or registering modals without unique ids (§3).
7. Inventing parts the docs don't list for that version (e.g. `sc-dropdown-group/separator`) or payload keys
   (`Event.isOpen` etc. are **undocumented** — verify in the editor).
8. Reaching for Radix-React habits: `data-state`, `asChild`, `forceMount`, render-props — none exist here;
   state is exposed as classes + `on*Change` events + slots.
9. Manual-mode confusion in Tabs: `manual-mode=true` means focus ≠ activation (§9 Tabs).
10. Treating project wrapper components/IDs as Spark Core API (Appendix A).

## 14. Build checklist (per component instance)

1. [ ] `sc-provider` wraps the app (§3); modals register/unregister correctly if custom-managed.
2. [ ] Correct parts assembled, in documented nesting/order; scroll-area used iff content scrolls (§7, §9).
3. [ ] Trigger slot contains `sc-button` **where required** (§2); sub-triggers contain menu items.
4. [ ] Controlled **or** uncontrolled — the documented pair for this component (§4) — not both/neither by habit.
5. [ ] Portal `position` chosen intentionally for popover-like components (§5); positioning attrs set with correct defaults in mind.
6. [ ] Styles hooked to documented classes (§6); aria label/description ids wired for Dialog-family (§8).
7. [ ] Keyboard behaviour spot-checked against the component's docs table (§11).
8. [ ] Nothing in the tree relies on undocumented parts/payloads — verified in editor if unsure (§0, §13.7).

---

## Appendix A — Rubies wrapper conventions (PROJECT-SPECIFIC, not Spark Core)

> Everything in this appendix comes from the Rubies projects (`rubiessparkonesample`,
> `rubiesv3coreradixengine`), **not** from Spark Core docs. It is a legitimate wrapper
> architecture — the official Guides do recommend wrapping primitives — but do not present
> it as Spark Core behaviour, and do not copy its per-file short IDs into other projects.

- **3-tier hierarchy:** Tier 1 `sc-*` primitives → Tier 2 button bridge → Tier 3 `so-*` compounds
  (`so-dialog`, `so-bottom-sheet`, `so-tabs`, `so-dropdown`, …) that own trigger slots, portals,
  backdrops and content slots so feature pages never touch raw primitives.
- **Rubies buttons** root on `sc-button` so they work inside any Spark Core trigger/close slot;
  standalone Rubies buttons may still need it inside trigger slots (§2 exceptions still apply).
- **UUID accessibility context:** `so-dialog-content` / `so-bottom-sheet-content` generate
  `titleId`/`descriptionId` with the `uuid` formula, expose them to descendant title/description
  wrappers, and bind them to `aria-labelled-by`/`aria-described-by` on the primitive (§8 mechanism).
  Use *your file's own* exposed formula names — never transplant IDs like `ZA3oS6`/`yQS7q6`.
- **Wrapper state sync:** wrappers that own internal open/value state sync from attributes in
  `@lifecycle onLoad` / `onAttributeChange` (guard omitted attributes — in Nordcraft an omitted
  attribute arrives as `null`). See §4 wrapper warning on double-control.
- **Naming:** Rubies wraps `sc-provider` in its own `components/app-provider`. The requirement is
  only that `sc-provider` wraps the app (§3).
- **Do not resurrect:** mechanisms with no doc or editor evidence (e.g. calling `fhkO9x(id)` from a
  button's `onLoad` to register with `sc-trigger-button-context`) — if a Rubies-internal package
  build genuinely requires such a handshake, document it from that package's source, in this
  appendix, with the file/class it was verified in. Until then, the documented contract is §2.

## Appendix B — Doc map

Overview `/` · Guides `/docs/guides` (install, getting started, animations, controlled vs
uncontrolled, wrapping) · Changelog `/docs/changelog` · Components `/docs/<slug>` for each of the
25 in §9 · Utilities `/docs/provider`, `/docs/roving-focus`, `/docs/swipe-handler`,
`/docs/version`, `/docs/visually-hidden` · Action `/docs/add-listener` · Formula `/docs/uuid`.
Live editor (docs project): <https://editor.nordcraft.com/projects/sparkcoredocs/branches/main>.
