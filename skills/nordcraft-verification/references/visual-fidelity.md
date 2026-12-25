# Visual-fidelity checks (part of L5)

- **Compare against the pinned source recipe**, not against memory: spacing, radii, type scale/weights, state colours, motion tokens — values traced to the extraction sheet.
- **Themes:** every profile theme screenshotted (never assume only Light/Dark exist).
- **Widths:** the profile's narrowest and widest supported viewports, plus real container width for embedded components.
- **Fonts:** rendering verified with a specimen (glyphs distinguishable from fallback) in each weight actually used; a declared family that fails to load falls back silently.
- **Screenshot limits (state them):** captures are computed-style representations at rest — transient hover/active/focus/open states, animation timing, and cross-origin assets may not appear. Visual pass ≠ interaction pass.
- **Hardcoded-value scan:** any colour/spacing/radius in a component where a semantic token exists is a finding (per governance gates).
