# dropdown — official reference tables (Spark Core v1.5.0)

> Fetched 2026-12-25 from https://sparkcoredocs.nordcraft.site/docs/dropdown. Tables below are the docs' per-part attributes/events/classes. Confirm against the installed package before wiring.

## Reference 

### Root 

The root container that manages the state and behavior of the dropdown system. Coordinates the interaction between trigger and content components, handling events and state management for the entire dropdown hierarchy. 

| Attribute | Type | Default | Description | |
| default-open | boolean | false | The initial open state of the dropdown when rendered. Use when you do not need to control its open state. | |
| direction | enum | ltr | The reading direction of the dropdown. Affects the positioning of submenus and keyboard navigation behavior. | |
| modal | boolean | true | When true, interaction with elements outside the dropdown will be disabled and only dropdown content will be visible to screen readers. | |
| open | boolean | - | The controlled open state of the dropdown. Must be used in conjunction with onOpenChange. | |

#### Events 

- onOpenChange — Event handler called when the open state of the dropdown changes. 
### Trigger 

A wrapper component that must contain an sc-button. The button controls the visibility of the dropdown content and automatically receives appropriate ARIA attributes for accessibility. 

### Portal 

Renders the dropdown content absolute or into the CSS top layer, ensuring proper stacking context and visibility above other page elements. This ensures consistent rendering and adequate layering of nested dropdowns. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| position | enum | fixed | Determines how the dropdown content will be placed on the page. fixed will prevent clipping, but will slightly lag on scroll events. | |

### Content 

The container that holds the dropdown menu items. Manages keyboard interactions, focus behavior and positioning behavior. Implements proper ARIA attributes for accessibility and handles collision detection with viewport boundaries. 

| Attribute | Type | Default | Description | |
| align | enum | start | The preferred alignment against the trigger. May adjust automatically when collisions occur. | |
| align-offset | number | 0 | The offset in pixels from the start or end alignment positions. | |
| aria-label | string | - | Accessible label for the dropdown content when a visible label is not present. | |
| aria-labelled-by | string | - | References the ID of the element that labels the dropdown content. | |
| arrow-padding | number | 0 | The padding between the arrow and the edges of the content. Prevents arrow overflow with rounded corners. | |
| avoid-collisions | boolean | true | When true, automatically adjusts positioning to prevent collisions with viewport boundaries. | |
| collision-padding | number | 0 | The distance in pixels from viewport edges where collision detection should occur. | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| loop | boolean | false | When true, keyboard navigation will loop from last item to first and vice versa. | |
| side | enum | bottom | The preferred side where the dropdown should appear relative to its trigger. | |
| side-offset | number | 0 | The distance in pixels between the dialog and its trigger element. | |

#### Events 

- onClickOutside — Event handler called when a click occurs outside the dropdown content. 
- onCloseTransitionEnd — Event handler called when the closing transition completes. 
- onEscapeKeydown — Event handler called when the Escape key is pressed while the dropdown is active. 
- onOpenTransitionEnd — Event handler called when the opening transition completes. 
#### Classes 

- bottom — Applied when the dropdown content is positioned at the bottom of the trigger. 
- bottom-in — Applied when content is positioned at the bottom during the opening transition. 
- bottom-out — Applied when content is positioned at the bottom during the closing transition. 
- close-transition — Applied during the closing transition of the dropdown. 
- left — Applied when the dropdown content is positioned to the left of the trigger. 
- left-in — Applied when content is positioned on the left side during the opening transition. 
- left-out — Applied when content is positioned on the left side during the closing transition. 
- open — Applied when the dropdown is in an open state. 
- open-transition — Applied during the opening transition of the dropdown. 
- right — Applied when the dropdown content is positioned to the right of the trigger. 
- right-in — Applied when content is positioned on the right side during the opening transition. 
- right-out — Applied when content is positioned on the right side during the closing transition. 
- top — Applied when the dropdown content is positioned at the top of the trigger. 
- top-in — Applied when content is positioned at the top during the opening transition. 
- top-out — Applied when content is positioned at the top during the closing transition. 
