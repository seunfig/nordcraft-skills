# Viewport & safe areas

- **Dynamic viewport:** mobile browser chrome collapses/expands; layouts anchored to a fixed `100vh` jump when toolbars show/hide. Prefer dynamic/small-viewport units where the target supports them, and verify — never assume support on the target editor/runtime.
- **Safe areas:** content must clear notches, status bars, and home indicators using the platform safe-area insets (`env(safe-area-inset-*)` where available) applied at the shell level (headers, bottom nav, sheets), not sprinkled per component. Values come from the profile; test on notched and non-notched widths.
- **No horizontal scroll** at the narrowest profile width; no content hidden under fixed chrome — fixed bars reserve their space in layout flow.
- **Orientation:** layouts must survive rotation without losing state or clipping primary actions; verify both orientations if the profile allows rotation.
- Record tested devices/viewports in the verification report; a screenshot at one width does not prove safe-area handling.
