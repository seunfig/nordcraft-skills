# Surface — words, visuals, feedback, hierarchy

Only once lower layers are sound: what users actually encounter.

- **Words:** labels from user vocabulary (see `site-structure.md`), plain language, error copy that says what happened + the next step.
- **Visual hierarchy:** size/weight/colour/spacing/position establishing reading order per screen — one primary action per place unless the flow model says otherwise.
- **Feedback:** every action acknowledges (status/completion/warning/error are distinct signals, never colour-alone).
- **Consistency check:** same object, same treatment across places; inconsistent surface treatment usually signals a conceptual-model gap — send it back down a layer rather than patching pixels.

**Output:** per-place surface decisions (hierarchy, primary action, feedback states) feeding extraction sheets. Design-system *values* still come from the profile/source — this layer decides emphasis and expression, not tokens.
