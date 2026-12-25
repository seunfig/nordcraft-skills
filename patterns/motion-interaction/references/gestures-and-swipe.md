# Gestures & swipe (primitive-bounded)

Gesture *feel* values only apply where the installed primitive exposes the mechanism. The documented surface is Spark's Swipe Handler utility and Bottom Sheet's internal swipe handling (`disable-swipe`, `dismiss-factor` fraction-of-size, `dismiss-speed` px/ms alternative; events `onSwipeOut` / `onSnapBack`). Do not hand-roll pointer tracking to imitate unsupported physics.

Where the primitive supports it:

- **Velocity-aware dismissal:** a flick should dismiss without dragging past a distance threshold — velocity at release decides, not only distance. Use the primitive's dismiss factor/speed knobs; do not invent momentum projection the component cannot express.
- **1:1 tracking:** dragged content follows the pointer including the grab offset; never snap to centre on grab.
- **Rubber-banding:** boundaries resist progressively (more overshoot = less follow-through) instead of a hard stop. Where the primitive offers drag resistance/elasticity use it; where it doesn't, accept the hard stop and record it — do not simulate with custom JS.
- **Protection:** ignore additional touch points after drag begins; capture the pointer so tracking survives leaving the element bounds (primitive-internal where available).
- **Hysteresis:** require a small movement (~10px) before committing to a drag direction; tap highlights on press-down, commits on release, cancels on drag-away.
- **Interruptibility:** a closing sheet grabbed again follows the finger from its *current* position — if the primitive cannot retarget mid-transition, that is a recorded limitation, not something to hack around.

Physical-device testing beats simulators for gesture feel; when only screenshots are available, say so in the verification report.
