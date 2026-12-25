# Separator — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Separator** (`/separator`) — single `sc-separator-root`: `orientation=horizontal`, `decorative=false`
  (decorative=true removes it from the accessibility tree). Class `orientation-vertical`.

## Official reference (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-separator-root
```

## Reference 

### Root 

The root separator component that renders either an accessible divider or a decorative element based on its configuration. When non-decorative, it automatically implements the appropriate ARIA attributes for accessibility. 

| Attribute | Type | Default | Description | |
| decorative | boolean | false | When true, indicates that the separator is purely visual and carries no semantic meaning. This removes the separator from the accessibility tree and omits ARIA attributes. | |
| orientation | enum | horizontal | The orientation of the separator. When set to vertical, the separator will span vertically. | |

#### Classes 

- orientation-vertical — Applied when the separator's orientation is vertical.
