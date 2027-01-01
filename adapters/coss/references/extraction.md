# coss extraction record

Complete in the consuming project, one record per family or pattern. Use unknown or deferred rather than backfilling guesses. Link evidence, not just conclusions.

## Source and scope

- Profile ID/revision; skills SHA; source repository and SHA; family slug; task; approved workflow and scope.
- Exact docs, implementation, styles, registry entries, particle IDs and imports. Record license path and notice obligations for code, icons, fonts and sample assets separately.
- List primary exports versus legacy aliases. Identify local state, public controlled and default inputs, emitted values, application-owned state and runtime-only dependencies.

| Responsibility | Existing candidates and evidence | Reuse decision and reason | Behavior owner | Public inputs, outputs and slots | Gaps and approval |
| --- | --- | --- | --- | --- | --- |
| … | … | … | … | … | … |

| Part and variant | State and trigger | Source rule and resolved value | Theme and breakpoint | Target token or composition | Difference and test |
| --- | --- | --- | --- | --- | --- |
| … | … | … | … | … | … |

Check combined states: disabled plus pending, invalid plus focused, empty plus required. Compare hover-capable devices with touch. Separate numerical input width from visual size. For each controlled value test parent rejection and external reset. For uncontrolled state test initialization and reset. Never maintain a second source of truth.

## Select only relevant probes

These are acceptance criteria, not executed results. Paths below refer to the reference snapshot linked from the adapter; recheck IDs at other pins.

| Probe | Expected reasoning | Reject |
| --- | --- | --- |
| p-card-1 and p-field-1 | Trace the nested form controls including Select. Card owns layout, Field connects label/help/error to the actual control. Use unique associations across repeated fields. Explicitly scope omissions. | A Card that owns submission or a Field that always creates another input. |
| p-button-40 | Discover Group, separator, Spinner, Tooltip, Toast and actual Button. Keep cancellation and progress with the caller. Check polite status and an accessible cancel name. | Simulated download logic in Button or nested triggers. |
| Dialog vs Alert Dialog | Use Popup for the overlay and Panel for the Dialog body, not an invented Alert Dialog part. Test initial focus, Escape, restoration and scrolling. | A second focus trap or accidental form submission by Cancel. |
| Select, Combobox, Autocomplete and Command | Separate option identity, visible label, query, highlighted item and committed selection. Check initial label, empty results, keyboard commit and async reorder. Defer missing editable-list behavior. | Substituting a plain Select for free text or navigation search. |
| Slider | Compare migration advice with registry/default/ui/slider.tsx. Normalizing scalar values for thumb rendering does not establish the external event shape. Inspect installed change and commit events for one and two thumbs. | Assuming all payloads are arrays without observing them. |
| Segmented control | Choose links, radio or toggle behavior by intent. Tabs may share sizing without sharing semantics. Test current page versus checked versus pressed. | Giving every segmented surface a tab role. |

## Handoff

List blockers by responsibility; include proposed alternatives, review owner and whether the rest can proceed independently. Attach a dependency-ordered batch and test cases to the agreement. After separate implementation approval, record expected vs observed results, viewport, theme, input method, evidence location and remaining risks. Screenshots alone cannot establish interaction or component reuse.
