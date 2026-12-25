# Radio Group — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Radio Group** (`/radio-group`) — `root › item-wrapper(required) › item › indicator`.
  Root: `default-value/value`, `direction`, `disabled`, `loop=true`, `name`, `orientation=vertical`, `required`;
  `onValueChange`. Item-wrapper carries `value`, `disabled`, aria-labels. Arrows move **and check**.

## Official reference (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-radio-group-root // Slot: default
 sc-radio-group-item-wrapper // Slot: default
 sc-radio-group-item // Slot: default
 sc-radio-group-indicator // Slot: default
```

## Reference 

### Root 

The root container that manages the state and behavior of the radio group system. Coordinates the interaction between radio items and implements proper ARIA attributes for accessibility support. 

| Attribute | Type | Default | Description | |
| aria-label | string | - | Defines an accessible label for the radio group when a visible label is not present. | |
| aria-labelled-by | string | - | References the ID of the element that labels the radio group. | |
| default-value | string | - | The initial selected value when the radio group is rendered. Use when you do not need to control the selected value. | |
| direction | enum | ltr | The reading direction of the radio group. Affects keyboard navigation and visual presentation. | |
| disabled | boolean | false | When true, prevents the user from interacting with the radio group and all its items. | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| loop | boolean | true | When true, keyboard navigation will loop from last item to first and vice versa. | |
| name | string | - | The name of the radio group when used within a form. Submitted with its owning form as part of a name/value pair. | |
| orientation | enum | vertical | The orientation of the radio group. Affects layout and keyboard navigation behavior. | |
| required | boolean | false | When true, indicates that a value must be selected before the owning form can be submitted. | |
| value | string | - | The controlled value of the radio item to check. Must be used in conjunction with onValueChange. | |

#### Events 

- onValueChange — Event handler called when the selected value in the radio group changes. 
#### Classes 

- direction-rtl — Applied when the reading direction is right-to-left. 
- disabled — Applied when the radio group is disabled. 
- orientation-horizontal — Applied when the radio group's orientation is horizontal. 
### Item Wrapper 

A container component that wraps the radio item. Required for proper layout, accessibility support, and form behavior. 

| Attribute | Type | Default | Description | |
| aria-label | string | - | Defines an accessible label for the radio group item when a visible label is not present. | |
| aria-labelled-by | string | - | References the ID of the element that labels the radio item. | |
| disabled | boolean | false | When true, prevents the user from interacting with this specific radio item. | |
| id | string | - | ID that is forwarded to the underlying element for DOM manipulation. | |
| value | string | - | The unique value of the radio item. Used to identify the selected item within the radio group. | |

### Item 

The interactive radio button element that can be checked. Implements proper ARIA attributes for accessibility. 

#### Classes 

- checked — Applied when the radio item is in a checked state. 
- disabled — Applied when the radio item is in a disabled state. 
### Indicator 

Visual indicator that displays when its parent radio item is checked. Can be styled directly or used as a wrapper for an icon. 

#### Classes 

- checked — Applied when the parent radio item is in a checked state. 
## Keyboard 

| Key | Description | |
| Space | When focus is on an unchecked radio item, checks it. | |
| ArrowDown | When orientation is vertical, moves focus to the next item in the group and checks it. | |
| ArrowUp | When orientation is vertical, moves focus to the previous item in the group and checks it. | |
| ArrowRight | When orientation is horizontal, moves focus to the next item and checks it in ltr or to the previous item in rtl. | |
| ArrowLeft | When orientation is horizontal, moves focus to the previous item and checks it in ltr or to the next item in rtl. | |
