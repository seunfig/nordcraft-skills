# Checkbox — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Checkbox** (`/checkbox`) — `root › content › indicator (slots: default=checked, indeterminate)`.
  Root: `checked`, `default-checked=false`, `disabled`, `name`, `required`, `tabindex=0`, `value="on"`,
  aria-labels; `onCheckedChange`. Content/indicator classes `checked`, `indeterminate`. Space toggles.

## Official reference (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-checkbox-root (Slot: default)
 sc-checkbox-content (Slot: default)
 sc-checkbox-indicator (Slot: default) — Content here is rendered when the checkbox is checked.
 (Slot: indeterminate) — Content here is rendered when the checkbox is indeterminate.
```

## Reference 

### Root 

The root container that manages the checkbox's state and behavior. Coordinates the interaction between the visual indicator and the hidden input element, ensuring proper form submission and accessibility support. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `aria-label ` | string | – | Defines an accessible label for the checkbox when a visible label is not present. | |
| `aria-labelled-by ` | string | – | References the ID of the element that labels the checkbox. | |
| `checked ` | boolean | – | The controlled checked state of the checkbox. Must be used in conjunction with onCheckedChange. | |
| `default-checked ` | boolean | `false ` | The initial checked state when the checkbox is rendered. Use when you do not need to control its checked state. | |
| `disabled ` | boolean | `false ` | When true, prevents the user from interacting with the checkbox. | |
| `id ` | string | – | ID that is forwarded to the underlying element for DOM manipulation. | |
| `name ` | string | – | The name of the checkbox when used within a form. Submitted with its owning form as part of a name/value pair. | |
| `required ` | boolean | `false ` | When true, indicates that the checkbox must be checked before the owning form can be submitted. | |
| `tabindex ` | number | `0 ` | The tab order of the checkbox within the document's focus flow. Use this to customize the focus sequence when needed. | |
| `value ` | string | `on ` | The value submitted with the form when the checkbox is checked. Defaults to "on" if not specified. | |

#### Events 

- `onCheckedChange `— Event handler called when the checked state of the checkbox changes. 
### Content 

The interactive checkbox element that is rendered as a button. Handles user interactions and visual state changes. 

#### Classes 

- `checked `— Applied when the checkbox is in a checked state. 
- `indeterminate `— Applied when the checkbox is in an indeterminate state. 
### Indicator 

The visual indicator that displays when the checkbox is in a checked or indeterminate state. Can be styled directly or used as a wrapper for an icon. 

#### Classes 

- `checked `— Applied when the checkbox is in a checked state. 
- `indeterminate `— Applied when the checkbox is in an indeterminate state. 
## Keyboard 

| Key | Description | |
| `Space ` | Toggles the checkbox between checked and unchecked states. | |
