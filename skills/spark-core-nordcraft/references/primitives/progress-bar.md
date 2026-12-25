# Progress Bar — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Progress Bar** (`/progress-bar`) — `root › indicator` (auto-sizes from `value`/`max-value`).
  Root: `value`, `max-value`, `aria-label`, `aria-valuetext`. No controlled/uncontrolled pair — it's presentational.

## Official reference (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-progress-bar-root // Slot: default
 sc-progress-bar-indicator
```

## Reference 

### Root 

The root container that manages the progress bar's state and behavior. Coordinates the interaction between the indicator and accessibility attributes. 

| Attribute | Type | Default | Description | |
| aria-label | string | - | Defines an accessible label for the progress bar when a visible label is not present. | |
| aria-valuetext | string | - | Provides a human-readable text alternative that describes the progress value. Useful for conveying more specific progress information to screen readers. | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| max-value | number | - | The maximum value that represents 100% progress. Used to calculate the relative progress percentage. | |
| value | number | - | The current progress value. Must be less than or equal to max-value. | |

### Indicator 

The visual element that represents the current progress. Automatically sizes itself based on the current value relative to the maximum value while maintaining proper ARIA attributes for accessibility. 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying element for DOM manipulation. | |
