### Arrow 

An optional visual indicator that points to the trigger element. Must be rendered inside sc-dropdown-content or sc-dropdown-sub-content. Helps visually connect the submenu with its trigger element. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying element for DOM manipulation. | |

#### Classes 

- bottom — Applied when the arrow is positioned at the bottom of the content. 
- left — Applied when the arrow is positioned on the left side of the content. 
- right — Applied when the arrow is positioned on the right side of the content. 
- top — Applied when the arrow is positioned at the top of the content. 
### Item 

A selectable item within the dropdown menu. Manages selection state and keyboard navigation while providing proper ARIA attributes for accessibility. 

| Attribute | Type | Default | Description | |
| disabled | boolean | false | When true, prevents the user from selecting this item. | |
| id | string | - | ID that is forwarded to the underlying element for DOM manipulation. | |
| text-value | string | - | Optional text used for typeahead purposes. By default, the typeahead behavior will use the content of the item. Use this when the content is complex, or you have non-textual content inside. | |

#### Events 

- onSelect — Event handler called when the item is clicked or on keydown (Space / Enter). 
#### Classes 

- disabled — Applied when the item is in a disabled state. 
- open — Applied when the item is used as a trigger and its assigned submenu is open. 
### Link Item 

A selectable link item within the dropdown menu. Manages selection state and keyboard navigation while providing proper ARIA attributes for accessibility. 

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
