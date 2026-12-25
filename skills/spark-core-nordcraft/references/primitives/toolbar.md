# Toolbar — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Toolbar** (`/toolbar`) — single `sc-toolbar` container for toggle groups/separators/buttons/links.
  Attrs: `orientation`, `direction`, `loop=true`, aria-labels. Roving arrow-key focus; Tab enters at first control.

### Display & primitives

## Official reference (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-toolbar
 Slot: default
 Here you can place sc-toggle-groups, sc-separators and any interactive elements like buttons or links.
```

## Reference 

### Toolbar 

The root container that manages the state and behavior of the toolbar system. Coordinates keyboard interactions and focus management between the grouped controls. 

#### Attributes 

| Attribute | Type | Default | Description | |
| aria-label | string | - | Accessible label for the toolbar when a visible label is not present. Essential for proper screen reader identification. | |
| aria-labelled-by | string | - | References the ID of the element that labels the toolbar. | |
| direction | enum | ltr | The reading direction of the toolbar. Affects keyboard navigation and visual presentation of the controls. | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| loop | boolean | true | When true, keyboard navigation will loop from last item to first and vice versa. | |
| orientation | enum | horizontal | The orientation of the toolbar. Affects layout and keyboard navigation behavior. | |

#### Classes 

- `orientation-vertical `— Applied when the toolbar's orientation is vertical. 
## Keyboard 

| Key | Description | |
| Tab | Moves focus to the first focusable control in the toolbar. | |
| Space | When focus is on a control, activates or triggers the focused control. | |
| Enter | When focus is on a control, activates or triggers the focused control. | |
| ArrowDown | When orientation is vertical, moves focus to the next control. When focus is on the last control, moves to the first control if loop is enabled. | |
| ArrowRight | When orientation is horizontal, moves focus to the next control. When focus is on the last control, moves to the first control if loop is enabled. | |
| ArrowUp | When orientation is vertical, moves focus to the previous control. When focus is on the first control, moves to the last control if loop is enabled. | |
| ArrowLeft | When orientation is horizontal, moves focus to the previous control. When focus is on the first control, moves to the last control if loop is enabled. | |
| Home | Moves focus to the first control in the toolbar. | |
| End | Moves focus to the last control in the toolbar. | |
