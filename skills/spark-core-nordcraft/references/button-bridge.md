> Extracted verbatim from `skills/spark-core-nordcraft/SKILL.md §` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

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

