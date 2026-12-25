> Worked example extracted from baseline native skill §6 (LIFF-specific composition).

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

