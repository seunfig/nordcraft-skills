---
name: nordcraft-design-system
description: >-
  End-to-end architecture, rules, and component templates for building, auditing, and
  maintaining canonical Design Systems (such as LINE Design System LDSM/LDSG, HeroUI, or AlignUI)
  inside Nordcraft using both the Nordcraft MCP Server (.nc Diff DSL) and Nordcraft Clipboard JSON.
  Use this skill whenever creating or editing design tokens, themes/Default, atomic/molecular UI
  components, overlays, or interactive documentation pages in Nordcraft.
---

# Nordcraft Design System Builder (`nordcraft-design-system`)

This skill unifies **three layers** so any AI agent can build 100% canonical, bug-free design systems in Nordcraft:
1. **Nordcraft MCP Server (`.nc` Diff DSL)** — Direct file reading, patching, and validation via `files_read`, `files_edit`, and `files_validate`.
2. **Nordcraft Clipboard Paste JSON** — Copy-pasteable JSON payloads (`{"type":"files"}`, `{"type":"nodes"}`, `{"type":"css-variables"}`) for the browser editor.
3. **1:1 Design System Blueprints** — Deterministic translation of token dictionaries (`lds-tokens.json`) and box-model specs (`component-specs.json`) into Nordcraft themes and components without guessing dimensions or states.

---

## 1. Mode Selection: Nordcraft MCP (`.nc` Diff DSL) vs. Clipboard JSON

> **CRITICAL ROUTING RULE**: Never mix up Nordcraft's two interfaces!

| Workflow Context | Required Format | Tools / Skill to Use |
| :--- | :--- | :--- |
| **Reading or editing a Nordcraft project via MCP (`files_read`, `files_edit`)** | **NC Diff DSL (`.nc`)** wrapped in semantic XML tags: `<theme>`, `<component>`, `<page>`, `<formula>`, `<action>`, or `<route>` with `path` and a 1-line `message`. | Use this skill (`nordcraft-design-system`) + Nordcraft MCP `skill-component`, `skill-theme`, `skill-formula`, `skill-action`. **Never pass JSON to `files_edit`.** |
| **Generating a snippet in chat for the user to `Cmd+V` into the Nordcraft UI** | **Nordcraft Clipboard JSON** (`{"type":"files","files":[...]}`, `{"type":"nodes",...}`, `{"type":"css-variables",...}`). | Use `nordcraft` (`skills/nordcraft/SKILL.md`). **Never output `.nc` text for clipboard copy-paste.** |

---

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

### Guardrail 3: Controlled + Uncontrolled State Sync (`@ lifecycle`)
When an interactive component (`Checkbox`, `Radio`, `Switch`, `Accordion`, `BottomSheet`, `Popup`, `FloatingActionButton`) declares both an external `@ attributes` prop (`checked`, `selected`, `on`, `open`, `expanded`) and internal `@ variables` state (`isChecked`, `isSelected`, `isOn`, `isOpen`, `isExpanded`):
- **Always synchronize them in `@ lifecycle`** so attribute test values and parent prop updates work immediately:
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

## 3. End-to-End Workflow for Building a Canonical Design System in Nordcraft

Follow this exact 4-step dependency order so every `tag = components/Name` and `var(--token)` validates cleanly on the first pass:

### Step 1: Query the Design System Blueprints First
Before writing any Nordcraft patch, query the design system's canonical token & box-model files. For **LINE Design System (`line-design-system`)**:
```bash
# List all 34 canonical component blueprints
python3 ~/.agents/skills/line-design-system/scripts/query_lds.py --blueprint list

# Inspect exact sizes, paddings, radii, and state colors for a component
python3 ~/.agents/skills/line-design-system/scripts/query_lds.py --blueprint boxButton
python3 ~/.agents/skills/line-design-system/scripts/query_lds.py --blueprint popup

# Compute LDSM HSV pressed state or LDSG opacity state for any hex color
python3 ~/.agents/skills/line-design-system/scripts/query_lds.py --hsv-state "#06C755"
```

### Step 2: Patch `themes/Default` First
All semantic colors, gray scales, spacing, radii, shadows, and typography sizes belong in `themes/Default` (`<theme path="themes/Default" message="...">`), with `Light` and `Dark` values declared in `@ theme`:
```nc
<theme path="themes/Default" message="Add canonical LDSM/LDSG color, radius, and shadow tokens">
@ meta
default: "Light"
defaultLight: "Light"
defaultDark: "Dark"

@ theme
--color--brand = {
  syntax { type = "primitive"; name = "color" }
  values { Light = "#06C755"; Dark = "#06C755" }
  inherits = true
  description = "LINE Brand Green (LDSM Green 300 / LDSG Lime 600)"
  initialValue = "#06C755"
}
--color--brand-pressed = {
  syntax { type = "primitive"; name = "color" }
  values { Light = "#05B34C"; Dark = "#05B34C" }
  inherits = true
  description = "LINE Brand Green pressed state"
  initialValue = "#05B34C"
}
--color--fg-primary = {
  syntax { type = "primitive"; name = "color" }
  values { Light = "#111111"; Dark = "#FFFFFF" }
  inherits = true
  description = "Primary ink (Gray 900)"
  initialValue = "#111111"
}
--color--fg-secondary = {
  syntax { type = "primitive"; name = "color" }
  values { Light = "#777777"; Dark = "#949494" }
  inherits = true
  description = "Secondary ink (Gray 600 / Gray 550)"
  initialValue = "#777777"
}
--color--fg-tertiary = {
  syntax { type = "primitive"; name = "color" }
  values { Light = "#949494"; Dark = "#777777" }
  inherits = true
  description = "Tertiary / sub-text (Gray 550)"
  initialValue = "#949494"
}
--color--fg-placeholder = {
  syntax { type = "primitive"; name = "color" }
  values { Light = "#C8C8C8"; Dark = "#616161" }
  inherits = true
  description = "Input placeholder / timestamp (Gray 500)"
  initialValue = "#C8C8C8"
}
--color--surface = {
  syntax { type = "primitive"; name = "color" }
  values { Light = "#F5F5F5"; Dark = "#1E1E1E" }
  inherits = true
  description = "Secondary container surface (Gray 150)"
  initialValue = "#F5F5F5"
}
--color--border = {
  syntax { type = "primitive"; name = "color" }
  values { Light = "#EFEFEF"; Dark = "#2A2A2A" }
  inherits = true
  description = "Standard hairline divider (Gray 200)"
  initialValue = "#EFEFEF"
}
--color--border-input = {
  syntax { type = "primitive"; name = "color" }
  values { Light = "#E8E8E8"; Dark = "#333333" }
  inherits = true
  description = "Input & outline button border (Gray 300)"
  initialValue = "#E8E8E8"
}
--color--disabled-bg = {
  syntax { type = "primitive"; name = "color" }
  values { Light = "#F5F5F5"; Dark = "#2A2A2A" }
  inherits = true
  description = "Disabled container background"
  initialValue = "#F5F5F5"
}
--color--disabled-fg = {
  syntax { type = "primitive"; name = "color" }
  values { Light = "#E4E4E4"; Dark = "#4A4A4A" }
  inherits = true
  description = "LDSG disabled gray (#E4E4E4)"
  initialValue = "#E4E4E4"
}
</theme>
```

### Step 3: Build Leaf Primitives Before Composite Components
Always create/patch in this order:
1. **Tier 1 (Leaf Atoms)**: `components/Icon` (Regular outline + Solid fill glyphs), `components/Badge` (`dot 5.5px`, `number 17px`, `new 18px`), `components/Tag` (`s 18px`, `m 20px`), `components/Checkmark`, `components/ProgressIndicator` (`linear 4px`, `circular 20/26/40/52px`).
2. **Tier 2 (Core Interactive Controls)**: `components/Avatar` (`24px–118px` + `30pt–95pt`), `components/BoxButton` (`xs 29px`, `sm 30px`, `md 36px`, `lg 43px`, `xl 48px`), `components/Button` (`ActionButton` `xs 28px`, `sm 32px`, `md 40px`, `lg 48px`, `xl 52px`, `rx: 3/5/7px`), `components/CapsuleButton` (`42px`), `components/IconButton` (`38px`), `components/TextButton` (`18px` icon), `components/FloatingActionButton` (`54px` circle / `40px` pill), `components/Checkbox` (`26px` circle / counter pill), `components/Radio` (`26px` outer / `12px` inner), `components/Switch` (`51×31px`), `components/Slider`, `components/Stepper` (`32px/46px`), `components/Chip` (`32px/36px`), `components/Input` (`44px`, `contained`/`outlined`/`underlined`), `components/SearchBar` (`36px`, `rx: 5px`).
3. **Tier 3 (Navigation, Lists & Content)**: `components/TopNavigation` (`44px/56px/50px`), `components/BottomNav` (`49px`, `#111111` active), `components/Tab` (`44px`), `components/SegmentedControl` (`32/36/44px`), `components/ListRow` (`48/62/72px`), `components/ListHeader`, `components/Banner` (`67px` H), `components/Card`, `components/FlexMessage` (`300px` W), `components/ImageGrid`, `components/Empty`, `components/Pagination` (`PageIndicator` + `PageController`), `components/SideDrawer` (`280px`), `components/Footer` (`375px`).
4. **Tier 4 (Overlays & Feedback)**: `components/Popup` (`288px` W, `max 504px` H, `rx: 12px`), `components/Sheet` (`BottomSheet` `375px` W, `12px/14px` top rx, `36×4px` grabber), `components/Snackbar` (`343px` W, `16px` offset), `components/Toast` (`123×123px` square / `305px` wide), `components/Tooltip` (`11×12px` pad, `rx: 6px`).
5. **Tier 5 (Showcase Pages)**: `components/HomePage` and `components/ComponentsPage`.

### Step 4: Validate Every Batch via `files_validate`
After editing components with `files_edit`, always run `files_validate` with the modified paths:
```json
{
  "projectShortId": "lds",
  "branchName": "rebuild",
  "paths": [
    ["themes", "Default"],
    ["components", "BoxButton"],
    ["components", "Avatar"]
  ]
}
```
Fix any reported validation warning before moving to the next tier.

---

## 4. Canonical `.nc` Component Blueprint Templates

### Template 1: Canonical `components/BoxButton` (LDSM 5-Size Spec)
```nc
<component path="components/BoxButton" message="Canonical LDSM BoxButton with 5 exact sizes (xs 29, sm 30, md 36, lg 43, xl 48) and icon-only square mode">
@ meta
description: "LINE Box Button (LDSM v3.5). Sizes: xs (29pt), sm (30pt), md (36pt), lg (43pt), xl (48pt). Variants: solid (green), dark, gray, outline, red."

@ attributes
size: string = "xl"
variant: string = "solid"
label: string = "Confirm"
icon: string = ""
icon-only: boolean = false
disabled: boolean = false
full-width: boolean = false

@ events
onClick: event

@ nodes
root = {
  tag = button
  children = [content]
  attr {
    type = "button"
    disabled = Attributes.disabled
    class {
      "s-xs" = (Attributes.size == "xs")
      "s-sm" = (Attributes.size == "sm")
      "s-md" = (Attributes.size == "md")
      "s-lg" = (Attributes.size == "lg")
      "s-xl" = ((Attributes.size == "xl") || (Attributes.size == ""))
      "v-solid" = ((Attributes.variant == "solid") || (Attributes.variant == ""))
      "v-dark" = (Attributes.variant == "dark")
      "v-gray" = (Attributes.variant == "gray")
      "v-outline" = (Attributes.variant == "outline")
      "v-red" = (Attributes.variant == "red")
      "is-icon-only" = Attributes["icon-only"]
      "w-full" = Attributes["full-width"]
    }
  }
  @click = {
    Events.onClick()
  }
  css {
    --btn-bg: var(--color--brand, #06C755);
    --btn-bg-pressed: #05B34C;
    --btn-fg: #FFFFFF;
    --btn-border: transparent;
    display: inline-flex;
    flex-direction: row;
    align-items: center;
    justify-content: center;
    gap: 6px;
    height: 48px;
    min-width: 168px;
    padding: 0 20px;
    border-radius: 6px;
    font-family: var(--font--sans);
    font-size: 16px;
    font-weight: 600;
    line-height: 1;
    color: var(--btn-fg);
    background: var(--btn-bg);
    border: 1px solid var(--btn-border);
    cursor: pointer;
    user-select: none;
    white-space: nowrap;
    transition: background-color 120ms ease, border-color 120ms ease;

    &.s-xs { height: 29px; min-width: 58px; padding: 0 10px; border-radius: 5px; font-size: 12px; }
    &.s-sm { height: 30px; min-width: 61px; padding: 0 12px; border-radius: 5px; font-size: 12px; }
    &.s-md { height: 36px; min-width: 96px; padding: 0 14px; border-radius: 5px; font-size: 14px; }
    &.s-lg { height: 43px; min-width: 94px; padding: 0 16px; border-radius: 6px; font-size: 15px; }
    &.s-xl { height: 48px; min-width: 168px; padding: 0 20px; border-radius: 6px; font-size: 16px; }

    &.is-icon-only.s-xs { width: 29px; min-width: 29px; padding: 0; border-radius: 5px; }
    &.is-icon-only.s-sm { width: 30px; min-width: 30px; padding: 0; border-radius: 5px; }
    &.is-icon-only.s-md { width: 36px; min-width: 36px; padding: 0; border-radius: 5px; }
    &.is-icon-only.s-lg { width: 43px; min-width: 43px; padding: 0; border-radius: 5px; }

    &.v-solid { --btn-bg: var(--color--brand, #06C755); --btn-bg-pressed: #05B34C; --btn-fg: #FFFFFF; }
    &.v-dark { --btn-bg: #111111; --btn-bg-pressed: #2A2A2A; --btn-fg: #FFFFFF; }
    &.v-gray { --btn-bg: #F5F5F5; --btn-bg-pressed: #EBEBEB; --btn-fg: #111111; }
    &.v-outline { --btn-bg: transparent; --btn-bg-pressed: #F5F5F5; --btn-fg: var(--color--fg-primary, #111111); --btn-border: var(--color--border, #EFEFEF); }
    &.v-red { --btn-bg: #FF334B; --btn-bg-pressed: #CC293C; --btn-fg: #FFFFFF; }

    &.w-full { width: 100%; }

    &:active { background: var(--btn-bg-pressed); }
    &:focus-visible { outline: 2px solid var(--color--brand, #06C755); outline-offset: 2px; }
    &:disabled {
      background: #F5F5F5;
      color: #C8C8C8;
      border-color: #EFEFEF;
      cursor: not-allowed;
      pointer-events: none;
    }
  }
}
</component>
```

### Template 2: Canonical `components/Avatar` (With `@property` Size Binding)
```nc
<component path="components/Avatar" message="Bind @property --avatar-size and support all LDSM (30-95pt) and LDSG (24-118px) sizes">
@ formulas
sizePx =
  (Attributes.size == "xxs") ? "24px" :
  (Attributes.size == "2xs") ? "30px" :
  (Attributes.size == "xs")  ? "32px" :
  (Attributes.size == "s")   ? "42px" :
  (Attributes.size == "m")   ? "50px" :
  (Attributes.size == "lg-ldsm") ? "56px" :
  (Attributes.size == "l")   ? "60px" :
  (Attributes.size == "xl")  ? "72px" :
  (Attributes.size == "2xl") ? "87px" :
  (Attributes.size == "3xl") ? "95px" :
  (Attributes.size == "xxl") ? "118px" : "50px"

@ nodes.root.css
@property --avatar-size {
  syntax: "<length>";
  formula: Formulas.sizePx;
}
width: var(--avatar-size);
height: var(--avatar-size);
</component>
```

---

## 6. Composing LIFF-Style Multi-Layer Views in Nordcraft

When building complex financial or service views (such as Rubies V3 or LINE Family Services):

### 1. Normal View Shell (`HomePage`)
- **Top Navigation**: `tag = components/TopNav` (`platform="ios"`, `height: 44px`, title, left icon, right icons).
- **In-Page Filter / Tabs**: `tag = components/SegmentedControl` (`size="s"`, `variant="padded"`) or `tag = components/Tabs` (`variant="text"`).
- **Scrollable List Area**: Stack of `tag = components/List` rows (`avatar-src`, `title`, `subtitle`, `timestamp`, `right-action="badge"`).
- **Persistent Bottom Navigation**: `tag = components/BottomNav` (`height: 49px`, sticky to bottom).

### 2. In-Thread Financial Objects (MoneyCards)
Render rich transaction objects in chat streams using `tag = components/FlexMessage` (`size="mega"` `300px` or `"kilo"` `260px`, `r=14px`):
- `headerBlock`: `components/Tag` (`label="REQUEST"` / `"RECEIPT"` / `"AJO ROUND 3"`) + metadata.
- `heroImg`: Optional full-bleed cover image (`16:9` or `1:1`).
- `bodyBlock`: Title, divider, and key-value rows (`row1-label="Amount"`, `row1-value="₦45,000.00"` formatted in **Inter Display** with tabular figures `tnum`).
- `footerBlock`: Primary and secondary `components/BoxButton` pair.

### 3. Sub Window Task Sheets
Wrap focused modal tasks (Auth, Send Money, Bill Split, Pot Creation) inside `tag = components/Sheet`:
- **Scroll & Focus Lock**: `Sheet` invokes `actions/sheetControl(panelId=..., mode="open")` to lock background body scroll.
- **Tactile Drag-to-Dismiss**: `Sheet` invokes `actions/sheetDrag` on grabber pointer events (`> 96px` threshold springs closed).
- **Horizontal Progression (Never Modal-on-Modal)**: For multi-step tasks (e.g. Phone → OTP → Handle), manage step state (`Variables.step = 1 | 2 | 3`) inside the sheet's body rather than spawning a second modal over the dimmer.

---

## 7. The Product Design → Nordcraft Pipeline (Layers Framework & OOUX)

When translating product architecture (from `layers-skills` or design sessions) into Nordcraft:

### 1. State-Driven Slot Morphology (Eliminating OOUX UI Bugs)
Never allow stateful financial objects (such as `PaymentRequest` or `SettledReceipt`) to shapeshift. Bind their Layer 5 state machine directly to Nordcraft component slots:
- **`Pending` State**: `components/FlexMessage` mounts `bodyBlock` (tabular amount in **Inter Display with 'tnum'** + memo) and `footerBlock` with dual horizontal `components/BoxButton` (`Decline` vs `Pay ₦{amount}`).
- **`Authorizing` State**: All action buttons freeze/disable; `components/ProgressIndicator` (`linear 4px`) displays an amber clearing track to prevent double-debiting.
- **`Settled` State**: The card permanently transforms into an immutable `SettledReceipt`. Action buttons are destroyed and replaced with transaction reference metadata and the emoji reaction tray.

### 2. The 3-Layer Spatial Stack in Nordcraft Compositions
- **Layer 1: Base Shell (`components/AppShell`)**: Houses `components/BottomNav` (height `83px`: `49px` bar + `34px` safe area), `AccountStrip`, and universal context providers.
- **Layer 2: Full-Flex Viewports (`components/ViewChatHome`, `components/ViewChatThread`)**: 100% fluid view surfaces mounted inside `AppShell.contentSlot`. Uses native back (`‹`) and preserves conversation context.
- **Layer 3: Sub Window Task Sheets (`components/Sheet`)**: Detached 85% modal sheets (`SheetSendMoney`, `SheetAuthFlow`) floating over dimmed overlays. Driven by `actions/sheetControl` (scroll lock) and `actions/sheetDrag` (threshold > 96px). **Strict rule: Never stack Modal-on-Modal**—multi-step tasks transition horizontally within the same Sheet body.

---

## 8. Telegram iOS Conversational Stream Geometry & Spec

When building conversational inboxes, feed streams, and chat threads:

### 1. The 78px / 76px Row Formula (Figma 6806:19022 & 6801:17401)
- **Row Height**: Exact `78px` with `display: flex; align-items: center; padding: 0 16px;`.
- **Avatar Geometry**: `54×54px` circle (`border-radius: 50%`) with `10×10px` online status dot (`#34C759`) placed at `bottom: 1px; right: 1px; border: 2px solid var(--color--surface);`.
- **Divider Inset Rule**: Every separator divider must use `margin-left: 76px; height: 0.5px; background: var(--color--border-subtle);`. The separator line **never cuts beneath the avatar**, preserving vertical rhythm.
- **Stories / Quick-Payee Carousel**: Height `96px`, horizontal scroll with `12px` snap gaps. Payee avatars are wrapped in a `2.5px` linear gradient ring (`linear-gradient(135deg, #00C770, #00A6FA)`).
- **Search Capsule**: Height `36px`, `border-radius: 10px`, `background: rgba(118, 118, 128, 0.12)`, padding `0 10px`, with `components/Icon` (`search-2-fill`).
- **Asymmetric Speech Bubbles**:
  - Incoming: `border-radius: 18px 18px 18px 4px; background: var(--color--surface); border: 0.5px solid rgba(0,0,0,0.06);`.
  - Outgoing: `border-radius: 18px 18px 4px 18px; background: #E1F7CB;` (or brand tint `#EBF5FF`).

---

## 9. The "Two-Chamber" Fintech Architecture (Ambient Stream vs. Institutional Vault)

### 1. Deep Ink (`#181F1F`) Standard
Never use pure black (`#000000` / `#111111`) for primary text or dark UI surfaces. Use **Deep Ink (`#181F1F`)** to eliminate visual harshness and establish high-end editorial warmth.

### 2. The Two-Chamber Engine
- **Ambient Chamber (The Stream)**: Paced for conversation velocity (Telegram + Monzo). Fast, approachable, soft speech bubbles, optimistic updates.
- **Vault Chamber (The Settlement Sheet)**: Activated during authorization (`SheetPINConfirm`, `SheetSendMoney`). Fortified aesthetic (Solflare + Emil Kowalski):
  - **Tactile Keypad**: Keypad targets must be circular `64×64px` buttons (exceeding WCAG AAA 48px). Tap response occurs in `<30ms` with `transform: scale(0.95); transition: transform 60ms ease;`.
  - **Doherty Threshold**: Sub-400ms state transitions. Immediate optimistic feedback on payment initiation.
  - **Error Physics**: On PIN mismatch, trigger a spring-damped horizontal shake animation (`±8px` across `320ms`) on the indicator dots rather than a blocking browser dialog.
  - **Color Independence**: Every transaction state pairs color with a MingCute icon and explicit text label (`[#00C770] + check-circle-fill + "Settled"`).


