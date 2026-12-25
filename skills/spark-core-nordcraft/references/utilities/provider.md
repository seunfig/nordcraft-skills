# provider — official reference (Spark Core v1.5.0)

> Fetched 2026-12-25 from https://sparkcoredocs.nordcraft.site/docs/provider.

## Architecture 
ARCHITECTURE 
```
sc-provider
 Slot: default
 Place your app or page here.
```

## Reference 

### Provider 

The root Provider component that manages application-wide behaviors and states. All application content should be placed within this component's default slot to ensure proper functionality of Spark Core components. 

### Context 

- sc-provider / isAndroid — A utility formula that returns true when the application is running on an Android device. This can be used for platform-specific behavior implementation. 
- sc-provider / isIpad — A utility formula that returns true when the application is running on an iPad device. This enables iPad-specific optimizations and behaviors. 
- sc-provider / isIphone — A utility formula that returns true when the application is running on an iPhone device. This allows for iPhone-specific adaptations and behaviors. 
- sc-provider / openModals — An array that contains the IDs of all currently opened modals that have been registered. This can be used to track and manage active modal instances within the application. 
- sc-provider / registerModal — Registers a modal component with the Provider. When at least one modal is registered, the Provider automatically prevents page scrolling to maintain proper modal behavior and accessibility. 
#### registerModal — Parameters 

| Attribute | Type | Default | Description | |
| id | string | - | A unique identifier for the modal being registered. This ID is required and must be unique across all registered modals. | |

- sc-provider / scrollbarCorrection — Returns the calculated padding value applied to the body element when the scroll is prevented. This correction ensures that content doesn't shift when the scrollbar is removed during modal display. In some cases, you want to have access to it. 
- sc-provider / unregisterModal — Removes a modal's registration from the Provider. When no registered modals remain, page scrolling is automatically restored. 
#### unregisterModal — Parameters 

| Attribute | Type | Default | Description | |
| id | string | - | The unique identifier of the modal to unregister. This must match the ID used during registration. | |
