# Rubies HeroUI RN Architecture — extracted recipes

Source: `nordcraft-export-rubiesheroui-rn-architecture (2).json` ("Rubies x Hero UI app", 96 project components + sparkcore package 217, theme 550 tokens). Generated node dumps; IDs are example-specific, names/packages/slots/attrs are the contract.

### `HomePage`
- attrs: []
- vars: ['stage'] | formulas(key:name:exposed): [] | workflows: ['enterApp', 'finishSplash'] | events: [] | contexts: [] | onLoad: True
  - `root` component tag=None name=sc-provider pkg=sparkcore slot=None children=['splashStage', 'welcome', 'appShell']
  - `welcome` component tag=None name=Welcome pkg=None slot=None children=[] events=['onEnterApp'] condition=<formula>
  - `appShell` component tag=None name=AppShell pkg=None slot=None children=[] condition=<formula>
  - `splashStage` element tag=main name=None pkg=None slot=None children=['splashScreen'] attrs=['aria-label'] style=['color', 'height', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction'] condition=<formula>
  - `splashScreen` component tag=None name=SplashScreen pkg=None slot=None children=[]

### `AppShell`
- attrs: []
- vars: ['activeTab', 'isChatThreadOpen'] | formulas(key:name:exposed): [] | workflows: ['setActiveTab'] | events: ['onNewChat'] | contexts: [] | onLoad: False
  - `root` element tag=div name=None pkg=None slot=None children=['snackbarHost', 'newChatFab'] style=['color', 'width', 'height', 'display', 'overflow', 'position', 'font-size', 'isolation']
  - `appsStep` component tag=None name=nx-spa-step pkg=None slot=None children=['appsView'] attrs=['step', 'current-step'] style=['flex', 'width', 'height', 'overflow', 'min-width', 'min-height']
  - `appsView` component tag=None name=AppsView pkg=None slot=spa children=[]
  - `chatStep` component tag=None name=nx-spa-step pkg=None slot=None children=['chatView'] attrs=['step', 'current-step'] style=['flex', 'width', 'height', 'overflow', 'min-width', 'min-height']
  - `chatView` component tag=None name=ChatView pkg=None slot=spa children=[] events=['onConversationVisibility']
  - `moneyStep` component tag=None name=nx-spa-step pkg=None slot=None children=['moneyView'] attrs=['step', 'current-step'] style=['flex', 'width', 'height', 'overflow', 'min-width', 'min-height']
  - `moneyView` component tag=None name=MoneyView pkg=None slot=spa children=[] attrs=['balance-kobo', 'transactions', 'balance-whole']
  - `navigation` component tag=None name=AppNavigation pkg=None slot=None children=[] attrs=['active-tab'] events=['onTabChange'] style=['left', 'right', 'bottom', 'z-index', 'position'] condition=<formula>
  - `newChatFab` component tag=None name=NewChatFAB pkg=None slot=None children=[] attrs=['accessibilityLabel'] events=['onClick'] condition=<formula>
  - `snackbarHost` component tag=None name=SnackbarHost pkg=None slot=None children=['statusHeader', 'featureContent', 'navigation']
  - `statusHeader` component tag=None name=StatusHeader pkg=None slot=None children=[] attrs=['time', 'level', 'is-charging']
  - `featureContent` element tag=main name=None pkg=None slot=None children=['chatStep', 'moneyStep', 'appsStep'] classes=['chat-scroll-layout'] style=['flex', 'color', 'display', 'font-size', 'min-height', 'overflow-y', 'font-family', 'font-weight'] variants=1

### `AppNavigation`
- attrs: ['active-tab']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onTabChange'] | contexts: [] | onLoad: False
  - `root` element tag=nav name=None pkg=None slot=None children=['backdropFade', 'chatButton', 'moneyButton', 'appsButton'] attrs=['aria-label'] style=['color', 'display', 'padding', 'z-index', 'position', 'font-size', 'align-items', 'flex-shrink']
  - `appsButton` element tag=button name=None pkg=None slot=None children=['appsIconFill', 'appsIconLine'] attrs=['type', 'aria-label', 'aria-current'] events=['click'] style=['gap', 'color', 'border', 'cursor', 'display', 'z-index', 'position', 'font-size'] variants=2
  - `chatButton` element tag=button name=None pkg=None slot=None children=['chatIconFill', 'chatIconLine'] attrs=['type', 'aria-label', 'aria-current'] events=['click'] style=['gap', 'color', 'border', 'cursor', 'display', 'z-index', 'position', 'font-size'] variants=2
  - `moneyButton` element tag=button name=None pkg=None slot=None children=['moneyIconFill', 'moneyIconLine'] attrs=['type', 'aria-label', 'aria-current'] events=['click'] style=['gap', 'color', 'border', 'cursor', 'display', 'z-index', 'position', 'font-size'] variants=2
  - `appsIconFill` component tag=None name=icon-apps-fill pkg=None slot=None children=[] style=['width', 'height'] condition=<formula>
  - `appsIconLine` component tag=None name=icon-apps-line pkg=None slot=None children=[] style=['width', 'height'] condition=<formula>
  - `backdropFade` component tag=None name=BackdropFade pkg=None slot=None children=[] attrs=['edge']
  - `chatIconFill` component tag=None name=icon-chat-fill pkg=None slot=None children=[] style=['width', 'height'] condition=<formula>
  - `chatIconLine` component tag=None name=icon-chat-line pkg=None slot=None children=[] style=['width', 'height'] condition=<formula>
  - `moneyIconFill` component tag=None name=icon-money-fill pkg=None slot=None children=[] style=['width', 'height'] condition=<formula>
  - `moneyIconLine` component tag=None name=icon-money-line pkg=None slot=None children=[] style=['width', 'height'] condition=<formula>

### `nx-spa-step`
- attrs: ['step', 'current-step']
- vars: ['animate'] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: True
  - `root` element tag=div name=None pkg=None slot=None children=['Z3CLfXH17kLq9_ejOXyli'] classes=['fade-in'] style=['scale', 'width', 'opacity', 'translate', 'min-height', 'overflow-y', 'transition', 'align-items'] variants=1 condition=<formula>
  - `Z3CLfXH17kLq9_ejOXyli` element tag=div name=None pkg=None slot=None children=['dz_q-iETZGW-n520tGcZf'] style=['flex', 'color', 'width', 'display', 'z-index', 'position', 'font-size', 'min-height']
  - `dz_q-iETZGW-n520tGcZf` slot tag=None name=spa pkg=None slot=None children=[]

### `Button`
- attrs: ['id', 'size', 'type', 'label', 'variant', 'disabled', 'full-width', 'isDisabled', 'isIconOnly', 'feedbackVariant', 'accessibilityLabel', 'is-loading', 'loading-label']
- vars: [] | formulas(key:name:exposed): [('btnBg', None, None), ('btnFg', None, None), ('btnGap', None, None), ('btnSize', None, None), ('btnWidth', None, None), ('btnBorder', None, None), ('btnHeight', None, None), ('btnVariant', None, None), ('btnFontSize', None, None), ('btnPaddingX', None, None), ('btnBgPressed', None, None), ('isBtnDisabled', None, None), ('btnActiveScale', None, None), ('btnBorderWidth', None, None), ('displayLabel', None, None), ('btnDisabledOpacity', None, None)] | workflows: [] | events: ['onPress', 'onClick'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-button pkg=sparkcore slot=None children=['leftIcon', 'spinner', 'slotNode', 'rightIcon'] attrs=['id', 'type', 'disabled', 'aria-label'] events=['onClick'] style=['gap', 'color', 'width', 'cursor', 'height', 'display', 'outline', 'overflow'] variants=3 customProps=['--btn-bg', '--btn-fg', '--btn-px', '--btn-gap', '--btn-width', '--btn-border', '--btn-height', '--btn-font-size', '--btn-bg-pressed', '--btn-active-scale']
  - `leftIcon` slot tag=None name=left pkg=None slot=None children=[]
  - `slotNode` slot tag=None name=None pkg=None slot=None children=['labelWrap'] condition=<formula>
  - `rightIcon` slot tag=None name=right pkg=None slot=None children=[]
  - `defaultLabel` text tag=None name=None pkg=None slot=None children=None
  - `spinner` element tag=span name=None pkg=None slot=None children=[] attrs=['aria-hidden'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display', 'width', 'height'] variants=1 condition=<formula>
  - `labelWrap` element tag=span name=None pkg=None slot=None children=['defaultLabel'] attrs=['aria-busy', 'aria-live'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display']

### `IconButton`
- attrs: ['id', 'size', 'type', 'variant', 'disabled', 'accessibilityLabel']
- vars: [] | formulas(key:name:exposed): [('iconButtonBg', None, None), ('iconButtonFg', None, None), ('iconButtonSize', None, None), ('iconButtonHoverBg', None, None), ('iconButtonVariant', None, None), ('iconButtonIconSize', None, None)] | workflows: [] | events: ['onPress', 'onClick'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-button pkg=sparkcore slot=None children=['iconWrap'] attrs=['id', 'type', 'disabled', 'aria-label'] events=['onClick'] style=['color', 'width', 'border', 'cursor', 'height', 'display', 'padding', 'font-size'] variants=4 customProps=['--icon-button-bg', '--icon-button-fg', '--icon-button-size', '--icon-button-hover-bg', '--icon-button-icon-size']
  - `iconSlot` slot tag=None name=icon pkg=None slot=None children=['defaultIcon']
  - `iconWrap` element tag=span name=None pkg=None slot=None children=['iconSlot'] style=['color', 'width', 'height', 'display', 'font-size', 'align-items', 'flex-shrink', 'font-family']
  - `defaultIcon` element tag=svg name=None pkg=None slot=None children=['defaultIconPath'] attrs=['viewBox', 'focusable', 'aria-hidden'] style=['color', 'width', 'height', 'display']
  - `defaultIconPath` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'fill']

### `BottomSheet`
- attrs: ['open', 'modal', 'title', 'show-add', 'show-back', 'show-more', 'expandable', 'dismissible', 'labelled-by', 'show-header', 'default-snap', 'described-by', 'triggerLabel', 'close-position', 'show-button-area', 'primaryActionLabel']
- vars: ['snap', 'titleId', 'scrollTop', 'dragOffset', 'dragStartY', 'isDragging', 'wasDragged', 'dragFromContent'] | formulas(key:name:exposed): [('dragUp', None, None), ('isFull', None, None), ('dragDown', None, None), ('labelledBy', None, None), ('sheetHeight', None, None), ('sheetBaseHeight', None, None)] | workflows: ['dragEnd', 'dragMove', 'dragStart', 'trackScroll', 'toggleExpand', 'handleConfirm', 'contentTouchMove', 'handleOpenChange', 'contentTouchStart'] | events: ['onConfirm', 'onOpenChange', 'onBack', 'onAdd', 'onMore'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-bottom-sheet-root pkg=sparkcore slot=None children=['sheetTrigger', 'sheetPortal'] attrs=['open'] events=['onOpenChange']
  - `addBtn` element tag=button name=None pkg=None slot=None children=['addIcon'] attrs=['type', 'aria-label'] events=['click'] style=['color', 'width', 'border', 'cursor', 'height', 'display', 'padding', 'font-size'] variants=3 condition=<formula>
  - `addIcon` element tag=svg name=None pkg=None slot=None children=['addIconPath'] attrs=['fill', 'width', 'height', 'viewBox', 'aria-hidden']
  - `backBtn` element tag=button name=None pkg=None slot=None children=['backIcon'] attrs=['type', 'aria-label'] events=['click'] style=['color', 'width', 'border', 'cursor', 'height', 'display', 'padding', 'font-size'] variants=3 condition=<formula>
  - `moreBtn` element tag=button name=None pkg=None slot=None children=['moreIcon'] attrs=['type', 'aria-label'] events=['click'] style=['color', 'width', 'border', 'cursor', 'height', 'display', 'padding', 'font-size'] variants=3 condition=<formula>
  - `backIcon` element tag=svg name=None pkg=None slot=None children=['backIconPath'] attrs=['fill', 'width', 'height', 'viewBox', 'aria-hidden']
  - `moreIcon` element tag=svg name=None pkg=None slot=None children=['moreIconPath'] attrs=['fill', 'width', 'height', 'viewBox', 'aria-hidden']
  - `closeLeft` component tag=None name=sc-bottom-sheet-close pkg=sparkcore slot=None children=['closeLeftBtn'] condition=<formula>
  - `buttonArea` element tag=footer name=None pkg=None slot=None children=['buttonAreaSlot'] style=['gap', 'color', 'display', 'padding', 'font-size', 'flex-shrink', 'font-family', 'font-weight'] condition=<formula>
  - `grabHandle` element tag=button name=None pkg=None slot=None children=['XI-SD3LjRnDHUjDDhcULn'] attrs=['type', 'aria-label', 'aria-expanded'] events=['click', 'pointerup', 'pointerdown', 'pointermove', 'pointercancel'] style=['color', 'width', 'border', 'cursor', 'height', 'display', 'padding', 'font-size'] variants=2 condition=<formula>
  - `headerLeft` element tag=div name=None pkg=None slot=None children=['backBtn', 'closeLeft', 'headerLeftSlot'] style=['gap', 'color', 'display', 'font-size', 'min-width', 'align-items', 'font-family', 'font-weight']
  - `sheetClose` component tag=None name=sc-bottom-sheet-close pkg=sparkcore slot=None children=['sheetCloseBtn'] condition=<formula>
  - `sheetTitle` element tag=h2 name=None pkg=None slot=None children=['sheetTitleText'] attrs=['id'] style=['color', 'margin', 'display', 'overflow', 'font-size', 'text-align', 'font-family', 'font-weight'] condition=<formula>
  - `addIconPath` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'stroke', 'stroke-width', 'stroke-linecap']
  - `headerRight` element tag=div name=None pkg=None slot=None children=['headerRightSlot', 'addBtn', 'moreBtn', 'sheetClose'] style=['gap', 'color', 'display', 'font-size', 'min-width', 'align-items', 'font-family', 'font-weight']
  - `sheetHeader` element tag=header name=None pkg=None slot=None children=['headerLeft', 'sheetTitle', 'headerRight'] style=['color', 'display', 'font-size', 'box-sizing', 'min-height', 'align-items', 'flex-shrink', 'font-family'] condition=<formula> customProps=['--control-bg', '--control-shadow']
  - `sheetPortal` component tag=None name=sc-bottom-sheet-portal pkg=sparkcore slot=None children=['sheetBackdrop', 'sheetContent']
  - `triggerSlot` slot tag=None name=trigger pkg=None slot=None children=['defaultTriggerBtn']
  - `backIconPath` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin']
  - `closeLeftBtn` component tag=None name=sc-button pkg=sparkcore slot=None children=['closeLeftIcon'] attrs=['type', 'aria-label'] style=['color', 'width', 'border', 'cursor', 'height', 'display', 'padding', 'font-size'] variants=3
  - `moreIconPath` element tag=path name=None pkg=None slot=None children=[] attrs=['d']
  - `sheetContent` component tag=None name=sc-bottom-sheet-content pkg=sparkcore slot=None children=['grabHandle', 'sheetHeader', 'headerExtraSlot', 'pAhmVi2hxGlnL1Dz9KI5X', 'buttonArea'] attrs=['disable-swipe', 'aria-labelled-by', 'aria-described-by'] events=['onEscapeKeydown'] style=['width', 'height', 'margin', 'display', 'overflow', 'max-width', 'transform', 'translate'] variants=4 customProps=['--ldsm-sheet-height', '--ldsm-sheet-drag-down']
  - `sheetTrigger` component tag=None name=sc-bottom-sheet-trigger pkg=sparkcore slot=None children=['triggerSlot']
  - `closeLeftIcon` element tag=svg name=None pkg=None slot=None children=['closeLeftIconPath'] attrs=['fill', 'width', 'height', 'viewBox', 'aria-hidden']
  - `sheetBackdrop` component tag=None name=sc-bottom-sheet-backdrop pkg=sparkcore slot=None children=[] style=['opacity', 'background'] variants=4
  - `sheetCloseBtn` component tag=None name=sc-button pkg=sparkcore slot=None children=['closeRightIcon'] attrs=['type', 'aria-label'] style=['color', 'width', 'border', 'cursor', 'height', 'display', 'padding', 'font-size'] variants=3
  - `buttonAreaSlot` slot tag=None name=button-area pkg=None slot=None children=['primaryActionBtn']
  - `closeRightIcon` element tag=svg name=None pkg=None slot=None children=['closeRightIconPath'] attrs=['fill', 'width', 'height', 'viewBox', 'aria-hidden']
  - `headerLeftSlot` slot tag=None name=header-left pkg=None slot=None children=[]
  - `sheetTitleText` text tag=None name=None pkg=None slot=None children=None
  - `contentScroller` element tag=div name=None pkg=None slot=None children=['aT_SSkMhbTlrdzEZdWoJx'] events=['scroll', 'touchend', 'touchmove', 'touchstart', 'touchcancel'] style=['flex', 'color', 'display', 'font-size', 'min-height', 'overflow-x', 'overflow-y', 'font-family']
  - `headerExtraSlot` slot tag=None name=header-extra pkg=None slot=None children=[]
  - `headerRightSlot` slot tag=None name=header-right pkg=None slot=None children=[]
  - `primaryActionBtn` component tag=None name=Button pkg=None slot=None children=[] attrs=['size', 'label', 'variant', 'full-width'] events=['onClick']
  - `closeLeftIconPath` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'stroke', 'stroke-width', 'stroke-linecap']
  - `defaultTriggerBtn` component tag=None name=Button pkg=None slot=None children=[] attrs=['label', 'variant']
  - `closeRightIconPath` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'stroke', 'stroke-width', 'stroke-linecap']
  - `XI-SD3LjRnDHUjDDhcULn` component tag=None name=sheetHandle pkg=None slot=None children=[]
  - `aT_SSkMhbTlrdzEZdWoJx` slot tag=None name=content pkg=None slot=None children=[]
  - `pAhmVi2hxGlnL1Dz9KI5X` component tag=None name=sc-bottom-sheet-scroll-area pkg=sparkcore slot=None children=['contentScroller'] style=['flex', 'display', 'overflow', 'min-height', 'flex-direction']

### `RubiesBottomSheet`
- attrs: ['open', 'title']
- vars: ['titleId', 'localOpen'] | formulas(key:name:exposed): [('isOpen', None, None), ('dialogTitle', None, None), ('isControlled', None, None)] | workflows: ['setOpen'] | events: ['onOpenChange'] | contexts: [] | onLoad: False
  - `body` component tag=None name=sc-bottom-sheet-scroll-area pkg=sparkcore slot=None children=['contentSlot'] style=['min-height', 'overscroll-behavior']
  - `root` component tag=None name=sc-bottom-sheet-root pkg=sparkcore slot=None children=['trigger', 'portal'] attrs=['open'] events=['onOpenChange']
  - `close` component tag=None name=sc-bottom-sheet-close pkg=sparkcore slot=None children=['s7bL_ExBA0tKiPsgZuuDV']
  - `sheet` component tag=None name=sc-bottom-sheet-content pkg=sparkcore slot=None children=['topBar', 'body'] attrs=['aria-labelled-by'] events=['onEscapeKeydown'] style=['color', 'width', 'display', 'max-width', 'translate', 'box-shadow', 'box-sizing', 'max-height'] variants=6
  - `handle` component tag=None name=sheetHandle pkg=None slot=None children=[] style=['top', 'position', 'transform', 'pointer-events', 'inset-inline-start']
  - `portal` component tag=None name=sc-bottom-sheet-portal pkg=sparkcore slot=None children=['backdrop', 'sheet']
  - `topBar` element tag=div name=None pkg=None slot=None children=['handle', 'close'] style=['color', 'display', 'padding', 'position', 'font-size', 'align-items', 'flex-shrink', 'font-family']
  - `trigger` component tag=None name=sc-bottom-sheet-trigger pkg=sparkcore slot=None children=['triggerSlot']
  - `backdrop` component tag=None name=sc-bottom-sheet-backdrop pkg=sparkcore slot=None children=[] style=['opacity', 'background-color'] variants=5
  - `contentSlot` slot tag=None name=content pkg=None slot=None children=[]
  - `triggerSlot` slot tag=None name=trigger pkg=None slot=None children=['fallbackTrigger']
  - `fallbackTrigger` component tag=None name=Button pkg=None slot=None children=[] attrs=['label', 'variant']
  - `s7bL_ExBA0tKiPsgZuuDV` component tag=None name=Button pkg=None slot=None children=[] attrs=['size', 'variant', 'isIconOnly', 'accessibilityLabel']

### `so-bottom-sheet`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-bottom-sheet-root pkg=sparkcore slot=None children=['j3OWVESgOMY-6Esim7YW4', 'dZs6vLpA4drQMSodsQJXO']
  - `Fz0SnCgYKHqxgTahIVqYH` slot tag=None name=trigger pkg=None slot=None children=[]
  - `QS_7ELRgrVeXBoQZzU3UC` component tag=None name=sc-bottom-sheet-backdrop pkg=sparkcore slot=None children=[] style=['opacity', 'background-color'] variants=3
  - `dZs6vLpA4drQMSodsQJXO` component tag=None name=sc-bottom-sheet-portal pkg=sparkcore slot=None children=['QS_7ELRgrVeXBoQZzU3UC', 'wejRK5clZ1v3jNW65oAJX']
  - `j3OWVESgOMY-6Esim7YW4` component tag=None name=sc-bottom-sheet-trigger pkg=sparkcore slot=None children=['Fz0SnCgYKHqxgTahIVqYH']
  - `wejRK5clZ1v3jNW65oAJX` slot tag=None name=content pkg=None slot=None children=[]

### `SnackbarHost`
- attrs: ['bottom-offset']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onAction'] | contexts: [] | onLoad: False
  - `root` component tag=None name=sc-toast-provider pkg=sparkcore slot=None children=['contentSlot', 'toastPortal'] attrs=['duration', 'swipe-directions'] style=['flex', 'width', 'display', 'min-height', 'flex-direction']
  - `snackbar` component tag=None name=Snackbar pkg=None slot=None children=[] events=['onAction']
  - `contentSlot` slot tag=None name=None pkg=None slot=None children=[]
  - `toastPortal` component tag=None name=sc-toast-portal pkg=sparkcore slot=None children=['toastRegion'] style=['inset', 'width', 'border', 'height', 'margin', 'padding', 'overflow', 'background']
  - `toastRegion` component tag=None name=sc-toast-region pkg=sparkcore slot=None children=['snackbar'] attrs=['spacing', 'aria-label'] style=['left', 'right', 'width', 'bottom', 'margin', 'padding', 'max-width', 'box-sizing'] customProps=['--snackbar-bottom']

### `Snackbar`
- attrs: ['href', 'title', 'leading', 'trailing', 'avatar-name', 'description', 'action-label']
- vars: [] | formulas(key:name:exposed): [('baseId', None, None), ('inHost', None, None), ('oneLine', None, None), ('hasTitle', None, None), ('linkHref', None, None), ('titleText', None, None), ('toastData', None, None), ('avatarName', None, None), ('actionLabel', None, None), ('leadingType', None, None), ('trailingType', None, None), ('hasDescription', None, None), ('descriptionText', None, None)] | workflows: [] | events: ['onAction'] | contexts: ['sparkcore/sc-toast-data'] | onLoad: False
  - `body` element tag=div name=None pkg=None slot=None children=['leadingAvatar', 'leadingIcon', 'textBlock', 'actionButton', 'arrowLink'] classes=['one-line'] style=['gap', 'color', 'width', 'display', 'padding', 'font-size', 'background', 'box-shadow'] variants=1
  - `root` component tag=None name=sc-toast-content pkg=sparkcore slot=None children=['body'] attrs=['aria-labelled-by', 'aria-described-by'] style=['width', 'pointer-events']
  - `iconBar` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'stroke', 'stroke-width', 'stroke-linecap']
  - `iconDot` element tag=circle name=None pkg=None slot=None children=[] attrs=['r', 'cx', 'cy', 'fill']
  - `arrowSvg` element tag=svg name=None pkg=None slot=None children=['arrowPath'] attrs=['fill', 'width', 'height', 'viewBox', 'aria-hidden']
  - `arrowLink` element tag=a name=None pkg=None slot=None children=['arrowSvg'] attrs=['href', 'aria-label'] events=['click'] style=['color', 'width', 'height', 'display', 'font-size', 'align-items', 'flex-shrink', 'font-family'] variants=2 condition=<formula>
  - `arrowPath` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin']
  - `textBlock` element tag=div name=None pkg=None slot=None children=['titleLine', 'descriptionLine'] style=['gap', 'flex', 'color', 'display', 'font-size', 'min-width', 'font-family', 'font-weight']
  - `titleLine` element tag=p name=None pkg=None slot=None children=['titleTextNode'] attrs=['id'] style=['color', 'margin', 'display', 'overflow', 'font-size', 'font-family', 'font-weight', 'line-height'] condition=<formula>
  - `iconCircle` element tag=circle name=None pkg=None slot=None children=[] attrs=['r', 'cx', 'cy', 'stroke', 'stroke-width']
  - `leadingIcon` element tag=svg name=None pkg=None slot=None children=['iconCircle', 'iconBar', 'iconDot'] attrs=['fill', 'width', 'height', 'viewBox', 'aria-hidden'] style=['flex-shrink'] condition=<formula>
  - `actionButton` component tag=None name=Button pkg=None slot=None children=[] attrs=['size', 'label', 'variant'] events=['onPress'] style=['color', 'flex-shrink', 'background-color'] condition=<formula>
  - `leadingAvatar` component tag=None name=Avatar pkg=None slot=None children=[] attrs=['alt', 'name', 'size'] style=['flex-shrink'] condition=<formula>
  - `titleTextNode` text tag=None name=None pkg=None slot=None children=None
  - `descriptionLine` element tag=p name=None pkg=None slot=None children=['descriptionTextNode'] attrs=['id'] classes=['one-line'] style=['color', 'margin', 'display', 'overflow', 'font-size', 'font-family', 'font-weight', 'line-height'] variants=1 condition=<formula>
  - `descriptionTextNode` text tag=None name=None pkg=None slot=None children=None

### `TextField`
- attrs: ['id', 'name', 'type', 'label', 'variant', 'fullWidth', 'isInvalid', 'showLabel', 'isDisabled', 'isRequired', 'description', 'placeholder', 'autocomplete', 'defaultValue', 'errorMessage', 'accessibilityLabel', 'size', 'has-suffix', 'label-hidden']
- vars: ['text'] | formulas(key:name:exposed): [('inputId', None, None), ('hasError', None, None), ('hasDescription', None, None), ('inputAriaLabel', None, None), ('isFieldInvalid', None, None), ('showDescriptionSlot', None, None)] | workflows: ['handleChange', 'handleSubmit'] | events: ['onChange', 'onSubmit', 'onFocus', 'onBlur'] | contexts: [] | onLoad: True
  - `root` element tag=div name=None pkg=None slot=None children=['labelNode', 'controlWrap', 'descriptionNode', 'errorNode'] classes=['textfield', 'textfield--invalid', 'textfield--disabled', 'textfield--full-width'] style=['color', 'width', 'display', 'font-size', 'box-sizing', 'align-items', 'font-family', 'font-weight'] variants=2
  - `errorNode` component tag=None name=FieldError pkg=None slot=None children=[] attrs=['message', 'isVisible'] condition=<formula>
  - `inputNode` component tag=None name=Input pkg=None slot=None children=[] attrs=['id', 'name', 'type', 'value', 'variant', 'fullWidth', 'isInvalid', 'isDisabled', 'isRequired', 'placeholder', 'autocomplete', 'accessibilityLabel', 'size', 'has-suffix'] events=['onBlur', 'onEnter', 'onFocus', 'onChange']
  - `labelNode` component tag=None name=Label pkg=None slot=None children=[] attrs=['text', 'htmlFor', 'fullWidth', 'isInvalid', 'isDisabled', 'isRequired'] style=['margin-bottom', 'position', 'width', 'height', 'clip-path', 'overflow', 'white-space'] condition=<formula> customProps=['--tf-label-position', '--tf-label-size', '--tf-label-clip', '--tf-label-gap', '--tf-label-overflow', '--tf-label-wrap']
  - `descriptionNode` component tag=None name=Description pkg=None slot=None children=[] attrs=['text'] style=['margin-top'] condition=<formula>
  - `controlWrap` element tag=div name=None pkg=None slot=None children=['inputNode', 'suffixWrap'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display', 'position', 'width']
  - `suffixWrap` element tag=div name=None pkg=None slot=None children=['suffixSlot'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display', 'position', 'top'] condition=<formula>
  - `suffixSlot` slot tag=None name=suffix pkg=None slot=None children=[]

### `PhoneInput`
- attrs: ['id', 'name', 'type', 'value', 'variant', 'fullWidth', 'isInvalid', 'isDisabled', 'isReadOnly', 'isRequired', 'placeholder', 'autocomplete', 'country-code', 'accessibilityLabel', 'picker-mode', 'flag-url', 'country-name']
- vars: ['isDirty', 'localValue'] | formulas(key:name:exposed): [('inputBg', None, None), ('inputShadow', None, None), ('displayValue', None, None), ('inputBgHover', None, None), ('inputVariant', None, None)] | workflows: ['handleBlur', 'handleFocus', 'handleInput', 'handleKeyDown'] | events: ['onChange', 'onFocus', 'onBlur', 'onKeyDown', 'onEnter', 'onOpenCountryPicker'] | contexts: [] | onLoad: True
  - `root` element tag=div name=None pkg=None slot=None children=['xJpyiRMTayfblsV1XytvI', 'QD4hhxBtoq-cP5VmkzLhd', 'externalTrigger'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display', 'width', 'height']
  - `0exJqyO7OLgqeURGEtQUl` component tag=None name=sc-button pkg=sparkcore slot=trigger children=['xFC0UySjcCvyYdMPcHA48', 'MCxZe0vvDsJywYmqypE2A', 'TD0cTQVlgquaj9intac_9'] attrs=['aria-label'] style=['color', 'cursor', 'height', 'display', 'row-gap', 'font-size', 'background', 'column-gap']
  - `0fwd75rRnfA8t5IWyQBYL` element tag=rect name=None pkg=None slot=None children=[] attrs=['fill', 'width', 'height']
  - `1l6bUj2tNyPL3R4rDB1e1` element tag=rect name=None pkg=None slot=None children=[] attrs=['rx', 'fill', 'width', 'height']
  - `AGDnqkHwBvgNkB6FAWPCV` component tag=None name=PhoneSelectorContent pkg=None slot=content children=[] style=['flex', 'min-height']
  - `Abcq_ZDiZs9LTkQxoRMqZ` element tag=g name=None pkg=None slot=None children=['Ra09hcDDnnWF8azoKOPYC'] attrs=['clip-path']
  - `FVxqyjsnBBOz99GqJu9Xc` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin']
  - `GbOmurY3QtjCsM-9gadQp` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'fill']
  - `HcgPFyH_sFgvuRw1K3dqB` element tag=g name=None pkg=None slot=None children=['WdNbnw-aIi-hbfnaRD0vD', 'njBZ9p4m3oCW6VPCJWpQS', 'GbOmurY3QtjCsM-9gadQp'] attrs=['mask']
  - `Iy-pyE6OWZrJzP2HVknrN` component tag=None name=BottomSheet pkg=None slot=None children=['0exJqyO7OLgqeURGEtQUl', 'AGDnqkHwBvgNkB6FAWPCV'] attrs=['title', 'expandable']
  - `MCxZe0vvDsJywYmqypE2A` text tag=None name=None pkg=None slot=None children=None
  - `QD4hhxBtoq-cP5VmkzLhd` element tag=div name=None pkg=None slot=None children=['Iy-pyE6OWZrJzP2HVknrN'] style=['width', 'cursor', 'height', 'z-index', 'position', 'padding-top', 'padding-left', 'padding-right'] condition=<formula>
  - `Ra09hcDDnnWF8azoKOPYC` element tag=g name=None pkg=None slot=None children=['Xc0efwCenEl9OH52VBDBF', 'HcgPFyH_sFgvuRw1K3dqB'] attrs=['clip-path']
  - `TD0cTQVlgquaj9intac_9` element tag=svg name=None pkg=None slot=None children=['FVxqyjsnBBOz99GqJu9Xc'] attrs=['fill', 'width', 'xmlns', 'height', 'viewBox']
  - `TciX64nxWK1lxwkkz0BXZ` element tag=defs name=None pkg=None slot=None children=['hrCD4bjkxyH6BWt2Shu-P', 'lKtMAvVb3-WbRf3fZpHgr']
  - `WdNbnw-aIi-hbfnaRD0vD` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'fill']
  - `Xc0efwCenEl9OH52VBDBF` element tag=mask name=None pkg=None slot=None children=['bEHfQGyFfeJY6zu81p3Cl'] attrs=['x', 'y', 'id', 'style', 'width', 'height', 'maskUnits']
  - `bEHfQGyFfeJY6zu81p3Cl` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'fill']
  - `hrCD4bjkxyH6BWt2Shu-P` element tag=clipPath name=None pkg=None slot=None children=['1l6bUj2tNyPL3R4rDB1e1'] attrs=['id']
  - `lKtMAvVb3-WbRf3fZpHgr` element tag=clipPath name=None pkg=None slot=None children=['0fwd75rRnfA8t5IWyQBYL'] attrs=['id']
  - `njBZ9p4m3oCW6VPCJWpQS` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'fill']
  - `xFC0UySjcCvyYdMPcHA48` element tag=svg name=None pkg=None slot=None children=['Abcq_ZDiZs9LTkQxoRMqZ', 'TciX64nxWK1lxwkkz0BXZ'] attrs=['fill', 'width', 'xmlns', 'height', 'viewBox']
  - `xJpyiRMTayfblsV1XytvI` element tag=input name=None pkg=None slot=None children=[] attrs=['id', 'name', 'type', 'value', 'disabled', 'readonly', 'required', 'aria-label', 'placeholder', 'aria-invalid', 'autocomplete'] events=['blur', 'focus', 'input', 'keydown'] classes=['input', 'input--invalid', 'input--disabled', 'input--secondary', 'input--full-width'] style=['color', 'width', 'height', 'display', 'outline', 'font-size', 'min-width', 'appearance'] variants=10 customProps=['--input-bg', '--input-shadow', '--input-bg-hover']
  - `externalTrigger` element tag=button name=None pkg=None slot=None children=['externalFlag', 'externalCode', 'externalChevron'] attrs=['type', 'aria-label', 'aria-haspopup', 'disabled'] events=['click'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display', 'position', 'top'] variants=3 condition=<formula>
  - `externalFlag` element tag=img name=None pkg=None slot=None children=[] attrs=['alt', 'src', 'width', 'height'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display', 'width', 'height'] condition=<formula>
  - `externalCode` text tag=None name=None pkg=None slot=None children=None
  - `externalChevron` element tag=svg name=None pkg=None slot=None children=['externalChevronPath'] attrs=['fill', 'width', 'height', 'viewBox', 'aria-hidden']
  - `externalChevronPath` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin']

### `TactileKeypad`
- attrs: ['currency', 'maxAmount', 'actionLabel', 'initialValue']
- vars: ['amountStr'] | formulas(key:name:exposed): [('keys', None, None), ('hasDot', None, None), ('isZero', None, None), ('maxNum', None, None), ('decPart', None, None), ('intPart', None, None), ('amountNum', None, None), ('canAppend', None, None), ('nextValue', None, None), ('currencyText', None, None), ('displayAmount', None, None), ('amountFontSize', None, None)] | workflows: ['setMax', 'pressKey', 'quickAdd', 'backspace', 'submitPayment'] | events: ['onChange', 'onSubmit'] | contexts: [] | onLoad: False
  - `root` element tag=div name=None pkg=None slot=None children=['amountContainer', 'chipsRow', 'keypadGrid', 'submitRow'] style=['color', 'width', 'margin', 'display', 'font-size', 'max-width', 'box-sizing', 'align-items']
  - `chip1k` component tag=None name=Button pkg=None slot=None children=[] attrs=['size', 'label', 'variant'] events=['onPress']
  - `chip5k` component tag=None name=Button pkg=None slot=None children=[] attrs=['size', 'label', 'variant'] events=['onPress']
  - `chip10k` component tag=None name=Button pkg=None slot=None children=[] attrs=['size', 'label', 'variant'] events=['onPress']
  - `chipMax` component tag=None name=Button pkg=None slot=None children=[] attrs=['size', 'label', 'variant'] events=['onPress']
  - `backIcon` element tag=svg name=None pkg=None slot=None children=['backIconPath'] attrs=['fill', 'width', 'height', 'viewBox', 'focusable', 'aria-hidden'] style=['width', 'height', 'display'] condition=<formula>
  - `chipsRow` element tag=div name=None pkg=None slot=None children=['chip1k', 'chip5k', 'chip10k', 'chipMax'] style=['gap', 'color', 'width', 'display', 'font-size', 'font-family', 'font-weight', 'margin-bottom']
  - `currText` text tag=None name=None pkg=None slot=None children=None
  - `btnSubmit` component tag=None name=Button pkg=None slot=None children=[] attrs=['size', 'label', 'variant', 'disabled'] events=['onPress']
  - `keypadKey` component tag=None name=KeypadKey pkg=None slot=None children=['backIcon'] attrs=['label', 'show-label', 'accessible-label'] events=['onPress'] repeat=<formula>
  - `submitRow` element tag=div name=None pkg=None slot=None children=['btnSubmit'] style=['color', 'width', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `amountText` text tag=None name=None pkg=None slot=None children=None
  - `keypadGrid` element tag=div name=None pkg=None slot=None children=['keypadKey'] attrs=['role', 'aria-label'] style=['gap', 'color', 'width', 'display', 'font-size', 'font-family', 'font-weight', 'justify-items']
  - `backIconPath` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'fill']
  - `amountDisplay` element tag=span name=None pkg=None slot=None children=['amountText'] style=['color', 'display', 'font-size', 'transition', 'font-family', 'font-weight', 'flex-direction', 'letter-spacing'] customProps=['--amount-size']
  - `currencySymbol` element tag=span name=None pkg=None slot=None children=['currText'] style=['color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `amountContainer` element tag=div name=None pkg=None slot=None children=['currencySymbol', 'amountDisplay'] attrs=['role', 'aria-live', 'aria-atomic'] style=['gap', 'color', 'display', 'flex-wrap', 'font-size', 'max-width', 'margin-top', 'align-items']

### `KeypadKey`
- attrs: ['label', 'show-label', 'accessible-label']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onPress'] | contexts: [] | onLoad: False
  - `root` element tag=button name=None pkg=None slot=None children=['labelText', 'contentSlot'] attrs=['type', 'aria-label'] events=['click'] style=['color', 'width', 'cursor', 'height', 'margin', 'display', 'padding', 'font-size'] variants=3
  - `labelText` text tag=None name=None pkg=None slot=None children=None condition=<formula>
  - `contentSlot` slot tag=None name=None pkg=None slot=None children=[]

### `Avatar`
- attrs: ['alt', 'src', 'name', 'size', 'color', 'shape', 'fallback', 'is-online', 'isBordered']
- vars: [] | formulas(key:name:exposed): [('cleanAlt', None, None), ('cleanSrc', None, None), ('fontSize', None, None), ('initials', None, None), ('cleanName', None, None), ('colorSeed', None, None), ('nameWords', None, None), ('avatarSize', None, None), ('avatarShape', None, None), ('personWidth', None, None), ('useInitials', None, None), ('personHeight', None, None), ('accessibleLabel', None, None), ('avatarBackground', None, None), ('accessibleBaseName', None, None)] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=div name=None pkg=None slot=None children=['avatarRoot', 'onlineDot'] attrs=['role', 'aria-label', 'data-avatar-shape'] classes=['avatar', 'avatar--group', 'border--danger', 'avatar--outline', 'border--primary', 'border--success', 'border--warning', 'avatar--bordered'] style=['color', 'width', 'height', 'display', 'overflow', 'position', 'font-size', 'box-sizing'] variants=7 customProps=['--avatar-dim', '--avatar-background', '--avatar-person-width', '--avatar-person-height']
  - `avatarFb` component tag=None name=sc-avatar-fallback pkg=sparkcore slot=None children=['initialsWrap', 'personGlyph', 'groupGlyph'] style=['color', 'inset', 'width', 'height', 'display', 'position', 'font-size', 'align-items'] condition=<formula> customProps=['--avatar-font-size']
  - `avatarImg` component tag=None name=sc-avatar-image pkg=sparkcore slot=None children=[] attrs=['alt', 'src'] style=['inset', 'width', 'height', 'display', 'z-index', 'position', 'object-fit'] condition=<formula>
  - `groupPath` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'fill']
  - `onlineDot` element tag=span name=None pkg=None slot=None children=[] attrs=['aria-hidden'] style=['color', 'right', 'width', 'bottom', 'height', 'display', 'z-index', 'position'] condition=<formula>
  - `avatarRoot` component tag=None name=sc-avatar-root pkg=sparkcore slot=None children=['avatarImg', 'avatarFb', 'rubiesMark'] style=['color', 'width', 'height', 'display', 'overflow', 'position', 'align-items', 'flex-shrink']
  - `groupGlyph` element tag=svg name=None pkg=None slot=None children=['groupPath'] attrs=['viewBox', 'focusable', 'aria-hidden'] style=['color', 'width', 'height', 'display', 'flex-shrink'] condition=<formula>
  - `personPath` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'fill']
  - `rubiesMark` component tag=None name=RubiesLogoMark pkg=None slot=None children=[] style=['color', 'width', 'height', 'flex-shrink'] condition=<formula> customProps=['--color--component--segment-foreground']
  - `personGlyph` element tag=svg name=None pkg=None slot=None children=['personPath'] attrs=['viewBox', 'focusable', 'aria-hidden'] style=['color', 'width', 'height', 'display', 'flex-shrink'] condition=<formula>
  - `initialsText` text tag=None name=None pkg=None slot=None children=None
  - `initialsWrap` element tag=span name=None pkg=None slot=None children=['initialsText'] attrs=['aria-hidden'] style=['font', 'color', 'display', 'font-size', 'align-items', 'font-family', 'font-weight', 'flex-direction'] condition=<formula>

### `AvatarGroup`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=div name=None pkg=None slot=None children=['styleNode', 'slotNode'] attrs=['role'] classes=['avatar-group'] style=['color', 'display', 'position', 'font-size', 'align-items', 'font-family', 'font-weight', 'flex-direction']
  - `slotNode` slot tag=None name=None pkg=None slot=None children=[]
  - `styleNode` element tag=style name=None pkg=None slot=None children=['styleText'] style=['color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `styleText` text tag=None name=None pkg=None slot=None children=None

### `ChatView`
- attrs: []
- vars: ['chatRows', 'selectedChat', 'lastScrollTop', 'selectedFilter', 'isFilterCollapsed'] | formulas(key:name:exposed): [('filterCounts', None, None), ('visibleChats', None, None)] | workflows: ['openConversation', 'closeConversation', 'trackChatListScroll'] | events: ['onConversationVisibility'] | contexts: [] | onLoad: False
  - `root` element tag=section name=None pkg=None slot=None children=['topChrome', 'nFqw8xfGxkwVs02AW9qsD', 'emptyState', 'conversationScreen'] attrs=['aria-label'] style=['flex', 'color', 'width', 'height', 'display', 'overflow', 'position', 'font-size']
  - `topChrome` element tag=div name=None pkg=None slot=None children=['topBackdropFade', '1lf3wdSIgV3ivu-gTe4-m', 'gFsZGteTffYbux6oLb3lE'] style=['top', 'left', 'color', 'right', 'display', 'z-index', 'position', 'font-size'] condition=<formula>
  - `emptyState` component tag=None name=StateBlock pkg=None slot=None children=[] attrs=['title', 'showAction', 'description'] style=['width'] condition=<formula>
  - `topBackdropFade` component tag=None name=BackdropFade pkg=None slot=None children=[] attrs=['edge']
  - `conversationScreen` component tag=None name=ConversationScreen pkg=None slot=None children=[] attrs=['is-group', 'is-online', 'avatar-src', 'is-official', 'contact-name'] events=['onBack'] style=['flex', 'width', 'min-height'] condition=<formula>
  - `1lf3wdSIgV3ivu-gTe4-m` component tag=None name=InboxHeader pkg=None slot=None children=[] attrs=['balance', 'profile-name'] style=['z-index', 'position'] condition=<formula>
  - `BKGec4V41GLltXqnzo3Ah` component tag=None name=ChatListItem pkg=None slot=None children=[] attrs=['name', 'time', 'preview', 'is-group', 'showDraft', 'showMuted', 'showPhoto', 'avatar-src', 'showOnline', 'showPinned', 'showUnread', 'showLoading', 'unreadCount', 'showMentioned'] events=['onSelect'] style=['width'] repeat=<formula>
  - `gFsZGteTffYbux6oLb3lE` element tag=div name=None pkg=None slot=None children=['oZH4zyQIV-p7iA8jv6EAR'] classes=['collapsed'] style=['opacity', 'z-index', 'overflow', 'position', 'transform', 'max-height', 'transition', 'visibility'] variants=3 condition=<formula>
  - `nFqw8xfGxkwVs02AW9qsD` element tag=div name=None pkg=None slot=None children=['BKGec4V41GLltXqnzo3Ah'] events=['scroll'] style=['flex', 'z-index', 'position', 'min-height', 'overflow-x', 'overflow-y', 'padding-top', 'padding-bottom'] condition=<formula>
  - `oZH4zyQIV-p7iA8jv6EAR` component tag=None name=FilterStrip pkg=None slot=None children=[] attrs=['value', 'counts', 'aria-label'] events=['onValueChange'] style=['width']

### `MoneyView`
- attrs: ['balance-kobo', 'transactions', 'balance-whole']
- vars: ['balanceVisible'] | formulas(key:name:exposed): [('walletCardBalance', None, None)] | workflows: [] | events: ['onSend', 'onRequest', 'onFund', 'onViewAllTransactions'] | contexts: [] | onLoad: False
  - `root` element tag=section name=None pkg=None slot=None children=['khCvJjhKMsrsxRlo7IzDD', '4gldLZHd7w5Qa_-ea0K5r', 'wallet', 'recentTransactions'] attrs=['aria-label'] style=['color', 'display', 'font-size', 'min-width', 'align-items', 'font-family', 'font-weight', 'flex-direction']
  - `wallet` component tag=None name=WalletOverview pkg=None slot=None children=[] attrs=['balance-kobo', 'balance-whole', 'balance-visible'] events=['onFund', 'onSend', 'onRequest', 'onBalanceVisibilityChange'] style=['display']
  - `recentTransactions` component tag=None name=RecentTransactionsSection pkg=None slot=None children=[] attrs=['transactions', 'amount-visible'] events=['onViewAll']
  - `4gldLZHd7w5Qa_-ea0K5r` component tag=None name=InboxHeader pkg=None slot=None children=[] attrs=['balance', 'profile-name'] style=['display']
  - `khCvJjhKMsrsxRlo7IzDD` element tag=div name=None pkg=None slot=None children=['x2M14sNzCEmtjRnnz3501'] style=['width', 'padding-top', 'padding-left', 'padding-right', 'padding-bottom']
  - `x2M14sNzCEmtjRnnz3501` component tag=None name=wallet-balance-card pkg=None slot=None children=[] attrs=['balance', 'fraction'] events=['onAdd', 'onSend', 'onRequest'] style=['width', 'border-color', 'border-style', 'border-width', 'padding-left', 'padding-right']

### `AppsView`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=section name=None pkg=None slot=None children=[] attrs=['aria-label'] style=['color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']

### `AuthSheet`
- attrs: []
- vars: ['flow', 'step', 'method', 'contact', 'countryCode', 'countryName', 'newPassword', 'errorMessage', 'feedbackMessage', 'feedbackVariant', 'verificationCode'] | formulas(key:name:exposed): [('headerTitle', None, None), ('displayedFeedback', None, None), ('headerDescription', None, None), ('displayedFeedbackVariant', None, None)] | workflows: ['resendCode', 'updateCode', 'continueCode', 'openRecovery', 'selectMethod', 'backToContact', 'backToMethods', 'selectCountry', 'updateContact', 'submitPassword', 'continueContact', 'backFromPassword', 'continueRecovery', 'showCountryPicker', 'completeDevicePreview'] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=div name=None pkg=None slot=None children=['formHeader', 'feedback', 'methodStep', 'contactStep', 'codeStep', 'deviceStep', 'passwordStep', 'recoveryStep', 'countryPicker'] style=['gap', 'color', 'width', 'display', 'padding', 'font-size', 'box-sizing', 'font-family']
  - `codeStep` component tag=None name=AuthCodeStep pkg=None slot=None children=[] attrs=['purpose', 'recipient', 'is-loading', 'error-message'] events=['onBack', 'onResend', 'onContinue', 'onValueChange'] condition=<formula>
  - `feedback` component tag=None name=AuthFeedback pkg=None slot=None children=[] attrs=['message', 'variant']
  - `deviceStep` component tag=None name=AuthDeviceCheckStep pkg=None slot=None children=[] attrs=['is-loading', 'error-message'] events=['onContinue', 'onFallback'] condition=<formula>
  - `formHeader` component tag=None name=FormHeader pkg=None slot=None children=[] attrs=['title', 'description']
  - `methodStep` component tag=None name=AuthMethodStep pkg=None slot=None children=[] events=['onSelectMethod'] condition=<formula>
  - `contactStep` component tag=None name=AuthContactStep pkg=None slot=None children=[] attrs=['value', 'method', 'is-loading', 'country-code', 'country-name', 'error-message'] events=['onContinue', 'onValueChange', 'onSelectMethod', 'onChooseCountry'] condition=<formula>
  - `passwordStep` component tag=None name=AuthPasswordStep pkg=None slot=None children=[] attrs=['mode', 'email', 'is-loading', 'error-message'] events=['onBack', 'onSubmit', 'onForgotPassword'] condition=<formula>
  - `recoveryStep` component tag=None name=AuthRecoveryStep pkg=None slot=None children=[] attrs=['recipient', 'is-loading'] events=['onBack', 'onContinue'] condition=<formula>
  - `countryPicker` component tag=None name=AuthCountryPicker pkg=None slot=None children=[] attrs=['selected-country'] events=['onBack', 'onSelect'] condition=<formula>

### `Popup`
- attrs: ['open', 'size', 'title', 'id-prefix', 'image-type', 'show-close', 'description', 'dismissible', 'image-ratio', 'dismiss-label', 'primary-label', 'primary-variant', 'primary-disabled', 'show-dismiss-link']
- vars: [] | formulas(key:name:exposed): [('titleId', None, None), ('cardWidth', None, None), ('descriptionId', None, None)] | workflows: [] | events: ['onOpenChange', 'onPrimary'] | contexts: [] | onLoad: False
  - `root` element tag=div name=None pkg=None slot=None children=['dialogRoot', 'alertRoot'] style=['color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `alertCard` component tag=None name=PopupCard pkg=None slot=None children=['alertImageSlot', 'alertExtraSlot'] attrs=['size', 'title', 'title-id', 'image-type', 'show-close', 'description', 'image-ratio', 'dismiss-label', 'primary-label', 'description-id', 'primary-variant', 'primary-disabled', 'show-dismiss-link'] events=['onPrimary']
  - `alertRoot` component tag=None name=sc-alert-dialog-root pkg=sparkcore slot=None children=['alertPortal'] attrs=['open'] events=['onOpenChange'] condition=<formula>
  - `dialogCard` component tag=None name=PopupCard pkg=None slot=None children=['dialogImageSlot', 'dialogExtraSlot'] attrs=['size', 'title', 'title-id', 'image-type', 'show-close', 'description', 'image-ratio', 'dismiss-label', 'primary-label', 'description-id', 'primary-variant', 'primary-disabled', 'show-dismiss-link'] events=['onPrimary']
  - `dialogRoot` component tag=None name=sc-dialog-root pkg=sparkcore slot=None children=['dialogPortal'] attrs=['open', 'modal'] events=['onOpenChange'] condition=<formula>
  - `alertPortal` component tag=None name=sc-alert-dialog-portal pkg=sparkcore slot=None children=['alertBackdrop', 'alertContent']
  - `alertContent` component tag=None name=sc-alert-dialog-content pkg=sparkcore slot=None children=['alertCard'] attrs=['aria-labelled-by', 'aria-described-by'] style=['inset', 'scale', 'width', 'height', 'margin', 'opacity', 'position', 'box-shadow'] variants=3 customProps=['--popup-width']
  - `dialogPortal` component tag=None name=sc-dialog-portal pkg=sparkcore slot=None children=['dialogBackdrop', 'dialogContent']
  - `alertBackdrop` component tag=None name=sc-alert-dialog-backdrop pkg=sparkcore slot=None children=[] style=['opacity', 'background'] variants=3
  - `dialogContent` component tag=None name=sc-dialog-content pkg=sparkcore slot=None children=['dialogCard'] attrs=['aria-labelled-by', 'aria-described-by'] style=['inset', 'scale', 'width', 'height', 'margin', 'opacity', 'position', 'box-shadow'] variants=3 customProps=['--popup-width']
  - `alertExtraSlot` slot tag=None name=extra pkg=None slot=extra children=[]
  - `alertImageSlot` slot tag=None name=image pkg=None slot=image children=[]
  - `dialogBackdrop` component tag=None name=sc-dialog-backdrop pkg=sparkcore slot=None children=[] style=['opacity', 'background'] variants=3
  - `dialogExtraSlot` slot tag=None name=extra pkg=None slot=extra children=[]
  - `dialogImageSlot` slot tag=None name=image pkg=None slot=image children=[]

### `Calendar`
- attrs: ['grid']
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: ['onChange'] | contexts: [] | onLoad: False
  - `root` element tag=div name=None pkg=None slot=None children=['controls', 'cells'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display', 'gap']
  - `controls` element tag=div name=None pkg=None slot=None children=['month', 'year'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display', 'grid-template-columns', 'gap']
  - `month` element tag=select name=None pkg=None slot=None children=['mo'] attrs=['aria-label'] events=['change'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display', 'background', 'border']
  - `mo` element tag=option name=None pkg=None slot=None children=['mt'] attrs=['value', 'selected'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display'] repeat=<formula>
  - `mt` text tag=None name=None pkg=None slot=None children=None
  - `year` element tag=select name=None pkg=None slot=None children=['yo'] attrs=['aria-label'] events=['change'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display', 'background', 'border']
  - `yo` element tag=option name=None pkg=None slot=None children=['yt'] attrs=['value', 'selected'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display'] repeat=<formula>
  - `yt` text tag=None name=None pkg=None slot=None children=None
  - `cells` element tag=div name=None pkg=None slot=None children=['weekday', 'day'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display', 'grid-template-columns', 'row-gap']
  - `weekday` element tag=span name=None pkg=None slot=None children=['wt'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display', 'text-align', 'padding'] repeat=<formula>
  - `wt` text tag=None name=None pkg=None slot=None children=None
  - `day` element tag=button name=None pkg=None slot=None children=['dt'] attrs=['type', 'disabled', 'aria-label', 'aria-pressed'] events=['click'] classes=['chosen', 'blank'] style=['flex-direction', 'font-size', 'font-family', 'font-weight', 'color', 'display', 'font', 'border'] variants=6 repeat=<formula>
  - `dt` text tag=None name=None pkg=None slot=None children=None

### `SlidePager`
- attrs: ['active-slide']
- vars: [] | formulas(key:name:exposed): [('slides', None, None)] | workflows: [] | events: ['onSlideChange'] | contexts: [] | onLoad: False
  - `bar` element tag=span name=None pkg=None slot=None children=[] attrs=['aria-hidden'] style=['color', 'width', 'height', 'display', 'font-size', 'background', 'font-family', 'font-weight']
  - `root` element tag=div name=None pkg=None slot=None children=['segment'] attrs=['role', 'aria-label'] style=['gap', 'color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `segment` element tag=button name=None pkg=None slot=None children=['bar'] attrs=['type', 'aria-label', 'aria-current'] events=['click'] classes=['apps', 'chat', 'money'] style=['color', 'width', 'border', 'cursor', 'display', 'padding', 'font-size', 'appearance'] variants=4 repeat=<formula> customProps=['--welcome-pager-bar']

### `SplashScreen`
- attrs: []
- vars: [] | formulas(key:name:exposed): [] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=div name=None pkg=None slot=None children=['ZbK8UL5Dv0OGE7Llk89Mj'] style=['width', 'height', 'background', 'align-items', 'justify-content']
  - `-sozUlJyDc3k7nKeNtGdZ` element tag=img name=None pkg=None slot=None children=[] attrs=['alt', 'src'] style=['width', 'height', 'animation-name', 'animation-delay', 'animation-duration', 'animation-direction', 'animation-fill-mode', 'animation-play-state']
  - `ZbK8UL5Dv0OGE7Llk89Mj` element tag=div name=None pkg=None slot=None children=['-sozUlJyDc3k7nKeNtGdZ'] style=['width', 'height']

### `StatusHeader`
- attrs: ['time', 'color', 'level', 'is-low', 'is-charging']
- vars: [] | formulas(key:name:exposed): [('fillWidth', None, None), ('statusColor', None, None), ('batteryColor', None, None)] | workflows: [] | events: [] | contexts: [] | onLoad: False
  - `root` element tag=div name=None pkg=None slot=None children=['island', 'statusbar'] style=['color', 'width', 'height', 'display', 'z-index', 'position', 'font-size', 'flex-shrink'] customProps=['--status-color']
  - `icons` element tag=span name=None pkg=None slot=None children=['cellularIcon', 'wifiIcon', 'battery'] classes=['ios-statusbar__icons'] style=['gap', 'flex', 'color', 'display', 'font-size', 'align-items', 'font-family', 'font-weight']
  - `island` element tag=div name=None pkg=None slot=None children=[] classes=['ios-island'] style=['top', 'left', 'color', 'width', 'height', 'display', 'z-index', 'position']
  - `battery` element tag=span name=None pkg=None slot=None children=['batteryShell', 'batteryTerminal', 'batteryFill'] attrs=['style', 'data-low', 'data-charging'] classes=['ios-battery'] style=['flex', 'color', 'width', 'height', 'display', 'position', 'font-size', 'font-family']
  - `wifiDot` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'fill', 'stroke', 'stroke-width', 'stroke-linejoin'] style=['color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `cellBar1` element tag=rect name=None pkg=None slot=None children=[] attrs=['x', 'y', 'rx', 'width', 'height'] style=['color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `cellBar2` element tag=rect name=None pkg=None slot=None children=[] attrs=['x', 'y', 'rx', 'width', 'height'] style=['color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `cellBar3` element tag=rect name=None pkg=None slot=None children=[] attrs=['x', 'y', 'rx', 'width', 'height'] style=['color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `cellBar4` element tag=rect name=None pkg=None slot=None children=[] attrs=['x', 'y', 'rx', 'width', 'height'] style=['color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `timeSpan` element tag=span name=None pkg=None slot=None children=['timeText'] classes=['ios-statusbar__time'] style=['flex', 'color', 'display', 'font-size', 'text-align', 'font-family', 'font-weight', 'line-height']
  - `timeText` text tag=None name=None pkg=None slot=None children=None
  - `wifiArc1` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin'] style=['color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `wifiArc2` element tag=path name=None pkg=None slot=None children=[] attrs=['d', 'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin'] style=['color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `wifiIcon` element tag=svg name=None pkg=None slot=None children=['wifiArc1', 'wifiArc2', 'wifiDot'] attrs=['fill', 'width', 'height', 'viewBox'] classes=['ios-icon', 'ios-icon--wifi'] style=['flex', 'color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `islandGap` element tag=span name=None pkg=None slot=None children=[] classes=['ios-statusbar__island-gap'] style=['flex', 'color', 'width', 'height', 'display', 'font-size', 'font-family', 'font-weight']
  - `statusbar` element tag=div name=None pkg=None slot=None children=['statusbarRow'] classes=['ios-statusbar'] style=['color', 'width', 'height', 'display', 'z-index', 'position', 'font-size', 'font-family']
  - `batteryFill` element tag=i name=None pkg=None slot=None children=[] style=['top', 'left', 'color', 'width', 'height', 'display', 'position', 'font-size'] customProps=['--battery-color', '--battery-fill-w']
  - `batteryShell` element tag=span name=None pkg=None slot=None children=[] style=['top', 'left', 'color', 'right', 'bottom', 'display', 'opacity', 'position']
  - `cellularIcon` element tag=svg name=None pkg=None slot=None children=['cellBar1', 'cellBar2', 'cellBar3', 'cellBar4'] attrs=['fill', 'width', 'height', 'viewBox'] classes=['ios-icon', 'ios-icon--cellular'] style=['flex', 'color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `statusbarRow` element tag=div name=None pkg=None slot=None children=['timeSpan', 'islandGap', 'icons'] classes=['ios-statusbar__row'] style=['color', 'width', 'height', 'display', 'font-size', 'box-sizing', 'align-items', 'font-family']
  - `batteryTerminal` element tag=span name=None pkg=None slot=None children=[] style=['top', 'color', 'right', 'width', 'height', 'display', 'opacity', 'position']

### `Welcome`
- attrs: []
- vars: ['authFlow', 'authStep', 'signInOpen', 'backRequest', 'buttonsVisible', 'exitConfirmOpen'] | formulas(key:name:exposed): [('registrationProgress', None, None)] | workflows: ['openFlow', 'completeFlow', 'requestSheetClose', 'stayInRegistration', 'leaveRegistration'] | events: ['onEnterApp'] | contexts: [] | onLoad: True
  - `root` element tag=main name=None pkg=None slot=None children=['welcomeHero', 'actions', 'authSheet', 'exitDialog'] style=['color', 'width', 'height', 'display', 'font-size', 'background', 'box-sizing', 'min-height']
  - `signIn` component tag=None name=Button pkg=None slot=None children=[] attrs=['size', 'label', 'variant', 'full-width', 'accessibilityLabel'] events=['onPress']
  - `actions` element tag=div name=None pkg=None slot=None children=['getStarted', 'signIn'] classes=['entered'] style=['gap', 'color', 'width', 'bottom', 'display', 'opacity', 'position', 'font-size'] variants=1
  - `authSheet` component tag=None name=BottomSheet pkg=None slot=None children=['authSheetTrigger', 'registrationProgressRing', 'accountFlow', 'registrationFlow'] attrs=['open', 'title', 'show-back', 'labelled-by', 'show-header', 'described-by', 'close-position', 'default-snap', 'expandable'] events=['onBack', 'onOpenChange']
  - `getStarted` component tag=None name=Button pkg=None slot=None children=[] attrs=['size', 'label', 'variant', 'full-width', 'accessibilityLabel'] events=['onPress']
  - `accountFlow` component tag=None name=AuthSheetContent pkg=None slot=content children=[] attrs=['open', 'id-prefix', 'back-request', 'initial-flow'] events=['onComplete', 'onStepChange'] style=['width', 'min-height'] condition=<formula>
  - `welcomeHero` component tag=None name=WelcomeHeader pkg=None slot=None children=[] style=['flex']
  - `authSheetTrigger` element tag=span name=None pkg=None slot=trigger children=[] attrs=['aria-hidden'] style=['color', 'display', 'font-size', 'font-family', 'font-weight', 'flex-direction']
  - `registrationFlow` component tag=None name=RegistrationSheetContent pkg=None slot=content children=[] attrs=['open', 'id-prefix', 'back-request'] events=['onStepChange', 'onExistingAccount', 'onComplete'] style=['width', 'min-height'] condition=<formula>
  - `exitDialog` component tag=None name=Popup pkg=None slot=None children=[] attrs=['open', 'title', 'description', 'show-close', 'show-dismiss-link', 'image-type', 'dismiss-label', 'primary-label'] events=['onOpenChange', 'onPrimary']
  - `registrationProgressRing` component tag=None name=ProgressRing pkg=None slot=header-right children=[] attrs=['value', 'label'] condition=<formula>
