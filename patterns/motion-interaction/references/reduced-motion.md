# Reduced motion

Reduced motion means **fewer and gentler** animations, not zero feedback:

- Remove movement/position animation (slides, springs, parallax, elastic overshoot); keep short opacity/colour transitions that aid comprehension.
- Cross-fade instead of travelling; drop stagger generosity and bounce entirely.
- Avoid full-viewport moving backgrounds, slow looping oscillations (~0.2Hz), and abrupt brightness jumps (ease theme changes).
- Where the platform exposes transparency/contrast preferences, respond independently: frostier/solid surfaces for reduced transparency, near-solid surfaces with defined borders for higher contrast. Verify which signals the target editor/runtime actually exposes before promising them.
- In Nordcraft/Spark terms: the reduced-motion variant is a *style* branch on the same transition classes (opacity-only, short), verified per primitive — record how it was tested. Never claim reduced-motion support from a stylesheet alone without a rendered check.
