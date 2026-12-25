# Button — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Button** (`/button`) — see §2. Standalone `sc-button` is also a valid plain button with
  `type=submit|reset` support for forms and `onClick` on Enter/Space.

## Official reference (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-button (Slot: default)
```

## Reference 

### Button 

The button component handles user interactions. Automatically receives appropriate ARIA attributes and behavior when used within other Spark Core components. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `aria-label ` | string | – | Defines an accessible label for the button when a visible label is not present or when additional context is needed for screen readers. | |
| `aria-labelled-by ` | string | – | References the ID of the element that labels the button. | |
| `direction ` | enum | `ltr ` | The reading direction of the button content. Affects the layout and positioning of content within the button. | |
| `disabled ` | boolean | `false ` | When true, prevents the user from interacting with the button. | |
| `id ` | string | – | ID that is forwarded to the underlying button element for DOM manipulation. | |
| `type ` | string | `button ` | Specifies the type of button. Common values include button, submit and reset when used within forms. | |

#### Events 

- `onClick `— Event handler called when the button is clicked or activated via keyboard interaction (Space or Enter). 
#### Classes 

- `disabled `— Applied when the button is in a disabled state. 
- `trigger-open `— Applied when the button is being used as a trigger and its associated content is in an open state. 
## Keyboard 

| Key | Description | |
| `Enter ` | When pressed, activates the button and triggers its onClick event handler. | |
| `Space ` | When pressed, activates the button and triggers its onClick event handler. | |
