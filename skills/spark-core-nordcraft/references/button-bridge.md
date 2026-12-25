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


## Official alternative — native button consuming trigger context (verified in production code)

Evidence: Nordcraft Documentation project (`button-base`), static analysis
2026-12-25 — see `examples/official-docs/study-2026-12-25.md`. Production use;
live behaviour in *your* project/package pin still requires verification.

Instead of embedding `sc-button`, a native `<button>` root can **consume** the
trigger context that Spark trigger wrappers expose:

- Subscribe to `sparkcore/sc-trigger-button-context` (and
  `sparkcore/sc-close-button-context` for close buttons) in the component's
  context subscriptions; read values by path, e.g.
  `Contexts.sparkcore/sc-trigger-button-context/<key>`.
- Official usage: `dir` from context; `role` switched by a context condition
  with fallback to the component's own `role` attribute; `type` defaults to
  `button` when trigger context is present.
- **When this wins:** custom button anatomy/host styling that must reach the
  real element, while still participating in Spark trigger/close behaviour.
- **Costs/risks:** context keys are install-specific random IDs — copy them
  from the installed trigger components in the target project, never transplant
  between projects or files, and re-verify after any package update. Default
  `sc-button` embedding remains the simpler contract where its styling surface
  suffices (see `references/primitives/button.md`).
