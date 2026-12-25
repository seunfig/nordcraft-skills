# Collapsible — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Collapsible** (`/collapsible`) — accordion-of-one. Root: `default-open=false`, `open`, `disabled`;
  events `onOpenChange/onOpenTransitionEnd/onExpandTransitionEnd`. Same trigger/icon/content-wrapper anatomy.

## Official reference (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-collapsible-root (Slot: default)
 sc-collapsible-trigger (Slot: default) — You need to place an sc-button here.
 sc-button (Slot: default)
 sc-collapsible-icon
 sc-collapsible-content-wrapper (Slot: default)
 sc-collapsible-content (Slot: default)
```

## Reference 

### Root 

The root container that manages the state and behavior of the collapsible system. Coordinates the interaction between trigger and content components. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `default-open ` | boolean | `false ` | The initial open state of the collapsible when rendered. Use when you do not need to control its open state. | |
| `disabled ` | boolean | `false ` | When true, prevents the user from interacting with the collapsible. | |
| `id ` | string | – | ID that is forwarded to the underlying container for DOM manipulation. | |
| `open ` | boolean | – | The controlled open state of the collapsible. Must be used in conjunction with onOpenChange. | |

#### Events 

- `onExpandTransitionEnd `— Event handler called when the expansion transition completes. 
- `onOpenChange `— Event handler called when the open state of the collapsible changes. 
- `onOpenTransitionEnd `— Event handler called when the opening transition completes. 
#### Classes 

- `disabled `— Applied when the collapsible component is disabled. 
### Trigger 

A wrapper component that must contain an `sc-button `. The button controls the visibility of the collapsible content and automatically receives the appropriate ARIA attributes. 

### Icon 

A visual indicator typically used to show the current state of the collapsible. Usually displayed as a chevron or arrow. 

#### Classes 

- `open `— Applied when the collapsible is in an open state. 
### Content Wrapper 

The container that manages the animation of the collapsible content. Handles the smooth transition between expanded and collapsed states. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `id ` | string | – | ID that is forwarded to the underlying container for DOM manipulation. | |

#### Classes 

- `open `— Applied when the collapsible is in an open state. 
### Content 

The container that holds the collapsible content. Content within this component will be shown or hidden based on the collapsible's state. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `id ` | string | – | ID that is forwarded to the underlying container for DOM manipulation. | |

#### Classes 

- `disabled `— Applied when the collapsible component is disabled. 
## Keyboard 

| Key | Description | |
| `Space ` | Toggles the collapsible between open and closed states. | |
| `Enter ` | Toggles the collapsible between open and closed states. | |
