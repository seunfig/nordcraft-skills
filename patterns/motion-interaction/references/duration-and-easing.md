# Duration & easing budgets

UI animations stay **under ~300ms**; longer only for marketing/explanatory pieces.

| Element | Duration |
|---|---|
| Button press feedback | 100–160ms |
| Tooltips, small popovers | 125–200ms |
| Dropdowns, selects | 150–250ms |
| Modals, drawers/sheets | 200–500ms |

**Easing:** entering/exiting → ease-out (immediate movement feels responsive); moving/morphing on screen → ease-in-out; hover/colour → ease; constant motion → linear. **Never ease-in for UI** — it delays the exact moment the user is watching. Built-in easings are weak; when the profile/source defines curves use those, otherwise strong custom defaults: ease-out `cubic-bezier(0.23, 1, 0.32, 1)`, ease-in-out `cubic-bezier(0.77, 0, 0.175, 1)`, drawer `cubic-bezier(0.32, 0.72, 0, 1)`. Perceived speed: a fast spinner and a 180ms select *feel* faster at equal load time — but never use motion to disguise functional latency the user needs to see.

**Springs (where supported):** critically damped (no overshoot) is the default for UI; slight bounce (damping ~0.8) only when a gesture carried momentum (flick/drag release, drag-to-dismiss). Springs earn their keep through interruptibility — animating from the *current* (presentation) value and carrying velocity through reversals, never restarting from the target value.
