### Arrow 

An optional visual indicator that points to the trigger element. Must be rendered inside sc-select-content. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying element for DOM manipulation. | |

#### Classes 

- bottom — Applied when the arrow is positioned at the bottom of the content. 
- left — Applied when the arrow is positioned on the left side of the content. 
- right — Applied when the arrow is positioned on the right side of the content. 
- top — Applied when the arrow is positioned at the top of the content. 
### Item 

A selectable option within the select content. Manages selection state and keyboard navigation. 

| Attribute | Type | Default | Description | |
| disabled | boolean | false | When true, prevents the user from selecting this item. | |
| id | string | - | ID that is forwarded to the underlying element for DOM manipulation. | |
| text-value | string | - | Optional text used for typeahead purposes. When not provided, the item's content will be used. | |
| value | string | - | The value associated with this item. This value will be submitted when used within a form. | |

#### Events 

- onSelect — Is triggered when the select item is clicked or when it detects a Space or Enter keydown event. 
### Item Indicator 

A visual indicator that shows when an item is selected. Typically rendered as a checkmark or similar icon. 

### Item Text 

The textual content of a select item. Used for typeahead functionality and screen readers. 

### Scroll Area 

A scrollable container that allows scrolling in a select, which is in modal mode. All scrolling outside of this container will be prevented. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying element. | |

## Keyboard 

| Key | Description | |
| Space | When trigger is focused, opens the select. When an item is focused, selects it and closes the select. | |
| Enter | When trigger is focused, opens the select. When an item is focused, selects it and closes the select. | |
| ArrowDown | Opens the select when trigger is focused and focuses the first item. Moves focus to the next item in the list. If focus is on the last item, moves focus to the first item. | |
| ArrowUp | Opens the select when trigger is focused and focuses the last item. Moves focus to the previous item in the list. If focus is on the first item, moves focus to the last item. | |
| Escape | Closes the select and returns focus to the trigger element. | |
