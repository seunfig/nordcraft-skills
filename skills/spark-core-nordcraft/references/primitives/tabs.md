# Tabs — Spark Core v1.5.0

> Family: . Extracted from baseline §9. Confirm the full contract on the component docs page and in the installed package before wiring.

- **Tabs** (`/tabs`) — `root › list › trigger(sc-button, value)… + indicator(optional, auto-positions/sizes)`, `content(value)…`.
  Root: `value/default-value`, `direction=ltr`, `manual-mode=false` (false = activate on focus; true = only on click/Enter/Space),
  `orientation=horizontal`; `onValueChange`. List: `loop=true`, aria-labels. Trigger: `disabled`, `value`.
  Content shown when its `value` matches active tab. ⚠ v1.4.5 fixed double `onValueChange` per click.

## Official reference (v1.5.0, fetched 2026-12-25)

## Architecture 
ARCHITECTURE 
```
sc-tabs-root
 Slot: default
 sc-tabs-list
 Slot: default
 sc-tabs-trigger
 Slot: default
 You need to place an sc-button here.
 sc-button
 sc-tabs-indicator
 sc-tabs-content
 Slot: default
```

## Reference 

### Root 

The root container that manages the state and behavior of the tabs system. Coordinates the interaction between triggers, content panels, and the optional indicator. 

#### Attributes 

| Attribute | Type | Default | Description | |
| default-value | string | - | The initial active tab when rendered. Use when you do not need to control the active tab state. | |
| direction | enum | ltr | The reading direction of the tabs. Affects the keyboard navigation and visual presentation. | |
| manual-mode | boolean | false | When true, tab panels are only activated by clicking the tab trigger. When false, tab panels activate automatically when their triggers receive focus. | |
| orientation | enum | horizontal | The orientation of the tab list. Affects keyboard navigation and visual layout of the tabs. | |
| value | string | - | The controlled active tab value. Must be used in conjunction with onValueChange. | |

#### Events 

- `onValueChange `— Event handler called when the active tab changes. 
#### Classes 

- `direction-rtl `— Applied when the reading direction is right-to-left. 
- `orientation-vertical `— Applied when the tab list orientation is vertical. 
### List 

The container for tab triggers that provides proper keyboard navigation and ARIA attributes. Manages focus behavior and keyboard interactions between tabs. 

#### Attributes 

| Attribute | Type | Default | Description | |
| aria-label | string | - | Accessible label for the tab list when a visible label is not present. | |
| aria-labelled-by | string | - | References the ID of the element that labels the tabs list. | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| loop | boolean | true | When true, keyboard navigation will loop from last tab to first and vice versa. | |

#### Classes 

- `orientation-vertical `— Applied when the tab list orientation is vertical. 
### Trigger 

A wrapper component that must contain an sc-button. The button controls the visibility of its associated tab panel and automatically receives the appropriate ARIA attributes. 

#### Attributes 

| Attribute | Type | Default | Description | |
| disabled | boolean | false | When true, prevents the user from interacting with the tab. | |
| value | string | - | A unique value that associates this trigger with its corresponding content panel. | |

### Indicator 

An optional visual element that highlights the currently selected tab. By default, it automatically positions and sizes itself to match the active tab trigger. 

### Content 

The container that holds the content for a specific tab panel. Content is shown when its corresponding trigger is active and automatically receives proper ARIA attributes. 

#### Attributes 

| Attribute | Type | Default | Description | |
| id | string | - | ID that is forwarded to the underlying container for DOM manipulation. | |
| value | string | - | A unique value that associates this content with its corresponding trigger. Content is displayed when this value matches the active tab value. | |

## Keyboard 

| Key | Description | |
| Tab | When focus enters the tab list, focuses the active trigger. When a trigger is focused, moves focus to the active content panel. | |
| ArrowDown | When vertical, moves focus to the next trigger and activates its associated content unless manual-mode is enabled. | |
| ArrowUp | When vertical, moves focus to the previous trigger and activates its associated content unless manual-mode is enabled. | |
| ArrowRight | When horizontal, moves focus to the next trigger in ltr or the previous trigger in rtl, and activates its associated content unless manual-mode is enabled. | |
| ArrowLeft | When horizontal, moves focus to the previous trigger in ltr or the next trigger in rtl, and activates its associated content unless manual-mode is enabled. | |
| Home | Moves focus to the first trigger and activates its associated content. | |
| End | Moves focus to the last trigger and activates its associated content. | |
