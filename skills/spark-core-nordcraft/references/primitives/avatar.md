# Avatar — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Avatar** (`/avatar`) — `root › image + fallback`. Image: `src`, `alt`, `cross-origin`, `referrer-policy`;
  event `onLoadingStatusChange`; renders only once loaded (by default). Fallback: `render-delay=0` (ms, anti-flash).

## Official reference (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-avatar-root (Slot: default)
 sc-avatar-image (Slot: default)
 sc-avatar-fallback (Slot: default)
```

## Reference 

### Root 

The container component that manages the coordination between the image and fallback states. Handles the overall layout and positioning of the avatar system. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `id ` | string | – | ID that is forwarded to the underlying HTML element for DOM manipulation. | |

### Image 

The image component that handles loading and rendering of the avatar image. By default, renders only when the image has successfully loaded. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `alt ` | string | – | Alternative text description of the image for accessibility purposes. Should provide a meaningful description of the avatar. | |
| `cross-origin ` | string | – | Configures the CORS behavior for the image request. Useful when loading images from different origins. | |
| `id ` | string | – | ID that is forwarded to the underlying image element for DOM manipulation. | |
| `referrer-policy ` | string | – | Controls how the referrer information is passed when loading the image. | |
| `src ` | string | – | The URL of the avatar image to be displayed. | |

#### Events 

- `onLoadingStatusChange `— Event handler called when the image loading status changes. Provides loading state information for implementing custom loading behaviors. 
### Fallback 

The fallback component that renders during image loading or on error states. Supports delayed rendering to prevent content flashing. 

#### Attributes 

| Attribute | Type | Default | Description | |
| `id ` | string | – | ID that is forwarded to the underlying image element for DOM manipulation. | |
| `render-delay ` | number | `0 ` | The time in milliseconds to delay the fallback rendering. Helps prevent unnecessary flashing of fallback content during quick image loads. | |
