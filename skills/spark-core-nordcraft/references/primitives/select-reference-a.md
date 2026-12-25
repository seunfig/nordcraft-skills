# select — official reference tables (Spark Core v1.5.0)

> Fetched 2026-12-25 from https://sparkcoredocs.nordcraft.site/docs/select. Tables below are the docs' per-part attributes/events/classes. Confirm against the installed package before wiring.

## Reference 

### Root 

The root container that manages the select's state and behavior. Coordinates the interaction between trigger, content, and optional backdrop components. 

| Attribute | Type | Default | Description | |
| default-open | boolean | false | The initial open state of the select when rendered. Use when you do not need to control the state of the select. | |
| default-value | any | any[] | - | The initial selected value when the select is rendered. Use when you do not need to control the selected value. | |
| direction | enum | ltr | The reading direction of the select component. Affects the positioning of the content and arrow. | |
| disabled | boolean | false | When true, prevents the user from interacting with the select. | |
| name | string | - | The name of the select when used within a form. Submitted with its owning form as part of a name/value pair. | |
| open | boolean | false | The controlled open state of the select component. Must be used in conjunction with onOpenChange. | |
| required | boolean | false | When true, indicates that a value must be selected before the owning form can be submitted. | |
| type | enum | single | Defines if the selects acts as a single-select or a multi-select. | |
| value | any | any[] | - | The controlled value of the select. Must be used in conjunction with onValueChange. If type is set to "multiple", it expects an array. | |

#### Events 

- onFocusChange — Event handler called when the currently focused item changes. Includes the value of the item. 
- onOpenChange — Event handler called when the open state of the select changes. 
- onValueChange — Event handler called when the selected value changes. Use the "value" key if type is "single", otherwise use the "values" key. 
### Trigger 

A wrapper component that must contain an sc-button. The button controls the visibility of the select content. By default, the content positions itself relative to this trigger. 

### Icon 

A visual indicator typically used to show the current state of the select. Usually displayed as a chevron or arrow. 

#### Classes 

- open — Applied when the select is in an open state. 
### Portal 

Renders the select backdrop and content. If position is set to fixed, the content is placed in the CSS top layer, ensuring proper stacking context and visibility above other page elements. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| position | enum | absolute | Determines how the select content will be placed on the page. fixed will prevent clipping, but will slightly lag on scroll events. | |

### Backdrop 

An optional overlay that renders behind the select content. Typically used to enhance focus on the select options. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |

#### Classes 

- close-transition — Applied during the closing transition and removed when fully closed. 
- open — Applied when the select is in an open state. 
- open-transition — Applied during the opening transition and removed when fully open. 
### Content 

The container that holds the select options. Manages keyboard interactions and positioning behavior. 

| Attribute | Type | Default | Description | |
| align | enum | center | The preferred alignment against the trigger. May adjust automatically when collisions occur. | |
| align-offset | number | 0 | The offset in pixels from the start or end alignment positions. | |
| aria-label | string | - | Accessible label for the select content container. | |
| aria-labelled-by | string | - | References the ID of the element that labels the select content. | |
| arrow-padding | number | 0 | The padding between the arrow and the edges of the content. Prevents arrow overflow with rounded corners. | |
| avoid-collisions | boolean | true | When true, automatically adjusts positioning to prevent collisions with viewport boundaries. | |
| close-autofocus | boolean | true | When true, returns focus to the trigger element after the select closes. | |
| collision-padding | number | 0 | The distance in pixels from viewport edges where collision detection should occur. | |
| fallback-sides | enum[] | - | Alternative sides to try when the content doesn't fit in its primary position. | |
| hide-when-detached | boolean | false | When true, hides the content when the trigger element becomes fully obscured. | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| match-anchor-width | boolean | false | If true, the content will have the same width as the anchor. | |
| side | enum | bottom | The preferred side where the select content should appear relative to its trigger. | |
| side-offset | number | 0 | The distance in pixels between the select content and its trigger element. | |
| sticky | enum | partial | Controls how the content stays within bounds. partial requires the trigger to be partially visible, while always keeps content in bounds regardless. | |
| update-position-strategy | enum | optimized | Determines how often position updates occur. Use always sparingly as it updates on every animation frame. | |

#### Events 

- onClickOutside — Event handler called when a click occurs outside the select content. 
- onCloseTransitionEnd — Event handler called when the closing transition completes. 
- onEscapeKeydown — Event handler called when the Escape key is pressed while the select is active. 
- onOpenTransitionEnd — Event handler called when the opening transition completes. 
#### Classes 

- bottom — Applied when the select content is positioned at the bottom of the trigger. 
- bottom-in — Applied when content is positioned at the bottom during opening. 
- bottom-out — Applied when content is positioned at the bottom during closing. 
- close-transition — Applied during the closing transition. 
- left — Applied when the select content is positioned to the left of the trigger. 
- left-in — Applied when content is positioned on the left side during opening. 
- left-out — Applied when content is positioned on the left side during closing. 
- open — Applied when the select is in an open state. 
- open-transition — Applied during the opening transition. 
- right — Applied when the select content is positioned to the right of the trigger. 
- right-in — Applied when content is positioned on the right side during opening. 
- right-out — Applied when content is positioned on the right side during closing. 
- top — Applied when the select content is positioned at the top of the trigger. 
- top-in — Applied when content is positioned at the top during opening. 
- top-out — Applied when content is positioned at the top during closing. 
