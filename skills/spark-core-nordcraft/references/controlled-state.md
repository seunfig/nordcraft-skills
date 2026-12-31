> Extracted verbatim from `skills/spark-core-nordcraft/SKILL.md §` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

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

Wrapper warning: choose the owner per committed value — the reconciled model is
`skills/component-concept-analysis/references/state-ownership.md`. A parent-controlled attribute
passes straight through to the `sc-*` root and its change event is handled; do not mirror it into
a wrapper variable. If the wrapper is deliberately the documented owner (component-owned /
uncontrolled public API), it controls the primitive or gives it its default once from that single
wrapper value (guard omitted attributes — `null` at runtime); never let both the attribute and a
local copy claim the same value.

