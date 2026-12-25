# Toggle — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Toggle** (`/toggle`) — single `sc-toggle` button. `pressed`/`default-pressed=false` + `onPressedChange`;
  classes `pressed`, `disabled`.

## Official reference (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-toggle
 Slot: default
```

## Reference 

### Toggle 

The container that manages the toggle's state and behavior. Renders as a button element with appropriate ARIA attributes for accessibility support. Handles user interactions and visual state changes. 

#### Attributes 

| Attribute | Type | Default | Description | |
| aria-label | string | - | Defines an accessible label for the toggle when a visible label is not present. Essential for proper screen reader identification. | |
| aria-labelled-by | string | - | References the ID of the element that labels the toggle. | |
| default-pressed | boolean | false | The initial pressed state of the toggle when rendered. Use when you do not need to control its pressed state. | |
| disabled | boolean | false | When true, prevents the user from interacting with the toggle. The toggle will ignore all user interactions. | |
| id | string | - | ID that is forwarded to the underlying button element for DOM manipulation. | |
| pressed | boolean | - | The controlled pressed state of the toggle. Must be used in conjunction with onPressedChange for proper controlled component behavior. | |

#### Events 

- `onPressedChange `— Event handler called when the pressed state of the toggle changes. Provides the new state value to enable controlled component usage. 
#### Classes 

- `disabled `— Applied when the toggle is disabled. 
- `pressed `— Applied when the toggle is in a pressed state. Use it to style the active state of the toggle. 
## Keyboard 

| Key | Description | |
| Space | When focused, toggles between pressed and unpressed states. | |
| Enter | When focused, toggles between pressed and unpressed states. | |
