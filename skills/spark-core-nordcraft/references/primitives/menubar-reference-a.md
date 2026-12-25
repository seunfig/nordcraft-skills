# menubar — official reference tables (Spark Core v1.5.0)

> Fetched 2026-12-25 from https://sparkcoredocs.nordcraft.site/docs/menubar. Tables below are the docs' per-part attributes/events/classes. Confirm against the installed package before wiring.

## Reference 

### Root 

The root container that manages the state and behavior of the menubar system. Coordinates the interaction between triggers and menu items while maintaining proper ARIA attributes for accessibility. 

| Attribute | Type | Default | Description | |
| default-value | boolean | false | The initial active menu when the menubar is rendered. Use when you do not need to control the active menu state. | |
| direction | enum | ltr | The reading direction of the menubar. Affects the positioning of submenus and keyboard navigation behavior. | |
| loop | boolean | false | When true, keyboard navigation will loop from last menu item to first and vice versa. | |
| value | boolean | - | The controlled active menu state. Must be used in conjunction with onValueChange. | |

#### Events 

- onValueChange — Event handler called when the active menu changes. 
### Menu 

The container for a menu. Handles the opening state of its content via its trigger. 

| Attribute | Type | Default | Description | |
| value | string | - | The unique id of the menu. Determines if the menu is open. | |

### Trigger 

A wrapper component that must contain an sc-button. The button controls the visibility of its associated menu and automatically receives appropriate ARIA attributes for accessibility. 

### Portal 

Renders the menu content into the CSS top layer, ensuring proper stacking context and visibility above other page elements. This ensures consistent rendering and adequate layering of nested menus. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |

### Content 

The container that holds the menu items. Manages keyboard interactions, focus behavior, and positioning behavior. Implements proper ARIA attributes for accessibility and handles collision detection with viewport boundaries. 

| Attribute | Type | Default | Description | |
| align | enum | start | The preferred alignment against the trigger. May adjust automatically when collisions occur. | |
| align-offset | number | 0 | The offset in pixels from the start or end alignment positions. | |
| aria-label | string | - | Accessible label for the menu content when a visible label is not present. | |
| aria-labelled-by | string | - | References the ID of the element that labels the menu content. | |
| arrow-padding | number | 0 | The padding between the arrow and the edges of the content. Prevents arrow overflow with rounded corners. | |
| avoid-collisions | boolean | true | When true, automatically adjusts positioning to prevent collisions with viewport boundaries. | |
| collision-padding | number | 0 | The distance in pixels from viewport edges where collision detection should occur. | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| loop | boolean | true | When true, keyboard navigation will loop from last item to first and vice versa. | |
| side | enum | bottom | The preferred side where the menu should appear relative to its trigger. | |
| side-offset | number | 0 | The distance in pixels between the menu and its trigger element. | |

#### Events 

- onClickOutside — Event handler called when a click occurs outside the menu content. 
- onCloseTransitionEnd — Event handler called when the closing transition completes. 
- onEscapeKeydown — Event handler called when the Escape key is pressed while the menu is active. 
- onOpenTransitionEnd — Event handler called when the opening transition completes. 
#### Classes 

- bottom — Applied when the menu content is positioned at the bottom of the trigger. 
- bottom-in — Applied when content is positioned at the bottom during the opening transition. 
- bottom-out — Applied when content is positioned at the bottom during the closing transition. 
- close-transition — Applied during the closing transition of the menu. 
- left — Applied when the menu content is positioned to the left of the trigger. 
- left-in — Applied when content is positioned on the left side during the opening transition. 
- left-out — Applied when content is positioned on the left side during the closing transition. 
- open — Applied when the menu is in an open state. 
- open-transition — Applied during the opening transition of the menu. 
- right — Applied when the menu content is positioned to the right of the trigger. 
- right-in — Applied when content is positioned on the right side during the opening transition. 
- right-out — Applied when content is positioned on the right side during the closing transition. 
- top — Applied when the menu content is positioned at the top of the trigger. 
- top-in — Applied when content is positioned at the top during the opening transition. 
- top-out — Applied when content is positioned at the top during the closing transition. 
### Arrow 

An optional visual indicator that points to the trigger element. Must be rendered inside sc-menubar-content or sc-menubar-sub-content. Helps visually connect the menu with its trigger element. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying element for DOM manipulation. | |

#### Classes 

- bottom — Applied when the arrow is positioned at the bottom of the content. 
- left — Applied when the arrow is positioned on the left side of the content. 
- right — Applied when the arrow is positioned on the right side of the content. 
- top — Applied when the arrow is positioned at the top of the content. 
### Item 

A selectable item within the menu. Manages selection state and keyboard navigation while providing proper ARIA attributes for accessibility. 

| Attribute | Type | Default | Description | |
| disabled | boolean | false | When true, prevents the user from selecting this item. | |
| id | string | - | ID that is forwarded to the underlying element for DOM manipulation. | |
| text-value | string | - | Optional text used for typeahead purposes. By default, the typeahead behavior will use the content of the item. Use this when the content is complex, or you have non-textual content inside. | |

#### Events 

- onSelect — Event handler called when the item is clicked or activated via keyboard (Space / Enter). 
#### Classes 

- disabled — Applied when the item is in a disabled state. 
- open — Applied when the item is used as a trigger and its assigned submenu is open. 
### Link Item 

A selectable link item within the menu. Manages selection state and keyboard navigation while providing proper ARIA attributes for accessibility. 

| Attribute | Type | Default | Description | |
| disabled | boolean | false | When true, prevents the user from selecting this item. | |
| download | string | - | Download attribute that is forwarded to the underlying a element. | |
| href | string | - | Specifies the URL or destination that the link points to. For more information, see the MDN documentation. | |
| id | string | - | ID that is forwarded to the underlying element for DOM manipulation. | |
| prerender | enum | - | Controls the prerendering behavior of the linked content. none disables prerendering, moderate provides balanced prerendering and eager prerenders as soon as possible. For more information see the toddle documentation. | |
| rel | string | noopener noreferrer | Specifies the relationship between the current document and the linked document. For security best practices and more information, see the MDN documentation. | |
| target | string | _blank | Determines where the linked content will be displayed. For detailed information about target values and their behaviors, see the MDN documentation. | |
| text-value | string | - | Optional text used for typeahead purposes. By default, the typeahead behavior will use the content of the item. Use this when the content is complex, or you have non-textual content inside. | |

#### Events 

- onSelect — Event handler called when the item is clicked or on keydown (Space / Enter). 
#### Classes 

- disabled — Applied when the item is in a disabled state. 
- open — Applied when the item is used as a trigger and its assigned submenu is open. 
