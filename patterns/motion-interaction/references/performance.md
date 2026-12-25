# Motion performance

- **Animate `transform` and `opacity` only.** Animating width/height/padding/margin triggers layout + paint; transform/opacity stay on the compositor.
- **Specify exact properties** in transitions — never `transition: all`.
- **CSS variables are inherited:** changing a CSS variable on a container recalculates styles for all descendants. Per-frame updates (drag positions) must write `transform` directly on the element, not a shared `--swipe-amount`-style variable.
- **Main-thread vs off-thread:** CSS transitions/animations stay smooth under load; per-frame JS animation (layout animations, motion values updated every frame) drops frames when the page is busy. Prefer CSS transitions for predetermined motion; reserve JS-driven motion for genuinely dynamic values, and test under realistic load.
- **`will-change` sparingly:** only where motion is imminent and measured; blanket hints waste memory.
- **Heavy blur is expensive** (notably some mobile engines): keep masking blur small and brief, verify on the weakest target device class in the profile.
- If an animation hitches only under load, that is a finding — record the condition, do not paper over it with a longer duration.
