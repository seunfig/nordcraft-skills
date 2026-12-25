# swipe-handler — official reference (Spark Core v1.5.0)

> Fetched 2026-12-25 from https://sparkcoredocs.nordcraft.site/docs/swipe-handler.

## Architecture 
ARCHITECTURE 
```
sc-swipe-handler
```

## Reference 

### Swipe Handler 

This is a non-visual component that manages swipe interactions within a specified container. It listens for touch events and controls the movement and dismissal behavior of the target element based on configured parameters. 

#### Attributes 

| Attribute | Type | Default | Description | |
| container-id | string | - | Specifies the ID of the container element that will receive the swipe functionality. This attribute is required for the component to function properly. | |
| directions | enum[] | bottom | Defines the allowed swipe directions for the element. Multiple directions can be specified to enable different dismissal paths. Each direction affects how the element responds to swipe gestures. | |
| disabled | boolean | false | When set to true, the swipe functionality is disabled, and the element will not respond to swipe gestures. | |
| dismiss-factor | number | 0.5 | Determines the threshold distance required for a successful dismissal, expressed as a percentage of the element's size. A value of 0.5 means the element must be swiped 50% of its height or width (depending on direction) to trigger dismissal. | |
| dismiss-speed | number | 1 | Defines the minimum swipe velocity (in pixels per millisecond) required to trigger a dismissal. This lets quick gestures dismiss the element even if the dismiss-factor threshold hasn't been met. | |

#### Events 

- onSnapBack — Triggered when a swipe gesture ends without meeting the dismissal criteria, indicating that the element should return to its original position. 
- onSwipeOut — Triggered when a successful dismissal occurs, either by exceeding the dismiss-factor threshold or meeting the dismiss-speed requirement.
