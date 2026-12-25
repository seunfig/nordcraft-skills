> Extracted verbatim from `skills/spark-core-nordcraft/SKILL.md §` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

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

