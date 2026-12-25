# Toast — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Toast** (`/toast`) — different shape: `sc-toast-provider (slot) › sc-toast-portal › sc-toast-region › sc-toast-content › sc-toast-close(sc-button)`.
  Provider attrs: `duration=4000` (per-toast overridable), `swipe-directions=[right]`. Region:
  `aria-label/labelled-by`, `hotkey-code=F8` (focus first toast), `spacing=0`.
  Trigger from anywhere via provider context **`showToast`** — params `title`, `message`,
  `color` (enum, default `neutral`), `role` (enum, default `status`; `alert` interrupts),
  `data` (arbitrary object, since 1.4.3). `sc-toast-data` context exposes
  `color/data/message/role/title` to content. Content classes: `open/open-transition/closing/close-transition`,
  `success|warning|critical`, `swipe-out-{top,bottom,left,right}`. Pauses on hover/focus/touch.

### Menus (shared item anatomy; prefixes differ)

Common parts per family (`sc-dropdown-*`, `sc-context-menu-*`, `sc-menubar-*`):
`item` (`disabled`, `text-value` for typeahead, `onSelect`), `link-item` (adds `href`, `download`,
`rel=noopener noreferrer`, `target=_blank`, `prerender`), `checkbox` (`checked`, `onCheckedChange`,
classes `checked/indeterminate/disabled`; indicator with `default` + `indeterminate` slots),
`radio-group` (`value`+`onValueChange`) › `radio-group-item` (`value`, `onSelect`, class `checked`) ›
indicator, `sub` (`default-open/open`, `onOpenChange`) › `sub-trigger` (must contain the family's
*item*) + `sub-portal` + `sub-content` (positioning family), `arrow`. Typeahead supported.
⚠ The v1.5.0 Dropdown architecture lists **no `sc-dropdown-group` / `sc-dropdown-separator`** —
don't emit them from docs alone; separators inside menus, if used, must be verified in the editor
(standalone `sc-separator-root` exists, §Display).

## Official reference (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-toast-provider
 Slot: default
 sc-toast-portal
 Slot: default
 sc-toast-region
 Slot: default
 sc-toast-content
 Slot: default
 Place the contents of the toast here
 sc-toast-close
 Slot: default
 You need to place an sc-button here.
 sc-button
```

## Reference 

### Provider 

The root container that manages the state and behavior of all toast messages. Must be wrapped around your application components to enable toast functionality. Handles message timing, and dismissal behavior. 

#### Attributes 

| Attribute | Type | Default | Description | |
| duration | number | 4000 | The default duration in milliseconds that each toast message will be displayed before automatically closing. Can be overridden per message. | |
| swipe-directions | enum[] | right | The allowed directions in which users can swipe to dismiss toast messages. Multiple directions can be specified to provide flexible dismissal options. | |

### Portal 

Renders the toast messages into the CSS top layer, ensuring they appear above all other content regardless of stacking context. The portal's positioning can be customized through CSS. 

#### Attributes 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |

### Region 

A container that manages the layout and accessibility of toast messages. Implements keyboard shortcuts for quick access to messages and proper ARIA attributes for screen reader support. 

#### Attributes 

| Attribute | Type | Default | Description | |
| aria-label | string | - | Accessible label for the toast region that describes its purpose to screen readers. | |
| aria-labelled-by | string | - | References the ID of the element that labels the toast region. | |
| hotkey-code | string | F8 | The keyboard shortcut that, when pressed, will focus the first available toast message in the region. | |
| spacing | number | 0 | The vertical space in pixels to maintain between multiple toast messages when they are stacked. | |

### Data 

A component that provides the data context for individual toast messages. Automatically included within sc-toast-region to manage and distribute toast message properties. 

### Content 

The container for an individual toast message. Manages interactions, animations, and proper ARIA attributes for accessibility. 

#### Attributes 

| Attribute | Type | Default | Description | |
| aria-described-by | string | - | References the ID of the element containing the toast message content for accessibility. | |
| aria-labelled-by | string | - | References the ID of the element containing the toast title for accessibility. | |

#### Classes 

- `close-transition `— Applied during the closing transition of the toast message. 
- `closing `— Applied when the toast is closing, enabling different animations for opening and closing states. 
- `critical `— Applied when the toast represents a critical message or error. 
- `open `— Applied when the toast message is visible. 
- `open-transition `— Applied during the opening transition of the toast message. 
- `success `— Applied when the toast represents a successful action or positive message. 
- `swipe-out-bottom `— Applied when the toast is dismissed via a downward swipe gesture. 
- `swipe-out-left `— Applied when the toast is dismissed via a leftward swipe gesture. 
- `swipe-out-right `— Applied when the toast is dismissed via a rightward swipe gesture. 
- `swipe-out-top `— Applied when the toast is dismissed via an upward swipe gesture. 
- `warning `— Applied when the toast represents a warning message. 
### Close 

A wrapper component that must contain an sc-button. The button provides functionality to manually dismiss the toast message and automatically receives appropriate ARIA attributes. 

## Context 

### sc-toast-provider — showToast 

A function that triggers the display of a new toast message. Can be called from any component within the provider's scope. 

#### Parameters 

| Parameter | Type | Default | Description | |
| title | string | - | The heading text of the toast message. | |
| message | string | - | The main content text of the toast message. | |
| color | enum | neutral | The visual style to apply to the toast message. Affects the appearance by adding the appropriate class. | |
| role | enum | status | The ARIA role to assign to the toast message. Use alert for important messages that should interrupt the user. | |
| data | object | - | Can be used to provide arbitrary data to a toast. | |

### sc-toast-data 

- `color `— The visual style of the current toast message. Used to apply appropriate styling based on the message type. 
- `data `— Arbitrary data that was provided via showToast. 
- `message `— The content text of the current toast message being displayed. 
- `role `— The ARIA role of the current toast message, determining how it is announced to screen readers. 
- `title `— The heading text of the current toast message being displayed. 
## Keyboard 

| Key | Description | |
| F8 | When pressed, moves focus to the first available toast message in the region. | |
| Tab | Moves focus to the next focusable element within the toast message. | |
| Shift + Tab | Moves focus to the previous focusable element within the toast message. | |
| Space | When focus is on a toast close button, dismisses the toast message. | |
| Enter | When focus is on a toast close button, dismisses the toast message. | |
| Escape | When focus is on any element within a toast message, dismisses that toast. | |
