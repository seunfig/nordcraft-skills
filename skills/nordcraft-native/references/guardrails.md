> Extracted from baseline `skills/nordcraft-design-system/SKILL.md`. Note: Guardrail 4 (MingCute `components/Icon`) is a baseline-project convention — apply only when the approved profile selects that icon strategy. LINE-specific material was moved to `examples/line/`.

## 2. Twelve Non-Negotiable Nordcraft `.nc` Engine & Visual Guardrails

Every static validation error or runtime visual bug in Nordcraft traces back to violating one of these twelve guardrails:

### Guardrail 1: Dynamic CSS Requires `@property` at the Root of `css { }`
In Nordcraft `.nc` DSL, CSS property values are static. Referencing a formula (`Formulas.sizePx`), attribute (`Attributes.width`), or an undeclared `--custom-var` directly in CSS silently fails and collapses the element to `0px`.
- **Always declare `@property` at the top of `css { }`** with an explicit `syntax` (`"<length>"`, `"<percentage>"`, `"<color>"`, `"<angle>"`, `"<time>"`, or `"*"`):
```nc
@ formulas
sizePx = (Attributes.size == "xs") ? "32px" : (Attributes.size == "s") ? "42px" : (Attributes.size == "m") ? "50px" : "60px"

@ nodes
root = {
  tag = div
  css {
    @property --avatar-size {
      syntax: "<length>";
      formula: Formulas.sizePx;
    }
    width: var(--avatar-size);
    height: var(--avatar-size);
  }
}
```
- If the formula returns a **number** (e.g., `progress * 100`), add `unit: "%";` (or `unit: "px";`) inside `@property`.

### Guardrail 2: No Child/Descendant Selectors — Use CSS Variable Cascade
Nordcraft CSS **forbids** descendant/child selectors (`&:hover .tip { opacity: 1 }` or `&.is-active svg` is a validation error).
- **Solution**: Define a CSS custom property on the parent node, mutate it inside the parent's `&:hover` / `&:active` / `&.is-active` block, and consume `var(--prop, fallback)` inside the child node's own `css { }`:
```nc
root = {
  tag = span
  children = [triggerSlot, tip]
  css {
    position: relative;
    --tip-opacity: 0;
    --tip-pointer: none;
    &:hover {
      --tip-opacity: 1;
      --tip-pointer: auto;
    }
  }
}

tip = {
  tag = span
  children = [tipText]
  css {
    opacity: var(--tip-opacity, 0);
    pointer-events: var(--tip-pointer, none);
    transition: opacity 120ms ease;
  }
}
```

### Guardrail 3: Attribute ↔ Internal-variable sync (`@ lifecycle`) — only when the component owns the value
When an interactive component (`Checkbox`, `Radio`, `Switch`, `Accordion`, `BottomSheet`, `Popup`, `FloatingActionButton`) declares both an external `@ attributes` prop (`checked`, `selected`, `on`, `open`, `expanded`) and internal `@ variables` state (`isChecked`, `isSelected`, `isOn`, `isOpen`, `isExpanded`), decide the owner first (`skills/component-concept-analysis/references/state-ownership.md`):
- **Component-owned / uncontrolled API** (the attribute is an initial value or the component is the documented owner): initialise/sync the variable in `@ lifecycle` so attribute test values and initial parent input work immediately:
```nc
@ attributes
checked: boolean = false
disabled: boolean = false

@ variables
isChecked: boolean = false

@ lifecycle
onLoad {
  isChecked = Attributes.checked
}
onAttributeChange {
  isChecked = Attributes.checked
}
```
- **Parent-controlled API** (the attribute is a controlled prop): render `Attributes.*` directly and emit proposed changes through events; do **not** mirror the controlled prop into a variable in `onLoad`/`onAttributeChange` (that double-controls the value and fights the parent). Record the owner model in the extraction sheet.
- **Never** leave debug text nodes (e.g., `debugText = { content = Variables.isChecked }`) in `root.children`.

### Guardrail 4: Strict MingCute Vector Icon Usage (`components/Icon`)
Never use raw emojis (`💰`, `✅`, `❌`) or raw unicode arrow characters (`→`, `‹`) inside interactive controls, buttons, or transaction status indicators.
- **Always instantiate `components/Icon`** with valid MingCute identifier props:
  `tag = components/Icon; attr { name = "check-fill"; size = 16; color = "var(--color--brand)"; }`
- **Assistive Text**: Pair all standalone icon buttons with aria labels or title text to preserve accessibility.

### Guardrail 5: Every Child Node Must Be Listed in `children = [...]`
Creating a node definition under `@ nodes` (such as `fill = { tag = div ... }` in a `Slider` or `arrow = { tag = span ... }` in a `Tooltip`) does **nothing** unless its reference is included in its parent's `children = [track, fill, thumb]` array.

### Guardrail 5: `ListItem` in Nodes vs. `Args` in Formulas
- Inside `@ nodes` with `for = items`: Always read the current item as `ListItem.Item` and index as `ListItem.Index` (and `ListItem.Parent.Item` in nested loops). Add `repeatKey = ListItem.Item.id` next to `for`.
- Inside `@ formulas` callbacks (`@toddle/map`, `@toddle/filter`, `@toddle/find`, `@toddle/some`, `@toddle/every`): Always read `Args.item` and `Args.index` (and `Args["@toddle.parent"].paramName` when nested).

### Guardrail 6: Explicit Section Order & Clean Removals
- **Component Section Order**: `@ meta` $\to$ `@ attributes` (or `@ head` on pages) $\to$ `@ events` (or `@ route` on pages) $\to$ `@ variables` $\to$ `@ apis` $\to$ `@ formulas` $\to$ `@ workflows` $\to$ `@ contexts` $\to$ `@ lifecycle` $\to$ `@ nodes`.
- **Removals**: Put `- itemName` at the top of a section before upserts. Never put `-` inside braced workflow/lifecycle bodies (replace the whole workflow/hook instead).

### Guardrail 7: Omitted Component Attributes Evaluate to `null` at Runtime (`(null != "")` is `true`!)
When a parent page or component instantiates a child component and omits an optional attribute (e.g., `subtitle`, `description`, `error`, `image`, `avatar-src`, `min`, `max`), Nordcraft passes **`null`** at runtime rather than the `@ attributes` default string.
- **The Trap**: Writing `if = (Attributes.subtitle != "")` or `if = (Attributes.image != "")` evaluates to **`true`** when the attribute is `null` (`null != ""` is `true`), rendering `"undefined"` text nodes, broken `<img>` tags, or `NaN%` math (`Number(null)` = `0`).
- **The Fix**:
  1. Always check **both** `!= ""` and `!= null` in visibility formulas:
     ```nc
     @ formulas
     hasImage = ((Attributes.image != "") && (Attributes.image != null))
     hasError = ((Attributes.error != "") && (Attributes.error != null))
     ```
  2. Always wrap attribute reads in `@toddle/defaultTo(0=Attributes.prop, 1="fallback")` inside text `content`, `@ lifecycle`, and numeric formulas:
     ```nc
     titleText = { content = @toddle/defaultTo(0=Attributes.title, 1="Title") }
     minNum = Number(value=@toddle/defaultTo(0=Attributes.min, 1="0"))
     maxNum = Number(value=@toddle/defaultTo(0=Attributes.max, 1="100"))
     ```

### Guardrail 8: No Compound Class Selectors (`&.a.b`) in `.nc` CSS
Nordcraft `.nc` CSS validates every `&.className` against keys declared in `attr { class { ... } }`. Writing `&.is-box.is-active` triggers `ERROR: Unknown classname is-box.is-active`.
- **Solution**: Declare a single combined class key in `attr.class` and style that single class:
```nc
attr {
  class {
    "is-active" = (Variables.activeTab == "1")
    "is-box" = (Attributes.variant == "box")
    "is-box-active" = ((Variables.activeTab == "1") && (Attributes.variant == "box"))
  }
}
css {
  &.is-box-active {
    background: var(--color--surface-raised);
    box-shadow: var(--shadow--100);
  }
}
```

### Guardrail 9: Event Triggers Take Positional Payloads Only
Inside `@click` or workflow bodies, calling `Events.onChange(tab="1")` causes a parse error (`Unexpected "=" in a workflow body`).
- **Solution**: Pass a single unnamed positional expression: `Events.onChange("1")` or `Events.onChange(Variables.count)`.

### Guardrail 10: Flex-Safe `full-width` Buttons (`min-width: 0px`)
When a button component (`BoxButton`, `Button`) uses `@property --btn-min-w` for canonical minimum widths (`168px`, `94px`, etc.), never set `btnMinWidth = "100%"` when `Attributes["full-width"]` is `true`—doing so causes two side-by-side buttons inside a `288px` `Popup` flex row to each demand `100%` width and overflow the dialog.
- **Solution**: Set `btnMinWidth = (Attributes["full-width"]) ? "0px" : ...` and style `&.w-full { width: 100%; flex: 1; }`.

### Guardrail 11: Self-Documenting Typography & Token Specimen Components (`DocTypeRow`, `DocTokenTile`, `DocShadowCard`)
- **Never override instance CSS variables with unguarded `@property`**: If `DocTypeRow` uses `@property --sample-size { formula: Formulas.sizeVal }`, always pass `size`, `leading`, and `weight` via `attr { }` on every instance (backed by `@toddle/defaultTo` in `@ formulas`).
- **Every Typography Row Must Reflect Its Token**: Display the **Token Badge** (e.g., `--text--3xl · ldsg-title-display-b`), the **Computed Spec** (`40px / 48px · w700`), and a **role-specific live specimen** (`Display Hero`, `Heading 1`, `Heading 2`, `Subheading`, `Body Regular`, `Body Semibold`, `Helper`, `Caption & Tag`) rendered at those exact dimensions.
- **Bind `DocTokenTile` and `DocShadowCard` to Theme Variables via Classes**: Instead of referencing undeclared CSS variables (`var(--swatch)` / `var(--elevation)`) which trigger `Unknown CSS variable` warnings in `files_validate`, bind swatch backgrounds and elevation shadows to real `themes/Default` variables via `attr.class`.

### Guardrail 12: Nordcraft MCP Tool Calling Signatures
- **`files_glob`**: Use `branchName: string` (never `branch`).
- **`files_read`**: Use `path: string[]` where `path` is an array of segments (e.g. `path: ["components", "Sheet"]` or `path: ["themes", "Default"]`). Passing a plain string `"components/Sheet"` or `paths: [...]` triggers an argument schema error.
- **`files_edit`**: Wrap all content in XML semantic tags (`<component>`, `<page>`, `<theme>`, `<formula>`, `<action>`) with `path` and `message` attributes. Never pass JSON.

---

