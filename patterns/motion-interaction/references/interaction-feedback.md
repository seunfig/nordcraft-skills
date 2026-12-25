# Interaction feedback values

- **Press feedback:** respond on press-down, not release. Subtle scale 0.95–0.98 on `:active` (0.97 is the usual value) with a short transform transition (100–160ms). Applies to any pressable element; children scale with it — visually fine.
- **Origin-aware entrances:** popovers/menus scale from their trigger, not centre (modals are exempt — centred, unanchored). Where the primitive exposes side/origin styling, anchor to the trigger side; verify the style property exists in the editor before relying on it.
- **Tooltips:** delay before first show; once one tooltip is open, adjacent tooltips appear instantly with no animation (Spark `delay-duration` is the profile/source value to map, not a global preset).
- **Asymmetric timing:** deliberate actions may be slow (hold-to-confirm fill); system responses snap fast (~200ms). Exit is usually faster than enter.
- **Hold-to-confirm:** for destructive slips, a press-and-hold fill (linear, profile-defined duration) that snaps back on early release beats a plain click — use sparingly, only where the cost of error is real.
- **Spatial consistency:** enter and exit along the same path/edge; a toast that enters from bottom-right exits the same way. Mirror easing on reversible transitions.
