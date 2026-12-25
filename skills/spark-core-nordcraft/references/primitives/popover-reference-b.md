### Arrow 

An optional visual indicator that points to the anchor element. Must be rendered inside sc-popover-content. Helps visually connect the popover content with its trigger or anchor element. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying element for DOM manipulation. | |

#### Classes 

- bottom — Applied when the arrow is positioned at the bottom of the popover content. 
- left — Applied when the arrow is positioned on the left side of the popover content. 
- right — Applied when the arrow is positioned on the right side of the popover content. 
- top — Applied when the arrow is positioned at the top of the popover content. 
### Close 

A wrapper for an sc-button that handles popover closure. Automatically assigns appropriate ARIA roles to the button. 

### Scroll Area 

A scrollable container that allows scrolling in a popover, which is in modal mode. All scrolling outside of this container will be prevented. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying HTML element for DOM manipulation. | |
| role | string | - | Optional role that is forwarded to the underlying element. | |

## Keyboard 

| Key | Description | |
| Space | Toggles the popover open state. | |
| Enter | Toggles the popover open state. | |
| Tab | Moves focus to the next focusable element within the popover. | |
| Shift+Tab | Moves focus to the previous focusable element within the popover. | |
| Escape | Closes the popover and returns focus to the trigger or anchor element. | |
