# Motion decision gate

Answer in order, per candidate animation. A "no" at any step usually means no animation.

1. **Frequency:** how often will users see it? 100+/day (shortcuts, command palette, core navigation toggles) → **no animation, ever**. Tens/day (hover, list navigation) → remove or near-imperceptible only. Occasional (modals, sheets, toasts, settings) → standard budget. Rare/first-time (onboarding, success, celebration) → delight budget lives here. **Never animate keyboard-initiated actions.**
2. **Source contract:** does the pinned design source already specify this motion? If yes, it wins; enhancement requires profile authorisation recorded as a deviation.
3. **Purpose:** name one — feedback, spatial consistency, state indication, preventing a jarring change, explanation (marketing/onboarding only), or delight (rare tier only). "Looks cool" at high frequency is a rejection.
4. **Speed:** can it live inside the duration budgets (`duration-and-easing.md`)? If it only works slow and showy, reject.
5. **Function:** is this functional data being read/acted on? Decoration on dense functional UI hinders — reject.
6. **Reproducibility:** can the effect be expressed with the installed primitive's documented classes/events on the target editor? If not, record the deviation; do not fake it.
7. **Reduced motion:** what replaces it under reduced motion (`reduced-motion.md`)?

Record gate answers in the extraction sheet for any motion beyond the source contract.
