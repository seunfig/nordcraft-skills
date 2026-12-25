# popover — official reference tables (Spark Core v1.5.0)

> Fetched 2026-12-25 from https://sparkcoredocs.nordcraft.site/docs/popover. Tables below are the docs' per-part attributes/events/classes. Confirm against the installed package before wiring.

## Reference 

### Root 

The root container that manages the state and behavior of the popover system. Coordinates the interaction between trigger, content and optional backdrop. 

| Attribute | Type | Default | Description | |
| anchor-id | string | - | Allows you to override the anchor id from the outside. | |
| default-open | boolean | false | The initial open state of the popover when rendered. Use when you do not need to control its open state. | |
| modal | boolean | false | When true, interaction with elements outside the popover will be disabled and only popover content will be visible to screen readers. | |
| open | boolean | - | The controlled open state of the popover. Must be used in conjunction with onOpenChange. | |

#### Events 

- onOpenChange — Event handler called when the open state of the popover changes. 
### Trigger 

A wrapper component that must contain an sc-button. The button controls the visibility of the popover content. By default, the content positions itself relative to this trigger. 

| Attribute | Type | Default | Description | |
| trigger-keys | string[] | - | You can define additional key codes that will trigger the popover to open. | |

#### Events 

- onClick — Triggered when the sc-button in the trigger is clicked or activated via keyboard. 
- onKeydown — Triggered on keydown of the sc-button in the trigger. 
### Anchor 

An optional element that serves as a positioning reference for the sc-popover-content. When not used, the content positions itself relative to the trigger element. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulations. | |

### Portal 

Renders the backdrop and content. If position is set to fixed, the content is placed in the CSS top layer, ensuring proper stacking context and visibility above other page elements. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| position | enum | absolute | Determines how the popover content will be placed on the page. fixed will prevent clipping, but will slightly lag on scroll events. | |

### Backdrop 

An optional overlay that renders behind the popover content. Typically used in conjunction with the modal attribute to enhance focus on the popover content. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |

#### Classes 

- open — Applied when the popover is in an open state. 
- open-transition — Applied during the opening transition and removed when fully open. 
- close-transition — Applied during the closing transition and removed when fully closed. 
### Content 

The container that holds the popover's content. Manages keyboard interactions, focus behavior, and positioning relative to the anchor or trigger element. Implements proper ARIA attributes for accessibility and handles collision detection with viewport boundaries. 

| Attribute | Type | Default | Description | |
| align | enum | center | The preferred alignment against the anchor. May adjust automatically when collisions occur. | |
| align-offset | number | 0 | The offset in pixels from the start or end alignment positions. | |
| aria-label | string | - | Accessible label for the popover content container. | |
| aria-labelled-by | string | - | Used to define the accessible label for the popover container. | |
| arrow-padding | number | 0 | The padding between the arrow and the edges of the content. Prevents arrow overflow with rounded corners. | |
| avoid-collisions | boolean | true | When true, automatically adjusts positioning to prevent collisions with viewport boundaries. | |
| close-autofocus | boolean | true | When true, returns focus to the trigger or anchor element after the popover closes. | |
| collision-padding | number | 0 | The distance in pixels from viewport edges where collision detection should occur. Accepts a single number or a partial padding object like {top: 20, left: 16}. | |
| fallback-sides | enum[] | - | Alternative sides to try when the content doesn't fit in its primary position. | |
| hide-when-detached | boolean | false | When true, hides the content when the trigger element becomes fully obscured. | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| match-anchor-width | boolean | false | If true, the content will have the same width as the anchor. | |
| open-autofocus | boolean | true | When true, automatically focuses the first focusable element in the content when opened. | |
| side | enum | bottom | The preferred side where the popover should appear relative to its anchor. | |
| side-offset | number | 0 | The distance in pixels between the popover and its anchor element. | |
| sticky | enum | partial | Controls how the content stays within bounds. partial requires the trigger to be partially visible, while always keeps content in bounds regardless. | |
| update-position-strategy | enum | optimized | Determines how often position updates occur. Use always sparingly as it updates on every animation frame. | |

#### Events 

- onClickOutside — Event handler called when a click occurs outside the popover. 
- onEscapeKeydown — Event handler called when the Escape key is pressed while the popover is active. 
- onCloseAutofocus — Event handler called after focus is managed during popover closure. 
- onOpenAutofocus — Event handler called after focus is managed during popover opening. 
- onOpenTransitionEnd — Event handler called when the opening transition completes. 
- onCloseTransitionEnd — Event handler called when the closing transition completes. 
#### Classes 

- bottom — Applied when the popover content is positioned at the bottom of the trigger. 
- bottom-in — Applied when content is positioned at the bottom during the opening transition. 
- bottom-out — Applied when content is positioned at the bottom during the closing transition. 
- close-transition — Applied during the closing transition of the popover. 
- left — Applied when the popover content is positioned to the left of the trigger. 
- left-in — Applied when content is positioned on the left side during the opening transition. 
- left-out — Applied when content is positioned on the left side during the closing transition. 
- open — Applied when the popover is in an open state. 
- open-transition — Applied during the opening transition of the popover. 
- right — Applied when the popover content is positioned to the right of the trigger. 
- right-in — Applied when content is positioned on the right side during the opening transition. 
- right-out — Applied when content is positioned on the right side during the closing transition. 
- top — Applied when the popover content is positioned at the top of the trigger. 
- top-in — Applied when content is positioned at the top during the opening transition. 
- top-out — Applied when content is positioned at the top during the closing transition. 
