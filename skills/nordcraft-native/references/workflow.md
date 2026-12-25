> Extracted verbatim from `skills/nordcraft-design-system/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

## 3. End-to-End Workflow for Building a Canonical Design System in Nordcraft

Follow this exact 4-step dependency order so every `tag = components/Name` and `var(--token)` validates cleanly on the first pass:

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

