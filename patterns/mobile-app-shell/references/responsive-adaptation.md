# Responsive adaptation

- **Breakpoints from the profile:** use the pinned source's values; this pack prescribes none. Layouts reflow by content priority — what matters most survives narrowing, secondary content yields (wrap/truncate per verification worst-case rules), never clips silently.
- **Zoom/reflow:** layout must hold at 200% browser zoom and enlarged root font sizes (text grows, boxes must grow or wrap — fixed heights are findings).
- **Container vs viewport:** embedded components adapt to their container width, not the screen; test at real container width, not only full-page.
- **Orientation & resize:** resize/rotation preserve state and primary actions; test both orientations where allowed.
- **Evidence:** screenshots at each profile width + narrowest supported; a single-width capture proves nothing about adaptation. Layout-animation claims need runtime evidence (see verification runtime checks).
