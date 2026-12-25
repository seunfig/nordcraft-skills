> Worked examples extracted from baseline native skill §4 (LDSM/LDSG-specific templates).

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

