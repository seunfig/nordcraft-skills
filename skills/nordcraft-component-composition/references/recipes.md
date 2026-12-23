# Composition Recipes — mined from SPARK CORE DEMO (Spark One starter export)

Source: `nordcraft-export-sparkcoredocs-start.json` project export (259 components; `sparkcore` package 217 components). Node IDs below are example-specific — **names, packages, slots, attrs, children order, and variant counts are the reusable contract.** Wrapper families present in the full export beyond those dumped here: alert-dialog parts, bottom-sheet parts, checkbox group/cards, radio cards/group-item, switch cards, context-menu item/sub/checkbox/radio parts, dropdown item/sub/checkbox/radio parts, menubar menu/trigger/content/item/sub parts, select icon/item, table family (container/head/body/row/cells), data-list family, heading 1–4, text/paragraph/strong/em/code/blockquote/kbd/callout, field type variants (email/number/password/text + icon/info/label/password-toggle), link/link-button, skeleton, spinner, toggle group item. Dump any of them the same way before composing with them.

## Index
`app-provider`, `so-button-primary`, `so-button-secondary`, `so-dialog`, `so-dialog-content`, `so-dialog-title`, `so-dialog-description`, `so-dialog-close-button`, `so-dialog-header`, `so-dialog-footer`, `so-alert-dialog`, `so-alert-dialog-content`, `so-bottom-sheet`, `so-bottom-sheet-content`, `so-popover`, `so-popover-content`, `so-popover-close`, `so-dropdown`, `so-dropdown-content`, `so-dropdown-item`, `so-context-menu`, `so-menubar`, `so-select`, `so-select-content`, `so-select-item`, `so-tabs`, `so-tabs-trigger-button`, `so-tabs-content`, `so-accordion`, `so-collapsible`, `so-checkbox`, `so-switch`, `so-radio-group`, `so-toggle`, `so-toggle-group`, `so-slider`, `so-toast-provider`, `so-toast`, `so-tooltip`, `so-avatar`, `so-field`, `so-field-label`, `so-separator`, `so-progress-bar`, `so-toolbar`, `so-badge`, `so-spinner`, `so-skeleton`, `so-heading-1`, `so-text`, `button-icon`, `so-link-button`

---

### `app-provider`
- attrs: []
- vars: ['headerId', 'isMenuOpen', 'navigationMenuId'] | formulas(key:name:exposed): [('DsbD5d', 'isMenuOpen', True), ('OtN6vj', 'navigationMenuId', True), ('b3scsS', 'headerId', True), ('o8kK9R', 'fieldStyles', None)] | workflows: ['MKBqbz', 'TiD05q', 'mVty-2'] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-provider pkg=sparkcore slot=None children=['2nIN_KmDTNrzR1XA7xfcE', 'S9QEmEL-3T-SSPhNUvqN1', 'GGh1oucmHc5grgN07YDZ2', 'SS8FcBuj9d_KhPGJ1vsrs']
  - `02PDcLpfLd1TTV7zArno_` text tag=None name=None pkg=None slot=None children=None
  - `2nIN_KmDTNrzR1XA7xfcE` component tag=None name=so-toast-provider pkg=None slot=None children=['Gsm2So95jjubr1rQmsZZ5']
  - `GGh1oucmHc5grgN07YDZ2` element tag=style name=None pkg=None slot=None children=['02PDcLpfLd1TTV7zArno_'] classes=['body']
  - `Gsm2So95jjubr1rQmsZZ5` slot tag=None name=None pkg=None slot=None children=[]
  - `S9QEmEL-3T-SSPhNUvqN1` element tag=style name=None pkg=None slot=None children=['z7222uDcVl3HtfyHZ6LmO'] classes=['search']
  - `SS8FcBuj9d_KhPGJ1vsrs` component tag=None name=scrollbar-styles pkg=None slot=None children=[]
  - `z7222uDcVl3HtfyHZ6LmO` text tag=None name=None pkg=None slot=None children=None

### `so-button-primary`
- attrs: ['id', 'type', 'loading', 'disabled', 'aria-label']
- vars: [] | formulas(key:name:exposed): [] | workflows: ['CshS25'] | events: ['onClick'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-button pkg=sparkcore slot=None children=['12JPkiUqzODbt8CsUOH9J', 'Mm94ELM-BkRTC4NMdW5pU'] attrs=['id', 'type', 'disabled', 'aria-label'] events=['onClick'] style=['gap', 'color', 'width', 'cursor', 'height', 'font-size', 'overflow-x', 'overflow-y', 'transition', 'align-items'] variants=4:['state', 'state', 'state', 'disabled']
  - `12JPkiUqzODbt8CsUOH9J` slot tag=None name=None pkg=None slot=None children=['lwOpsbo31v3N0DNUTVex1']
  - `LhoevHe-Yo1CGFdUyEbaa` component tag=None name=so-spinner pkg=None slot=None children=[] attrs=['color']
  - `Mm94ELM-BkRTC4NMdW5pU` element tag=div name=None pkg=None slot=None children=['LhoevHe-Yo1CGFdUyEbaa'] classes=['overlay'] style=['top', 'left', 'color', 'right', 'bottom', 'display', 'z-index', 'position', 'font-size', 'align-items'] condition=<formula>
  - `lwOpsbo31v3N0DNUTVex1` text tag=None name=None pkg=None slot=None children=None

### `so-button-secondary`
- attrs: ['id', 'type', 'loading', 'disabled', 'aria-label']
- vars: [] | formulas(key:name:exposed): [] | workflows: ['L3h_kW'] | events: ['onClick'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-button pkg=sparkcore slot=None children=['zerhPVgdcvvV_ka2Xdmt2', '5MVl9N74hZGmZ_rCdRqSW'] attrs=['id', 'type', 'disabled', 'aria-label'] events=['onClick'] style=['gap', 'color', 'width', 'cursor', 'height', 'font-size', 'overflow-x', 'overflow-y', 'transition', 'align-items'] variants=5:['state', 'state', 'state', 'trigger-open', 'disabled']
  - `1RKFb34StjDOhA1AjwIfc` text tag=None name=None pkg=None slot=None children=None
  - `5MVl9N74hZGmZ_rCdRqSW` element tag=div name=None pkg=None slot=None children=['VtAPviZG64Nls3WMuTN1R'] classes=['overlay'] style=['top', 'left', 'color', 'right', 'bottom', 'display', 'z-index', 'position', 'font-size', 'align-items'] condition=<formula>
  - `VtAPviZG64Nls3WMuTN1R` component tag=None name=so-spinner pkg=None slot=None children=[]
  - `zerhPVgdcvvV_ka2Xdmt2` slot tag=None name=None pkg=None slot=None children=['1RKFb34StjDOhA1AjwIfc']

### `so-dialog`
- attrs: ['open', 'modal', 'default-open']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onOpenChange'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-dialog-root pkg=sparkcore slot=None children=['uu7-m7Bew9N07p9lOh-Ep', 'o_AGx_fXR28AhYGxOsWS1'] attrs=['open', 'modal', 'default-open'] events=['onOpenChange']
  - `7aR9hQZPU_o29XU6rl45Q` slot tag=None name=content pkg=None slot=None children=[]
  - `W3jTyKsqR57XMsevs_-lQ` slot tag=None name=trigger pkg=None slot=None children=[]
  - `eNkkt0ycS1aLMPhWOtJUV` component tag=None name=sc-dialog-backdrop pkg=sparkcore slot=None children=[] style=['opacity', 'background-color'] variants=3:['open', 'open-transition', 'close-transition']
  - `o_AGx_fXR28AhYGxOsWS1` component tag=None name=sc-dialog-portal pkg=sparkcore slot=None children=['eNkkt0ycS1aLMPhWOtJUV', '7aR9hQZPU_o29XU6rl45Q'] style=['padding-top', 'padding-left', 'padding-right', 'padding-bottom']
  - `uu7-m7Bew9N07p9lOh-Ep` component tag=None name=sc-dialog-trigger pkg=sparkcore slot=None children=['W3jTyKsqR57XMsevs_-lQ']

### `so-dialog-content`
- attrs: []
- vars: ['titleId', 'descriptionId'] | formulas(key:name:exposed): [('ZA3oS6', 'titleId', True), ('yQS7q6', 'descriptionId', True)] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-dialog-content pkg=sparkcore slot=None children=['DdfjkfGulchawvAa32Mz5'] attrs=['aria-labelled-by', 'aria-described-by'] style=['width', 'opacity', 'max-width', 'translate', 'padding-top', 'border-color', 'border-style', 'border-width', 'padding-left', 'border-radius'] variants=3:['open', 'open-transition', 'close-transition']
  - `DdfjkfGulchawvAa32Mz5` slot tag=None name=None pkg=None slot=None children=[]

### `so-dialog-title`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: ['so-dialog-content'] | onLoad: False
  - `root` component tag=None name=so-heading-1 pkg=None slot=None children=['Fp1JDsg6j-ubyBk1RS6zI'] attrs=['id', 'size', 'truncate'] style=['flex', 'color']
  - `Fp1JDsg6j-ubyBk1RS6zI` slot tag=None name=None pkg=None slot=None children=[]

### `so-dialog-description`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: ['so-dialog-content'] | onLoad: False
  - `root` component tag=None name=so-paragraph pkg=None slot=None children=['Kalr4ujCDy5z9fX_fyMAh'] attrs=['id', 'size']
  - `Kalr4ujCDy5z9fX_fyMAh` slot tag=None name=None pkg=None slot=None children=[]

### `so-dialog-close-button`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-dialog-close pkg=sparkcore slot=None children=['VHhEM1I8jUMvJEGErDJO8']
  - `VHhEM1I8jUMvJEGErDJO8` component tag=None name=so-button-secondary pkg=None slot=None children=['imRP3yvO5FfiHhK3OyVSQ'] style=['width', 'height']
  - `imRP3yvO5FfiHhK3OyVSQ` component tag=None name=button-icon pkg=None slot=None children=['tRq24wm-L-6iYF3wtw23H']
  - `tRq24wm-L-6iYF3wtw23H` component tag=None name=icon-close pkg=None slot=None children=[]

### `so-dialog-header`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=div name=None pkg=None slot=None children=['p_XJR8Xz4w6daMz2d93kT', 'Gt7CRKGT44XdzlQBFqL95'] style=['gap', 'width', 'flex-direction', 'padding-bottom']
  - `Gt7CRKGT44XdzlQBFqL95` component tag=None name=so-dialog-close-button pkg=None slot=None children=[]
  - `XpX0ByEAldeF2R7h1seB1` slot tag=None name=None pkg=None slot=None children=[]
  - `p_XJR8Xz4w6daMz2d93kT` component tag=None name=so-dialog-title pkg=None slot=None children=['XpX0ByEAldeF2R7h1seB1']

### `so-dialog-footer`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=dialog-footer-base pkg=None slot=None children=['A4gLjynCDTeZr4WI-shqk']
  - `A4gLjynCDTeZr4WI-shqk` slot tag=None name=None pkg=None slot=None children=[]

### `so-alert-dialog`
- attrs: ['open', 'default-open']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onOpenChange'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-alert-dialog-root pkg=sparkcore slot=None children=['tm-BI3zWWNuiw25YkJLcL', '1t53tZAvghsv3kYzBxrQN'] attrs=['open', 'default-open'] events=['onOpenChange']
  - `1t53tZAvghsv3kYzBxrQN` component tag=None name=sc-alert-dialog-portal pkg=sparkcore slot=None children=['HGRKw2lYh94-IUtMj-2k5', 's8LvXqjoSAII23tu11YiA'] style=['padding-top', 'padding-left', 'padding-right', 'padding-bottom']
  - `HGRKw2lYh94-IUtMj-2k5` component tag=None name=sc-alert-dialog-backdrop pkg=sparkcore slot=None children=[] style=['opacity', 'background-color'] variants=3:['open', 'open-transition', 'close-transition']
  - `VIFa4rQK7XWZAC3093JuC` slot tag=None name=trigger pkg=None slot=None children=[]
  - `s8LvXqjoSAII23tu11YiA` slot tag=None name=content pkg=None slot=None children=[]
  - `tm-BI3zWWNuiw25YkJLcL` component tag=None name=sc-alert-dialog-trigger pkg=sparkcore slot=None children=['VIFa4rQK7XWZAC3093JuC']

### `so-alert-dialog-content`
- attrs: []
- vars: ['titleId', 'descriptionId'] | formulas(key:name:exposed): [('LYO9yg', 'descriptionId', True), ('MW9QLK', 'titleId', True)] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-alert-dialog-content pkg=sparkcore slot=None children=['5HrydvJFQxz5PtBYiecNC'] attrs=['aria-labelled-by', 'aria-described-by'] style=['width', 'opacity', 'max-width', 'translate', 'padding-top', 'border-color', 'border-style', 'border-width', 'padding-left', 'border-radius'] variants=3:['open', 'open-transition', 'close-transition']
  - `5HrydvJFQxz5PtBYiecNC` slot tag=None name=None pkg=None slot=None children=[]

### `so-bottom-sheet`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-bottom-sheet-root pkg=sparkcore slot=None children=['j3OWVESgOMY-6Esim7YW4', 'dZs6vLpA4drQMSodsQJXO']
  - `Fz0SnCgYKHqxgTahIVqYH` slot tag=None name=trigger pkg=None slot=None children=[]
  - `QS_7ELRgrVeXBoQZzU3UC` component tag=None name=sc-bottom-sheet-backdrop pkg=sparkcore slot=None children=[] style=['opacity', 'background-color'] variants=3:['open', 'open-transition', 'close-transition']
  - `dZs6vLpA4drQMSodsQJXO` component tag=None name=sc-bottom-sheet-portal pkg=sparkcore slot=None children=['QS_7ELRgrVeXBoQZzU3UC', 'wejRK5clZ1v3jNW65oAJX']
  - `j3OWVESgOMY-6Esim7YW4` component tag=None name=sc-bottom-sheet-trigger pkg=sparkcore slot=None children=['Fz0SnCgYKHqxgTahIVqYH']
  - `wejRK5clZ1v3jNW65oAJX` slot tag=None name=content pkg=None slot=None children=[]

### `so-bottom-sheet-content`
- attrs: []
- vars: ['titleId', 'descriptionId'] | formulas(key:name:exposed): [('ZA3oS6', 'titleId', True), ('yQS7q6', 'descriptionId', True)] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-bottom-sheet-content pkg=sparkcore slot=None children=['Zz5FdZas8oTajU6CJiF7b'] attrs=['aria-labelled-by', 'aria-described-by'] style=['width', 'max-width', 'translate', 'padding-top', 'border-color', 'border-style', 'border-width', 'padding-left', 'padding-right', 'padding-bottom'] variants=3:['open', 'open-transition', 'close-transition']
  - `Zz5FdZas8oTajU6CJiF7b` slot tag=None name=None pkg=None slot=None children=[]

### `so-popover`
- attrs: ['modal', 'default-open']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-popover-root pkg=sparkcore slot=None children=['sp-SP7unoBFZaVvgQ5Yvz', 'uA_axzcKllG6p3BMVMGIJ'] attrs=['modal', 'default-open']
  - `5HVKIRRvn5aJdUsavTaWk` slot tag=None name=content pkg=None slot=None children=[]
  - `b1K9JcSwW44IAtDckKoa8` slot tag=None name=trigger pkg=None slot=None children=[]
  - `sp-SP7unoBFZaVvgQ5Yvz` component tag=None name=sc-popover-trigger pkg=sparkcore slot=None children=['b1K9JcSwW44IAtDckKoa8']
  - `uA_axzcKllG6p3BMVMGIJ` component tag=None name=sc-popover-portal pkg=sparkcore slot=None children=['5HVKIRRvn5aJdUsavTaWk']

### `so-popover-content`
- attrs: ['aria-label', 'aria-labelled-by']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-popover-content pkg=sparkcore slot=None children=['zaB-tiazYmfcTiXPVoqRX'] attrs=['side', 'align', 'aria-label', 'side-offset', 'aria-labelled-by', 'collision-padding'] style=['gap', 'opacity', 'z-index', 'min-width', 'padding-top', 'border-color', 'border-style', 'border-width', 'padding-left', 'border-radius'] variants=3:['open', 'open-transition', 'close-transition']
  - `zaB-tiazYmfcTiXPVoqRX` slot tag=None name=None pkg=None slot=None children=[]

### `so-popover-close`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-popover-close pkg=sparkcore slot=None children=['DyYtUtnIRAA3UhKOhZrQb']
  - `DyYtUtnIRAA3UhKOhZrQb` slot tag=None name=None pkg=None slot=None children=[]

### `so-dropdown`
- attrs: ['open', 'default-open']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onOpenChange'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-dropdown-root pkg=sparkcore slot=None children=['zMsiAZey-UE9KPJofs5q2', 'C2j9X7IWXnWmNTOuF7t5c'] attrs=['open', 'default-open'] events=['onOpenChange']
  - `AlOwjyo96-hsVYpTJYEDq` slot tag=None name=content pkg=None slot=None children=[]
  - `C2j9X7IWXnWmNTOuF7t5c` component tag=None name=sc-dropdown-portal pkg=sparkcore slot=None children=['AlOwjyo96-hsVYpTJYEDq']
  - `mLi-wufLxpi7TRvEWaJ9e` slot tag=None name=trigger pkg=None slot=None children=[]
  - `zMsiAZey-UE9KPJofs5q2` component tag=None name=sc-dropdown-trigger pkg=sparkcore slot=None children=['mLi-wufLxpi7TRvEWaJ9e']

### `so-dropdown-content`
- attrs: ['aria-label', 'aria-labelled-by']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-dropdown-content pkg=sparkcore slot=None children=['xJ5hOStoYF77Ta8m9ytz7'] attrs=['side', 'align', 'aria-label', 'side-offset', 'fallback-sides', 'aria-labelledby', 'collision-padding'] style=['gap', 'opacity', 'min-width', 'padding-top', 'border-color', 'border-style', 'border-width', 'padding-left', 'border-radius', 'padding-right'] variants=2:['open', 'open-transition']
  - `xJ5hOStoYF77Ta8m9ytz7` slot tag=None name=None pkg=None slot=None children=[]

### `so-dropdown-item`
- attrs: ['disabled', 'shortcut']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onSelect'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-dropdown-item pkg=sparkcore slot=None children=['buJW7xSZza_FyVt0bL3CB', 'zH_hPIs9hsI0mcn_i1tTZ'] attrs=['disabled'] events=['onSelect'] style=['color', 'width', 'height', 'font-size', 'transition', 'align-items', 'font-family', 'font-weight', 'padding-left', 'border-radius'] variants=4:['state', 'state', 'open', 'disabled']
  - `FI4Od8MC5mpAZkd7s3Agl` text tag=None name=None pkg=None slot=None children=None
  - `buJW7xSZza_FyVt0bL3CB` slot tag=None name=None pkg=None slot=None children=['FI4Od8MC5mpAZkd7s3Agl']
  - `zH_hPIs9hsI0mcn_i1tTZ` component tag=None name=menu-item-shortcut pkg=None slot=None children=[] attrs=['shortcut'] condition=<formula>

### `so-context-menu`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-context-menu-root pkg=sparkcore slot=None children=['n7Z01Ucy3nPeW3jXX6hOc', 'H40rblVQwV6FZ-rYQmFue']
  - `H40rblVQwV6FZ-rYQmFue` component tag=None name=sc-context-menu-portal pkg=sparkcore slot=None children=['dnBtktcqunAoumYDRnKRW']
  - `RelCRrwtTvBtvJ0eHSGGy` slot tag=None name=trigger pkg=None slot=None children=[]
  - `dnBtktcqunAoumYDRnKRW` slot tag=None name=content pkg=None slot=None children=[]
  - `n7Z01Ucy3nPeW3jXX6hOc` component tag=None name=sc-context-menu-trigger pkg=sparkcore slot=None children=['RelCRrwtTvBtvJ0eHSGGy'] style=['width']

### `so-menubar`
- attrs: ['value', 'default-value']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onValueChange'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-menubar-root pkg=sparkcore slot=None children=['Mvsgx1NSnJVPaHhim1qwZ'] attrs=['value', 'default-value'] events=['onValueChange'] style=['gap', 'padding-top', 'border-color', 'border-style', 'border-width', 'padding-left', 'border-radius', 'padding-right', 'padding-bottom', 'background-color']
  - `Mvsgx1NSnJVPaHhim1qwZ` slot tag=None name=None pkg=None slot=None children=[]

### `so-select`
- attrs: ['type', 'value', 'default-value']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onValueChange'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-select-root pkg=sparkcore slot=None children=['5t68LNrS7UCmo5dAbUf7t', 'kugC-fDHMfkfY77rjlqca'] attrs=['type', 'value', 'default-value'] events=['onValueChange']
  - `5t68LNrS7UCmo5dAbUf7t` component tag=None name=sc-select-trigger pkg=sparkcore slot=None children=['ary3kKSaKI9x80eQUdJKW']
  - `Ro7N5SPj7H68XiuxLYfAJ` slot tag=None name=content pkg=None slot=None children=[]
  - `ary3kKSaKI9x80eQUdJKW` slot tag=None name=trigger pkg=None slot=None children=[]
  - `kugC-fDHMfkfY77rjlqca` component tag=None name=sc-select-portal pkg=sparkcore slot=None children=['Ro7N5SPj7H68XiuxLYfAJ']

### `so-select-content`
- attrs: ['aria-label', 'aria-labelled-by']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-select-content pkg=sparkcore slot=None children=['Cur-ONutkqCt-qw9yR-DL'] attrs=['align', 'aria-label', 'side-offset', 'aria-labelled-by', 'match-anchor-width'] style=['gap', 'opacity', 'padding-top', 'border-color', 'border-style', 'border-width', 'padding-left', 'border-radius', 'padding-right', 'padding-bottom'] variants=4:['open', 'open-transition', 'close-transition', 'state']
  - `Cur-ONutkqCt-qw9yR-DL` slot tag=None name=None pkg=None slot=None children=[]

### `so-select-item`
- attrs: ['value', 'disabled']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-select-item pkg=sparkcore slot=None children=['3h2pEuAvclqyg1zmyQGhH', 'SqyS3RSMlmbmGFSbqXMfj'] attrs=['value', 'disabled'] style=['gap', 'color', 'width', 'cursor', 'height', 'font-size', 'transition', 'align-items', 'font-family', 'font-weight'] variants=5:['state', 'state', 'checked', 'disabled', 'disabled']
  - `3h2pEuAvclqyg1zmyQGhH` element tag=span name=None pkg=None slot=None children=['gTaZlBzZUme6Pj37SjYHY'] style=['color', 'width', 'height', 'font-size', 'font-family', 'font-weight']
  - `C-edb0wRyZBbKlW4z8tHG` text tag=None name=None pkg=None slot=None children=None
  - `QEJQOBlECQ_x4_aKShb09` slot tag=None name=None pkg=None slot=None children=['C-edb0wRyZBbKlW4z8tHG']
  - `SqyS3RSMlmbmGFSbqXMfj` component tag=None name=sc-select-item-text pkg=sparkcore slot=None children=['QEJQOBlECQ_x4_aKShb09']
  - `gTaZlBzZUme6Pj37SjYHY` component tag=None name=sc-select-item-indicator pkg=sparkcore slot=None children=['tF-9Ck28ng5AW7VSAtlAd'] style=['color', 'width', 'height']
  - `tF-9Ck28ng5AW7VSAtlAd` component tag=None name=icon-check pkg=None slot=None children=[]

### `so-tabs`
- attrs: ['default-value']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onValueChange'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-tabs-root pkg=sparkcore slot=None children=['fuK3wvU95IoKasUkShFDI', '5Y8-cfmbGBopjbmZd4LI5'] attrs=['default-value'] events=['onValueChange'] style=['gap', 'width']
  - `5Y8-cfmbGBopjbmZd4LI5` slot tag=None name=content pkg=None slot=None children=[]
  - `CxC81kul8O2QW0On6qGaQ` slot tag=None name=trigger-list pkg=None slot=None children=[]
  - `JpeIgyzowDbYOhsdse6Ct` component tag=None name=sc-tabs-indicator pkg=sparkcore slot=None children=[] style=['top', 'height', 'transition', 'border-bottom-color', 'border-bottom-style', 'border-bottom-width']
  - `fuK3wvU95IoKasUkShFDI` component tag=None name=sc-tabs-list pkg=sparkcore slot=None children=['CxC81kul8O2QW0On6qGaQ', 'JpeIgyzowDbYOhsdse6Ct'] style=['gap']

### `so-tabs-trigger-button`
- attrs: ['value', 'disabled']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onClick'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-tabs-trigger pkg=sparkcore slot=None children=['dgiZfBc-wI0wfnmpqdQrx'] attrs=['value', 'disabled']
  - `dgiZfBc-wI0wfnmpqdQrx` component tag=None name=sc-button pkg=sparkcore slot=None children=['hoX-tbWdB8nxa6_Qwa8iS'] attrs=['disabled'] events=['onClick'] style=['gap', 'color', 'width', 'cursor', 'height', 'font-size', 'overflow-x', 'overflow-y', 'transition', 'align-items'] variants=5:['state', 'state', 'state', 'trigger-open', 'disabled']
  - `f3HH4KYE7Rb2rIMwZGRHX` text tag=None name=None pkg=None slot=None children=None
  - `hoX-tbWdB8nxa6_Qwa8iS` slot tag=None name=None pkg=None slot=None children=['f3HH4KYE7Rb2rIMwZGRHX']

### `so-tabs-content`
- attrs: ['value']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-tabs-content pkg=sparkcore slot=None children=['umh5fzIZDWaWBo6Z1F6wX'] attrs=['value'] variants=1:['state']
  - `umh5fzIZDWaWBo6Z1F6wX` slot tag=None name=None pkg=None slot=None children=[]

### `so-accordion`
- attrs: ['type', 'disabled', 'collapsible', 'default-value']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-accordion-root pkg=sparkcore slot=None children=['cpbLwZWnrcMtj_tYm_OCU'] attrs=['type', 'disabled', 'collapsible', 'default-value']
  - `cpbLwZWnrcMtj_tYm_OCU` slot tag=None name=None pkg=None slot=None children=[]

### `so-collapsible`
- attrs: ['open', 'disabled', 'default-open']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-collapsible-root pkg=sparkcore slot=None children=['P0Mpl9gQn_jcD8xOoYsrN', 'ALfxBRmS3wPsbUsjJfBeE'] attrs=['open', 'disabled', 'default-open']
  - `ALfxBRmS3wPsbUsjJfBeE` component tag=None name=sc-collapsible-content-wrapper pkg=sparkcore slot=None children=['N4zud7evLkP_6iEbYAgsJ'] style=['width', 'opacity', 'transition'] variants=1:['open']
  - `BO53dEtTyyf_V9PLTGWx4` slot tag=None name=trigger pkg=None slot=None children=[]
  - `N4zud7evLkP_6iEbYAgsJ` slot tag=None name=content pkg=None slot=None children=[]
  - `P0Mpl9gQn_jcD8xOoYsrN` component tag=None name=sc-collapsible-trigger pkg=sparkcore slot=None children=['BO53dEtTyyf_V9PLTGWx4']

### `so-checkbox`
- attrs: ['id', 'name', 'value', 'checked', 'disabled', 'required', 'tabindex', 'aria-label', 'default-checked', 'aria-labelled-by']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onCheckedChange'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-checkbox-root pkg=sparkcore slot=None children=['bBXPXZVlijG6_sQdFdAPL'] attrs=['id', 'name', 'value', 'checked', 'disabled', 'required', 'tabindex', 'aria-label', 'default-checked', 'aria-labelled-by'] events=['onCheckedChange']
  - `5uS1yOxyGLeHhZ1HQ2npr` component tag=None name=icon-minus pkg=None slot=indeterminate children=[]
  - `UrEVJUL0XwvzlaL3p5ON1` component tag=None name=icon-check pkg=None slot=None children=[]
  - `bB2hBlpODhaKpli7ZCDA5` component tag=None name=sc-checkbox-indicator pkg=sparkcore slot=None children=['UrEVJUL0XwvzlaL3p5ON1', '5uS1yOxyGLeHhZ1HQ2npr'] style=['color', 'width', 'height', 'opacity', 'transition'] variants=2:['checked', 'indeterminate']
  - `bBXPXZVlijG6_sQdFdAPL` component tag=None name=sc-checkbox-content pkg=sparkcore slot=None children=['bB2hBlpODhaKpli7ZCDA5'] style=['width', 'height', 'transition', 'border-color', 'border-style', 'border-width', 'border-radius', 'outline-color', 'outline-style', 'outline-width'] variants=6:['checked', 'state', 'checked', 'state', 'indeterminate', 'indeterminate']

### `so-switch`
- attrs: ['name', 'value', 'checked', 'disabled', 'required', 'tabindex', 'aria-label', 'default-checked']
- vars: ['_PADDING', '_DEFAULTS'] | formulas(key:name:exposed): [('CopxKV', 'thumbSize', None), ('ckrq8R', 'height', None), ('p7rxA2', 'width', None)] | workflows: [] | events: ['onCheckedChange'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-switch-root pkg=sparkcore slot=None children=['Ri8JrvDUz9SWbmLX_IIAC'] attrs=['name', 'value', 'checked', 'disabled', 'required', 'tabindex', 'aria-label', 'default-checked'] events=['onCheckedChange']
  - `9xDvC7hc90wM-Hy4nsyON` component tag=None name=sc-switch-thumb pkg=sparkcore slot=None children=[] style=['width', 'height', 'translate', 'transition', 'border-radius', 'background-color'] variants=1:['checked']
  - `HRWuuVySKRYgSHU-G8N6w` component tag=None name=sc-switch-container pkg=sparkcore slot=None children=['9xDvC7hc90wM-Hy4nsyON'] style=['width', 'height', 'transition', 'align-items', 'padding-top', 'padding-left', 'border-radius', 'outline-color', 'outline-style', 'outline-width'] variants=4:['state', 'checked', 'checked', 'state']
  - `Ri8JrvDUz9SWbmLX_IIAC` element tag=div name=None pkg=None slot=None children=['HRWuuVySKRYgSHU-G8N6w'] style=['width', 'height'] customProps=['--padding', '--switch-width', '--switch-height', '--switch-thumb-size', '--translate-x-checked']

### `so-radio-group`
- attrs: ['name', 'value', 'disabled', 'required', 'aria-label', 'default-value']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onValueChange'] | contexts: [] | onLoad: True
  - `root` component tag=None name=sc-radio-group-root pkg=sparkcore slot=None children=['39eqIVgwu5munaY0x_n_D'] attrs=['name', 'value', 'disabled', 'required', 'aria-label', 'default-value'] events=['onValueChange'] style=['gap']
  - `39eqIVgwu5munaY0x_n_D` slot tag=None name=None pkg=None slot=None children=[]

### `so-toggle`
- attrs: ['disabled', 'aria-label', 'default-pressed']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onPressedChange'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-toggle pkg=sparkcore slot=None children=['q9-MutL0_g2ocCx_y1BZ5'] attrs=['disabled', 'aria-label', 'default-pressed'] events=['onPressedChange'] style=['color', 'width', 'cursor', 'height', 'font-size', 'transition', 'align-items', 'font-family', 'font-weight', 'user-select'] variants=4:['state', 'pressed', 'pressed', 'state']
  - `q9-MutL0_g2ocCx_y1BZ5` slot tag=None name=None pkg=None slot=None children=[]

### `so-toggle-group`
- attrs: ['type', 'disabled', 'aria-label', 'default-value']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onValueChange'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-toggle-group-root pkg=sparkcore slot=None children=['EGA-OaAguDycOO-TVKNlp'] attrs=['type', 'disabled', 'aria-label', 'orientation', 'default-value'] events=['onValueChange'] style=['gap']
  - `EGA-OaAguDycOO-TVKNlp` slot tag=None name=None pkg=None slot=None children=[]

### `so-slider`
- attrs: ['name', 'step', 'value', 'disabled', 'max-value', 'min-value', 'aria-label', 'default-value']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onValueCommit', 'onValueChange'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-slider-root pkg=sparkcore slot=None children=['a9ZjKfsZpUtE7C2qD8sZu', 'O_9NFQWs9lPzQXbG3PNHE'] attrs=['name', 'step', 'value', 'disabled', 'max-value', 'min-value', 'default-value'] events=['onValueChange', 'onValueCommit'] style=['height']
  - `O_9NFQWs9lPzQXbG3PNHE` component tag=None name=sc-slider-thumb-wrapper pkg=sparkcore slot=None children=['cOWuENSc45Wxo_SdkuTgR'] attrs=['aria-label']
  - `a9ZjKfsZpUtE7C2qD8sZu` component tag=None name=sc-slider-track pkg=sparkcore slot=None children=['sou1DDNXQspKdVYavzdXc'] style=['height', 'overflow-x', 'overflow-y', 'border-radius', 'background-color']
  - `cOWuENSc45Wxo_SdkuTgR` component tag=None name=sc-slider-thumb pkg=sparkcore slot=None children=[] style=['width', 'height', 'border-color', 'border-style', 'border-width', 'border-radius', 'background-color'] variants=2:['state', 'state']
  - `sou1DDNXQspKdVYavzdXc` component tag=None name=sc-slider-range pkg=sparkcore slot=None children=[] style=['height', 'background-color']

### `so-toast-provider`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-toast-provider pkg=sparkcore slot=None children=['LIj-2enWCPeDYR7pf4anG', 'jTe6cSAqqTerlGKuSJFnv'] attrs=['duration', 'swipe-directions']
  - `3HNY67eQbyTMKV7wPLZZf` component tag=None name=sc-toast-region pkg=sparkcore slot=None children=['Q6ljrndd51X2305fnUuyy'] attrs=['spacing', 'aria-label'] style=['width', 'display', 'position', 'max-width', 'transition', 'flex-direction']
  - `LIj-2enWCPeDYR7pf4anG` slot tag=None name=None pkg=None slot=None children=[]
  - `Q6ljrndd51X2305fnUuyy` component tag=None name=so-toast pkg=None slot=None children=[]
  - `jTe6cSAqqTerlGKuSJFnv` component tag=None name=sc-toast-portal pkg=sparkcore slot=None children=['3HNY67eQbyTMKV7wPLZZf'] style=['align-items', 'padding-top', 'padding-left', 'padding-right', 'padding-bottom', 'justify-content'] variants=1:['state']

### `so-toast`
- attrs: []
- vars: ['titleId', 'messageId'] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: ['sparkcore/sc-toast-data'] | onLoad: False
  - `root` component tag=None name=sc-toast-content pkg=sparkcore slot=None children=['BkNEvLGzFesWgvJNprODf', 'FW2tKddjmqBb2S_WPmtMS'] style=['gap', 'color', 'width', 'opacity', 'translate', 'padding-top', 'border-color', 'border-style', 'border-width', 'padding-left'] variants=7:['open', 'closing', 'open-transition', 'close-transition', 'success', 'warning']
  - `BkNEvLGzFesWgvJNprODf` element tag=div name=None pkg=None slot=None children=['gYVdDIDxaBXSrlkux9YPE', 'ZipgZQWLn3nSbJ0MjnEkQ'] style=['gap', 'flex-direction']
  - `FW2tKddjmqBb2S_WPmtMS` component tag=None name=so-text pkg=None slot=None children=['t-v4l4RjxvD5F4M-7Dk-j'] attrs=['id', 'trim'] style=['color']
  - `ZipgZQWLn3nSbJ0MjnEkQ` component tag=None name=sc-toast-close pkg=sparkcore slot=None children=['qAcThqFGvMbu5lzhtPxSk']
  - `aXIIspq62lDJhdOn1WNvh` component tag=None name=button-icon pkg=None slot=None children=['dODfs2mXyZqRLfa2NXgNJ']
  - `dODfs2mXyZqRLfa2NXgNJ` component tag=None name=icon-close pkg=None slot=None children=[]
  - `gYVdDIDxaBXSrlkux9YPE` component tag=None name=so-heading-1 pkg=None slot=None children=['q3zB8lUl6yWrutYh5FIEg'] attrs=['id', 'size', 'trim'] style=['flex', 'color']
  - `q3zB8lUl6yWrutYh5FIEg` text tag=None name=None pkg=None slot=None children=None
  - `qAcThqFGvMbu5lzhtPxSk` component tag=None name=so-button-tertiary pkg=None slot=None children=['aXIIspq62lDJhdOn1WNvh'] style=['width', 'height', 'padding-top', 'padding-left', 'padding-right', 'padding-bottom', 'background-color'] variants=2:['state', 'state']
  - `t-v4l4RjxvD5F4M-7Dk-j` text tag=None name=None pkg=None slot=None children=None

### `so-tooltip`
- attrs: ['open', 'disable-hoverable-content']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onOpenChange'] | contexts: [] | onLoad: True
  - `root` component tag=None name=sc-tooltip-root pkg=sparkcore slot=None children=['UG8KFtFxGFS95EZ4dMxYT', 'nS2agTda5a9VQBvH6ZX2e'] attrs=['open', 'delay-duration', 'disable-hoverable-content'] events=['onOpenChange']
  - `Quw7nR6hflO7rsq8M8Qbn` component tag=None name=sc-tooltip-content pkg=sparkcore slot=None children=['p8ZD1pweaxOXqiYD4k3cz', 'xKIA4idjubGhwjmjT4WLw'] attrs=['side', 'align', 'side-offset', 'arrow-padding', 'collision-padding'] style=['color', 'scale', 'width', 'opacity', 'padding-top', 'border-color', 'border-style', 'border-width', 'padding-left', 'border-radius'] variants=7:['open', 'top-in', 'top-out', 'bottom-in', 'bottom-out', 'open-transition']
  - `UG8KFtFxGFS95EZ4dMxYT` component tag=None name=sc-tooltip-trigger pkg=sparkcore slot=None children=['_ZkgaIwdd6jl9ApCUsKyo']
  - `_ZkgaIwdd6jl9ApCUsKyo` slot tag=None name=trigger pkg=None slot=None children=[]
  - `aZvxFFp3IDiBT9Bxk1K1W` element tag=span name=None pkg=None slot=None children=[] style=['width', 'height', 'rotate', 'display', 'translate', 'flex-direction', 'background-color', 'border-right-color', 'border-right-style', 'border-right-width']
  - `nS2agTda5a9VQBvH6ZX2e` component tag=None name=sc-tooltip-portal pkg=sparkcore slot=None children=['Quw7nR6hflO7rsq8M8Qbn']
  - `p8ZD1pweaxOXqiYD4k3cz` component tag=None name=sc-tooltip-arrow pkg=sparkcore slot=None children=['aZvxFFp3IDiBT9Bxk1K1W']
  - `xKIA4idjubGhwjmjT4WLw` slot tag=None name=content pkg=None slot=None children=[]

### `so-avatar`
- attrs: ['alt', 'src', 'name', 'size']
- vars: ['_DEFAULTS'] | formulas(key:name:exposed): [('gyrPLW', 'initials', None), ('xFCWfc', 'size', None)] | workflows: [] | events: [] | contexts: [] | onLoad: True
  - `root` element tag=div name=None pkg=None slot=None children=['gfOKIPevWUcei5hwOuANf'] style=['width', 'height'] customProps=['--size']
  - `-kWssftQUD5dG7_tYJA_M` component tag=None name=sc-avatar-fallback pkg=sparkcore slot=None children=['-lbpD1WXMiBQTi3K-fR0s'] style=['color', 'width', 'height', 'font-size', 'align-items', 'font-family', 'font-weight', '-ms-user-select', 'justify-content', '-moz-user-select']
  - `-lbpD1WXMiBQTi3K-fR0s` text tag=None name=None pkg=None slot=None children=None
  - `8oDE1GFsZrzlgcWEPZGvY` component tag=None name=sc-avatar-image pkg=sparkcore slot=None children=[] attrs=['alt', 'src'] style=['width', 'height', 'pointer-events']
  - `gfOKIPevWUcei5hwOuANf` component tag=None name=sc-avatar-root pkg=sparkcore slot=None children=['8oDE1GFsZrzlgcWEPZGvY', '-kWssftQUD5dG7_tYJA_M'] style=['width', 'height', 'overflow-x', 'overflow-y', 'align-items', 'border-color', 'border-style', 'border-width', 'border-radius', 'justify-content']

### `so-field`
- attrs: ['value', 'required', 'default-value']
- vars: ['value', 'inputId', 'isFocused', 'descriptionIds'] | formulas(key:name:exposed): [('1c9kdN', 'inputId', True), ('Bj5uWr', 'descriptionIds', True), ('EzaXLA', 'value', True), ('WQB5-8', 'isRequired', True), ('kgbkQC', 'isFocused', True), ('qUm4DY', 'isControlled', None)] | workflows: ['-HaJyK', '6bC01A', 'Hw4TZT', '_LMEWt', 'n7_G0F', 'yMaJhu'] | events: ['onChange', 'onInput'] | contexts: [] | onLoad: False
  - `root` element tag=div name=None pkg=None slot=None children=['vvHriTK9YUNxVsHNzVahF'] style=['width']
  - `vvHriTK9YUNxVsHNzVahF` slot tag=None name=None pkg=None slot=None children=[]

### `so-field-label`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: ['so-field'] | onLoad: False
  - `root` element tag=label name=None pkg=None slot=None children=['4yi0C_LuPUQssFsYFNy7h'] attrs=['for'] style=['color', 'width', 'font-size', 'font-family', 'font-weight', 'line-height', 'padding-bottom']
  - `4yi0C_LuPUQssFsYFNy7h` slot tag=None name=None pkg=None slot=None children=[]

### `so-separator`
- attrs: ['decorative', 'orientation']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-separator-root pkg=sparkcore slot=None children=[] attrs=['decorative', 'orientation'] style=['background-color']

### `so-progress-bar`
- attrs: ['value', 'max-value', 'aria-label']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-progress-bar-root pkg=sparkcore slot=None children=['E9jBZAZ6dfKY_vWJ6O4c2'] attrs=['value', 'max-value', 'aria-label'] style=['width', 'height', 'border-radius', 'background-color']
  - `E9jBZAZ6dfKY_vWJ6O4c2` component tag=None name=sc-progress-bar-indicator pkg=sparkcore slot=None children=[] style=['height', 'transition', 'border-radius', 'background-color']

### `so-toolbar`
- attrs: ['aria-label']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-toolbar pkg=sparkcore slot=None children=['jaaAPJmJVxewE2wBlMwa3'] attrs=['aria-label', 'orientation'] style=['gap', 'width', 'flex-wrap', 'padding-top', 'border-color', 'border-style', 'border-width', 'padding-left', 'border-radius', 'padding-right']
  - `jaaAPJmJVxewE2wBlMwa3` slot tag=None name=None pkg=None slot=None children=[]

### `so-badge`
- attrs: ['size', 'color']
- vars: ['_DEFAULT'] | formulas(key:name:exposed): [('5BwbTJ', 'color', None), ('Mm0p20', 'size', None), ('O-jedA', 'height', None)] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=span name=None pkg=None slot=None children=['l8I0AcPQKlPNBzTXot8IK'] style=['gap', 'color', 'width', 'height', 'display', 'font-size', 'align-items', 'font-family', 'font-weight', 'border-color'] customProps=['--color', '--height', '--color-bg', '--font-size', '--color-border', '--padding-horizontal']
  - `l8I0AcPQKlPNBzTXot8IK` slot tag=None name=None pkg=None slot=None children=['yc0-MBS-dBtM50eLW1K_3']
  - `yc0-MBS-dBtM50eLW1K_3` text tag=None name=None pkg=None slot=None children=None

### `so-spinner`
- attrs: ['size', 'color']
- vars: ['_DEFAULTS', '_STANDARD_COLORS'] | formulas(key:name:exposed): [('JVaU5z', 'color', None)] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=div name=None pkg=None slot=None children=['FM4iqSqylY8hBDRtTyxAh', '6uISs67ZsV1x7y_zn7TKY', 'SeCKPgTLaRRDoK96SqaQf'] style=['width', 'height', 'animation', 'border-radius'] customProps=['--size', '--color']
  - `6uISs67ZsV1x7y_zn7TKY` element tag=div name=None pkg=None slot=None children=[] style=['width', 'height', 'position', 'border-color', 'border-style', 'border-width', 'border-radius', 'border-top-color', 'border-top-style', 'border-top-width']
  - `FM4iqSqylY8hBDRtTyxAh` element tag=div name=None pkg=None slot=None children=[] style=['width', 'height', 'opacity', 'position', 'border-color', 'border-style', 'border-width', 'border-radius']
  - `SeCKPgTLaRRDoK96SqaQf` element tag=style name=None pkg=None slot=None children=['s-ChQowv0H9d6NGjarffS']
  - `s-ChQowv0H9d6NGjarffS` text tag=None name=None pkg=None slot=None children=None

### `so-skeleton`
- attrs: ['show']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=div name=None pkg=None slot=None children=['J_UDI-Pu2261sDHzaqZwA', 'KSkH8jnqtBY0hIQ4bdJzY', 'NxdAB_Am6aSlDIkJm4v1w']
  - `J_UDI-Pu2261sDHzaqZwA` element tag=style name=None pkg=None slot=None children=['Oq3GHfIDtYL8csMYugg_M']
  - `KSkH8jnqtBY0hIQ4bdJzY` slot tag=None name=None pkg=None slot=None children=[]
  - `NxdAB_Am6aSlDIkJm4v1w` element tag=span name=None pkg=None slot=None children=['pLAXDGzOEAmqlt4IWG6zY'] attrs=['tabindex', 'aria-hidden'] style=['width', 'cursor', 'height', 'display', 'position', 'overflow-x', 'overflow-y', 'user-select', 'border-radius', 'flex-direction'] condition=<formula>
  - `Oq3GHfIDtYL8csMYugg_M` text tag=None name=None pkg=None slot=None children=None
  - `pLAXDGzOEAmqlt4IWG6zY` element tag=span name=None pkg=None slot=None children=[] style=['width', 'height', 'animation'] customProps=['--animation']

### `so-heading-1`
- attrs: ['id', 'size', 'trim', 'truncate']
- vars: ['_DEFAULTS'] | formulas(key:name:exposed): [('DESmou', 'trim', None), ('E1r8mM', 'lineHeight', None), ('jeycW1', 'fontSize', None), ('pWNWei', 'size', None)] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=h1 name=None pkg=None slot=None children=['6tZj5TYWN0saT5n9MocT_'] attrs=['id'] classes=['clamped', 'truncated'] style=['color', 'width', 'font-size', 'margin-top', 'font-family', 'font-weight', 'line-height', 'white-space', 'margin-bottom', 'letter-spacing'] variants=2:['truncated', 'clamped'] customProps=['--font-size', '--margin-top', '--clamp-lines', '--line-height', '--margin-bottom', '--letter-spacing']
  - `5K3vTctItkLrK8_1509yY` text tag=None name=None pkg=None slot=None children=None
  - `6tZj5TYWN0saT5n9MocT_` slot tag=None name=None pkg=None slot=None children=['5K3vTctItkLrK8_1509yY']

### `so-text`
- attrs: ['id', 'size', 'trim', 'truncate']
- vars: ['_DEFAULTS'] | formulas(key:name:exposed): [('DESmou', 'trim', None), ('E1r8mM', 'lineHeight', None), ('jeycW1', 'fontSize', None), ('pWNWei', 'size', None)] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=span name=None pkg=None slot=None children=['6tZj5TYWN0saT5n9MocT_'] attrs=['id'] classes=['clamped', 'truncated'] style=['color', 'display', 'font-size', 'margin-top', 'font-family', 'font-weight', 'line-height', 'white-space', 'margin-bottom', 'letter-spacing'] variants=2:['truncated', 'clamped'] customProps=['--font-size', '--margin-top', '--clamp-lines', '--line-height', '--margin-bottom', '--letter-spacing']
  - `5K3vTctItkLrK8_1509yY` text tag=None name=None pkg=None slot=None children=None
  - `6tZj5TYWN0saT5n9MocT_` slot tag=None name=None pkg=None slot=None children=['5K3vTctItkLrK8_1509yY']

### `button-icon`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=span name=None pkg=None slot=None children=['2afzJ0CUCGOLr4t1vpHk9'] style=['color', 'width', 'height', 'font-size', 'font-family', 'font-weight']
  - `2afzJ0CUCGOLr4t1vpHk9` slot tag=None name=None pkg=None slot=None children=[]

### `so-link-button`
- attrs: ['id', 'rel', 'href', 'title', 'target', 'disabled', 'prerender', 'aria-label']
- vars: ['_DEFAULTS', 'isPressed'] | formulas(key:name:exposed): [] | workflows: ['E9MecD'] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=a name=None pkg=None slot=None children=['6tZj5TYWN0saT5n9MocT_'] attrs=['id', 'rel', 'href', 'title', 'target', 'aria-label', 'aria-disabled', 'data-prerender'] events=['click', 'pointerup', 'pointerdown'] classes=['pressed', 'disabled'] style=['gap', 'color', 'width', 'cursor', 'height', 'font-size', 'overflow-x', 'overflow-y', 'transition', 'align-items'] variants=4:['state', 'state', 'pressed', 'disabled']
  - `5K3vTctItkLrK8_1509yY` text tag=None name=None pkg=None slot=None children=None
  - `6tZj5TYWN0saT5n9MocT_` slot tag=None name=None pkg=None slot=None children=['5K3vTctItkLrK8_1509yY']
