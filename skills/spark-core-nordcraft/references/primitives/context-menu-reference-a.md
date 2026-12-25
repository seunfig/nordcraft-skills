# context-menu — official reference tables (Spark Core v1.5.0)

> Fetched 2026-12-25 from https://sparkcoredocs.nordcraft.site/docs/context-menu. Tables below are the docs' per-part attributes/events/classes. Confirm against the installed package before wiring.

## Reference 

### Root 

The root container that manages the state and behavior of the context menu system. Coordinates the interaction between triggers and contents. Handles right-click and long press events to display the menu at the appropriate position. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `direction ` | enum | `ltr ` | The reading direction of the context menu. Affects the positioning of submenus and keyboard navigation behavior. | |
| `modal ` | boolean | `true ` | When true, interaction with elements outside the context menu will be disabled and only menu content will be visible to screen readers. | |

#### Events 

- `onOpenChange `— Event handler called when the open state of the context menu changes. 
### Trigger 

Area that listens for right click or long press events to open the context menu. Provides the interaction point for displaying the menu. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `disabled ` | boolean | `false ` | When true, prevents the user from triggering the context menu in this area. | |

### Portal 

Renders the context menu content into the CSS top layer, ensuring proper stacking context and visibility above other page elements. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `id ` | string | – | ID that is forwarded to the underlying container for DOM manipulation. | |
| `position ` | enum | `fixed ` | Determines how the context menu content will be placed on the page. fixed will prevent clipping, but will slightly lag on scroll events. | |

### Content 

The container that holds the context menu items. Manages keyboard interactions, focus behavior, and positioning relative to the trigger point. Implements proper ARIA attributes for accessibility and handles collision detection with viewport boundaries. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `align-offset ` | number | `0 ` | The offset in pixels from the start or end alignment positions. | |
| `aria-label ` | string | – | Accessible label for the context menu content when a visible label is not present. | |
| `aria-labelled-by ` | string | – | References the ID of the element that labels the menu content. | |
| `avoid-collisions ` | boolean | `true ` | When true, automatically adjusts positioning to prevent collisions with viewport boundaries. | |
| `collision-padding ` | number | `0 ` | The distance in pixels from viewport edges where collision detection should occur. | |
| `id ` | string | – | ID that is forwarded to the underlying container for DOM manipulation. | |
| `loop ` | boolean | `false ` | When true, keyboard navigation will loop from last item to first and vice versa. | |

#### Events 

- `onClickOutside `— Event handler called when a click occurs outside the context menu content. 
- `onCloseTransitionEnd `— Event handler called when the closing transition completes. 
- `onEscapeKeydown `— Event handler called when the Escape key is pressed while the context menu is active. 
- `onOpenTransitionEnd `— Event handler called when the opening transition completes. 
#### Classes 

- `close-transition `— Applied during the closing transition of the context menu. 
- `left `— Applied when the context menu content is positioned to the left of the trigger point. 
- `left-in `— Applied when content is positioned on the left side during the opening transition. 
- `left-out `— Applied when content is positioned on the left side during the closing transition. 
- `open `— Applied when the context menu is in an open state. 
- `open-transition `— Applied during the opening transition of the context menu. 
- `right `— Applied when the context menu content is positioned to the right of the trigger point. 
- `right-in `— Applied when content is positioned on the right side during the opening transition. 
- `right-out `— Applied when content is positioned on the right side during the closing transition. 
### Item 

A menu item within the context menu. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `disabled ` | boolean | `false ` | When true, prevents the user from selecting this item. | |
| `id ` | string | – | ID that is forwarded to the underlying element for DOM manipulation. | |
| `text-value ` | string | – | Optional text used for typeahead purposes. By default, the typeahead behavior will use the content of the item. Use this when the content is complex or you have non-textual content inside. | |

#### Events 

- `onSelect `— Event handler called when the item is clicked or has a keydown event (Space or Enter). 
#### Classes 

- `disabled `— Applied when the item is in a disabled state. 
- `open `— Applied when the item is used as a trigger and its assigned sub-menu is open. 
### Link Item 

A selectable link item within the context menu. Manages selection state and keyboard navigation while providing proper ARIA attributes for accessibility. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `disabled ` | boolean | `false ` | When true, prevents the user from selecting this item. | |
| `download ` | string | – | Download attribute that is forwarded to the underlying a element. | |
| `href ` | string | – | Specifies the URL or destination that the link points to. For more information, see the MDN documentation. | |
| `id ` | string | – | ID that is forwarded to the underlying element for DOM manipulation. | |
| `prerender ` | string | – | Controls the prerendering behavior of the linked content. none disables prerendering, moderate provides balanced prerendering and eager prerenders as soon as possible. For more information see the Nordcraft documentation. | |
| `rel ` | string | `noopener noreferrer ` | Specifies the relationship between the current document and the linked document. For security best practices and more information, see the MDN documentation. | |
| `target ` | string | `_blank ` | Determines where the linked content will be displayed. For detailed information about target values and their behaviors, see the MDN documentation. | |
| `text-value ` | string | – | Optional text used for typeahead purposes. By default, the typeahead behavior will use the content of the item. Use this when the content is complex, or you have non-textual content inside. | |

#### Events 

- `onSelect `— Event handler called when the item is clicked or on keydown (Space / Enter). 
#### Classes 

- `disabled `— Applied when the item is in a disabled state. 
- `open `— Applied when the item is used as a trigger and its assigned submenu is open. 
### Checkbox Item 

A menu item that can be checked, unchecked, or set to an indeterminate state. Implements proper ARIA attributes for accessibility. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `checked ` | boolean | – | The controlled checked state of the item. Must be used in conjunction with onCheckedChange. | |
| `disabled ` | boolean | `false ` | When true, prevents the user from interacting with this item. | |
| `id ` | string | – | ID that is forwarded to the underlying element for DOM manipulation. | |
| `text-value ` | string | – | Optional text used for typeahead purposes. By default, the typeahead behavior will use the content of the item. | |

#### Events 

- `onCheckedChange `— Event handler called when the checked state of the item changes. 
#### Classes 

- `checked `— Applied when the item is in a checked state. 
- `disabled `— Applied when the item is in a disabled state. 
- `indeterminate `— Applied when the item is in an indeterminate state. 
### Checkbox Indicator 

Visual indicator that displays when its parent checkbox item is checked or indeterminate. Can be styled directly or used as a wrapper for an icon. 

#### Classes 

- `checked `— Applied when the parent checkbox item is in a checked state. 
- `indeterminate `— Applied when the parent checkbox item is in an indeterminate state. 
