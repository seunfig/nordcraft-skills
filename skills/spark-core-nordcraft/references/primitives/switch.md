# Switch — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Switch** (`/switch`) — `root › content › thumb`. Root: `checked` (+`onCheckedChange`), `disabled`, `name`,
  `required`, `tabindex=0`, `value="on"`, aria-labels. ⚠ No `default-checked` in docs — verify before using.
  Classes `checked/disabled` on content & thumb. Space/Enter toggle.

## Official reference (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-switch-root
 Slot: default
 sc-switch-content
 Slot: default
 sc-switch-thumb
 Slot: default
```

## Reference 

### Root 

The root container that manages the switch's state and behavior. Coordinates the interaction between the visual indicator and the hidden input element, ensuring proper form submission and accessibility support. 

#### Attributes 

| Attribute | Type | Default | Description | |
| aria-label | string | - | Defines an accessible label for the switch when a visible label is not present. | |
| aria-labelled-by | string | - | References the ID of the element that labels the switch. | |
| checked | boolean | - | The controlled checked state of the switch. Must be used in conjunction with onCheckedChange event handler. | |
| disabled | boolean | false | When true, prevents the user from interacting with the switch. | |
| name | string | - | The name of the switch when used within a form. Submitted with its owning form as part of a name/value pair. | |
| required | boolean | false | When true, indicates that the switch must be checked before the owning form can be submitted. | |
| tabindex | number | 0 | The tab order of the switch within the document's focus flow. Use this to customize the focus sequence when needed. | |
| value | string | on | The value submitted with the form when the switch is checked. Defaults to "on" if not specified. | |

#### Events 

- `onCheckedChange `— Event handler called when the checked state of the switch changes. 
### Content 

The interactive switch element that is rendered as a button. Handles user interactions and visual state changes. 

#### Classes 

- `checked `— Applied when the switch is in a checked state. 
- `disabled `— Applied when the switch is in a disabled state. 
### Thumb 

The visual indicator that slides between positions to show the switch's checked or unchecked state. 

#### Classes 

- `checked `— Applied when the switch is in a checked state. 
- `disabled `— Applied when the switch is in a disabled state. 
## Keyboard 

| Key | Description | |
| Space | Toggles the switch between checked and unchecked states. | |
| Enter | Toggles the switch between checked and unchecked states. | |
