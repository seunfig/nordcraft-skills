### Checkbox Item 

A menu item that can be checked, unchecked, or set to an indeterminate state. Implements proper ARIA attributes for accessibility and manages its selection state independently. 

| Attribute | Type | Default | Description | |
| checked | boolean | - | The controlled checked state of the item. Must be used in conjunction with onCheckedChange. | |
| disabled | boolean | false | When true, prevents the user from interacting with this item. | |
| id | string | - | ID that is forwarded to the underlying element for DOM manipulation. | |
| text-value | string | - | Optional text used for typeahead purposes. By default, the typeahead behavior will use the content of the item. | |

#### Events 

- onCheckedChange — Event handler called when the checked state of the item changes. 
#### Classes 

- checked — Applied when the item is in a checked state. 
- disabled — Applied when the item is in a disabled state. 
- indeterminate — Applied when the item is in an indeterminate state. 
### Checkbox Indicator 

Visual indicator that displays when its parent checkbox item is checked or indeterminate. Can be styled directly or used as a wrapper for an icon to provide visual feedback of the item's state. 

#### Classes 

- indeterminate — Applied when the parent checkbox item is in an indeterminate state. 
- open — Applied when the parent checkbox item is in a checked state. 
### Radio Group 

A container for grouping multiple radio items. Ensures that only one item in the group can be selected at a time, maintaining proper ARIA attributes for accessibility. 

| Attribute | Type | Default | Description | |
| value | string | - | The value of the currently selected radio item in the group. Must be used in conjunction with onValueChange. | |

#### Events 

- onValueChange — Event handler called when the selected value in the radio group changes. 
### Radio Group Item 

A selectable item within a radio group that can only be selected exclusively within its group. Implements appropriate ARIA attributes for accessibility and manages its selection state within the group context. 

| Attribute | Type | Default | Description | |
| disabled | boolean | false | When true, prevents the user from selecting this item. | |
| id | string | - | ID that is forwarded to the underlying element for DOM manipulation. | |
| text-value | string | - | Optional text used for typeahead purposes. By default, the typeahead behavior will use the content of the item. | |
| value | string | - | The unique value of the item. Used to identify the selected item within the radio group. | |

#### Events 

- onSelect — Event handler called when the radio item is selected. 
#### Classes 

- checked — Applied when the radio item is in a selected state. 
- disabled — Applied when the radio item is in a disabled state. 
### Radio Group Indicator 

Visual indicator that displays when its parent radio item is selected. Can be styled directly or used as a wrapper for an icon to provide visual feedback of the selection state. 

#### Classes 

- checked — Applied when the parent radio item is in a selected state. 
### Sub 

Container component that manages the state and behavior of a submenu. Coordinates the interaction between trigger and content components, enabling nested menu structures. 

| Attribute | Type | Default | Description | |
| default-open | boolean | false | The initial open state of the submenu when rendered. Use when you do not need to control its open state. | |
| open | boolean | - | The controlled open state of the submenu. Must be used in conjunction with onOpenChange. | |

#### Events 

- onOpenChange — Event handler called when the open state of the submenu changes. 
### Sub Trigger 

A wrapper component that must contain an sc-menubar-item. Controls the visibility of its submenu and automatically receives appropriate ARIA attributes for accessibility. 

### Sub Portal 

Renders the submenu content into the CSS top layer, ensuring proper stacking context and visibility above other page elements, including its parent menu. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |

### Sub Content 

The container that holds the submenu content. Manages keyboard interactions and positioning behavior while maintaining proper focus management within the submenu context. 

| Attribute | Type | Default | Description | |
| align-offset | number | 0 | The offset in pixels from the start or end alignment positions. | |
| aria-label | string | - | Accessible label for the submenu content when a visible label is not present. | |
| aria-labelled-by | string | - | References the ID of the element that labels the submenu content. | |
| arrow-padding | number | 0 | The padding between the arrow and the edges of the content. Prevents arrow overflow with rounded corners. | |
| avoid-collisions | boolean | true | When true, automatically adjusts positioning to prevent collisions with viewport boundaries. | |
| collision-padding | number | 0 | The distance in pixels from viewport edges where collision detection should occur. | |
| fallback-sides | string[] | - | Alternative sides to try when the content doesn't fit in its primary position. | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| loop | boolean | false | When true, keyboard navigation will loop from last item to first and vice versa. | |
| side-offset | number | 0 | The distance in pixels between the submenu content and its trigger element. | |

#### Events 

- onClickOutside — Event handler called when a click occurs outside the submenu content. 
- onCloseTransitionEnd — Event handler called when the closing transition completes. 
- onEscapeKeydown — Event handler called when the Escape key is pressed while the submenu is active. 
- onOpenTransitionEnd — Event handler called when the opening transition completes. 
#### Classes 

- bottom — Applied when the submenu content is positioned at the bottom of the trigger. 
- bottom-in — Applied when content is positioned at the bottom during the opening transition. 
- bottom-out — Applied when content is positioned at the bottom during the closing transition. 
- close-transition — Applied during the closing transition of the submenu. 
- left — Applied when the submenu content is positioned to the left of the trigger. 
- left-in — Applied when content is positioned on the left side during the opening transition. 
- left-out — Applied when content is positioned on the left side during the closing transition. 
- open — Applied when the submenu is in an open state. 
- open-transition — Applied during the opening transition of the submenu. 
- right — Applied when the submenu content is positioned to the right of the trigger. 
- right-in — Applied when content is positioned on the right side during the opening transition. 
- right-out — Applied when content is positioned on the right side during the closing transition. 
- top — Applied when the submenu content is positioned at the top of the trigger. 
- top-in — Applied when content is positioned at the top during the opening transition. 
- top-out — Applied when content is positioned at the top during the closing transition. 
## Keyboard 

| Key | Description | |
| Space | When focus is on a menu item, activates the item or toggles its checked state. | |
| Enter | When focus is on a menu item, activates the item or toggles its checked state. | |
| ArrowDown | Moves focus to the next menu item. When focus is on the last item, moves focus to the first item if loop is enabled. | |
| ArrowUp | Moves focus to the previous menu item. When focus is on the first item, moves focus to the last item if loop is enabled. | |
| ArrowRight | When focus is on a sc-menubar-sub-trigger, opens its submenu when direction is ltr, or closes it when direction is rtl. | |
| ArrowLeft | When focus is on a sc-menubar-sub-trigger, closes its submenu when direction is ltr, or opens it when direction is rtl. | |
| Escape | Closes the active menu and returns focus to its trigger element. | |
