# roving-focus — official reference (Spark Core v1.5.0)

> Fetched 2026-12-25 from https://sparkcoredocs.nordcraft.site/docs/roving-focus.

## Architecture 
ARCHITECTURE 
```
sc-roving-focus
```

## Reference 

### Roving Focus 

This is a non-visual component that manages focus behavior within a given container. It listens for keyboard events and controls focus movement among child elements, ensuring a consistent and accessible navigation experience. 

#### Attributes 

| Attribute | Type | Default | Description | |
| direction | enum | ltr | Defines the direction of focus movement. Use ltr for left-to-right or rtl for right-to-left layouts. This setting affects how the arrow keys navigate through elements. | |
| disabled | boolean | false | If true, the roving focus functionality is disabled. | |
| element-id | string | - | Specifies the ID of the container element that will receive the roving focus event listeners. This attribute is required for the component to function properly. | |
| focus-selector | string | - | Defines the CSS selector used to identify focusable elements within the container. This selector determines which elements can receive focus through keyboard navigation. | |
| loop | boolean | true | When set to true, the focus will loop from the last element to the first element (and vice versa) when using arrow keys for navigation. | |
| orientation | enum | horizontal | The orientation of the focus movement. Defines how the arrow keys function: horizontal uses left/right arrows, while vertical uses up/down arrows. | |
| single-tabfocus | boolean | false | When set to true, only one element inside the container will be focusable via the Tab key. All other elements can only be focused using the Arrow keys. This improves keyboard navigation efficiency. | |

#### Events 

- onFocusElement — Triggered when an element within the container receives focus through the roving focus navigation. This event can be used to implement custom behaviors when focus changes. 
## Keyboard 

| Key | Description | |
| Arrow Left | When orientation is set to horizontal, moves focus to the previous element based on the specified direction and loop settings. In rtl mode, this moves focus to the next element. | |
| Arrow Right | When orientation is set to horizontal, moves focus to the next element based on the specified direction and loop settings. In rtl mode, this moves focus to the previous element. | |
| Arrow Up | When orientation is set to vertical, moves focus to the previous element based on the specified direction and loop settings. | |
| Arrow Down | When orientation is set to vertical, moves focus to the next element based on the specified direction and loop settings. | |
