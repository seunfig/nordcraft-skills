# React Aria → Spark Core / Native Mapping Checklist

HeroUI behaviour contracts come from React Aria. Spark Core implements WAI-ARIA patterns in Nordcraft — often the same observable behaviour, never assume identical props/events. For each component, work this list from source and record outcomes in the extraction sheet:

## Interaction semantics
- Press vs click: React Aria `onPress` (pointer+keyboard activation) vs Spark `onClick` (sc-button Enter/Space). Note touch/pointer-cancel behaviour differences.
- Pending vs disabled: `isPending` (focus kept, aria-busy, pointer events off) is a distinct state from `isDisabled` — map to wrapper variables + aria attributes, not native `disabled` alone. (affectUI Button shares this pattern; HeroUI names it `isPending`.)
- Focus-visible detection: React Aria's `data-focus-visible` modality vs CSS `:focus-visible` — place rings on the actual focusable node; verify keyboard-only visibility live.
- Expanded-trigger pressed state: React Aria keeps `data-pressed` on open overlay triggers; suppress press transforms via `aria-expanded`/`trigger-open` (see Button pattern).

## State and selection
- Controlled pairs are per-component in Spark (see `spark-core-nordcraft` §4) — map React Aria `value/defaultValue`, `isSelected/defaultSelected`, `isOpen/defaultOpen`, `isPressed/defaultPressed` onto the documented Spark pair, never a uniform pattern.
- Selection keys vs values: React Aria collections use keys; Spark triggers/contents use `value` strings. Record the key↔value mapping explicitly for ListBox/Select/Tabs/Radio/Tree.
- Collection behaviour (roving tabindex, typeahead, looping) — Spark provides it for menus/listboxes/tabs/toolbars; verify loop defaults per primitive instead of assuming React Aria defaults.

## Forms
- Form integration: React Aria field patterns (label/description/error wiring, `aria-describedby`, invalid state) vs Spark props — some primitives reject DOM aria attributes (their prop schema is narrower; verified example: `aria-describedby` rejected on `sc-checkbox-root`). Document accessibility trade-offs instead of forcing props.
- Native fallbacks: text fields/date/time/color fields have no Spark primitive — native element compositions with `label[for]`/`id` agreement, verified live.

## Overlays
- Positioning: React Aria/CSS anchor positioning vs Spark portal `position` (absolute default for Popover/Select/Tooltip; fixed for Dropdown) + collision attrs. Verify flipping/sticky behaviour per primitive in docs+package.
- Focus restoration and trapping: Spark Dialog/Alert Dialog trap when modal; Popover returns focus to trigger/anchor. Verify Escape/outside-click semantics per primitive (Popover trigger *closes* when open since Spark v1.4.6; Dialog toggles).

## Gaps to document, not paper over
- i18n/RTL: React Aria direction handling vs Spark `direction` props (present on many primitives, absent on others) — record per component.
- Touch/long-press: Spark Swipe Handler / long-press helpers vs React Aria pointer handlers — verify, don't assume.
- Animation: React Aria has no motion system; HeroUI CSS transitions are the recipe (see verified patterns). Spark transition classes are the Nordcraft surface.

Output of this checklist per component: mapping decision (Spark/native/custom), controlled pair, event translation table (HeroUI callback → Spark/DOM event → Nordcraft consumer payload), and an explicit gap list. Unverified payload shapes stay flagged as live checks.
