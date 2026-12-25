# Toggle Group — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Toggle Group** (`/toggle-group`) — `root › item(value)`. Root: `type=single|multiple`, `value/default-value: string[]`,
  `orientation`, `direction`, `loop=true`, `roving-focus=true`, `disabled`; `onValueChange`. Item classes `pressed/disabled`.

### Disclosure & navigation

## Official reference (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-toggle-group-root
 Slot: default
 sc-toggle-group-item
 Slot: default
```

## Reference 

### Root 

The root container that manages the state and behavior of the toggle group system. Coordinates the interaction between toggle items and implements proper ARIA attributes for accessibility support. 

#### Attributes 

| Attribute | Type | Default | Description | |
| aria-label | string | - | Defines an accessible label for the toggle group when a visible label is not present. | |
| aria-labelled-by | string | - | References the ID of the element that labels the toggle group. | |
| default-value | string[] | - | The initial pressed state of items when the toggle group is rendered. Use when you do not need to control the pressed state. | |
| direction | enum | ltr | The reading direction of the toggle group. Affects the layout and keyboard navigation behavior. | |
| disabled | boolean | false | When true, prevents the user from interacting with the toggle group and all its items. | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| loop | boolean | true | When true, keyboard navigation will loop from last item to first and vice versa. | |
| orientation | enum | horizontal | The orientation of the toggle group. Affects layout and keyboard navigation behavior. | |
| roving-focus | boolean | true | When true, implements a roving tab index pattern for keyboard navigation between items. | |
| type | enum | single | Determines whether one or multiple items can be pressed simultaneously. | |
| value | string[] | - | The controlled pressed state of items. Must be used in conjunction with onValueChange. | |

#### Events 

- `onValueChange `— Event handler called when the pressed state of any toggle item changes. 
#### Classes 

- `direction-rtl `— Applied when the reading direction is right-to-left. 
- `disabled `— Applied when the toggle group is in a disabled state. 
- `orientation-vertical `— Applied when the toggle group orientation is vertical. 
### Item 

An individual toggle button within the group. Manages its own pressed state while coordinating with the group's overall state management. Implements proper ARIA attributes for accessibility support. 

#### Attributes 

| Attribute | Type | Default | Description | |
| aria-label | string | - | Defines an accessible label for the toggle item when a visible label is not present. Essential for proper screen reader identification. | |
| aria-labelled-by | string | - | References the ID of the element that labels the toggle group item. | |
| disabled | boolean | false | When true, prevents the user from interacting with this specific toggle item. | |
| id | string | - | ID that is forwarded to the underlying element for DOM manipulation. | |
| value | string | - | A unique identifier for the item. Used to track and control the pressed state within the toggle group. | |

#### Classes 

- `disabled `— Applied when the toggle item is in a disabled state. 
- `pressed `— Applied when the toggle item is in a pressed state. 
## Keyboard 

| Key | Description | |
| Space | When focus is on an item, toggles its pressed state. | |
| Enter | When focus is on an item, toggles its pressed state. | |
| ArrowDown | When orientation is vertical, moves focus to the next item in the group. | |
| ArrowUp | When orientation is vertical, moves focus to the previous item in the group. | |
| ArrowRight | When orientation is horizontal, moves focus to the next item in ltr or to the previous item in rtl. | |
| ArrowLeft | When orientation is horizontal, moves focus to the previous item in ltr or to the next item in rtl. | |
| Home | Moves focus to the first item in the toggle group. | |
| End | Moves focus to the last item in the toggle group. | |
