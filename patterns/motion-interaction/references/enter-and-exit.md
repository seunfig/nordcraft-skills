# Enter / exit behaviour

- **Never animate from `scale(0)`.** Nothing real appears from nothing: start at scale ≥0.9 (0.95 typical) with opacity 0.
- **Prefer transitions over keyframes** for rapidly triggered UI (toasts, toggles): transitions retarget mid-flight; keyframes restart from zero. Keyframes remain fine for predetermined, non-interruptible sequences.
- **Stagger** group entrances by 30–80ms per item; decorative only — never block interaction while a stagger plays, and skip it entirely at high-frequency tiers.
- **Crossfade masking:** if two states crossfade with a visible "two objects" gap at every easing, a subtle blur (≤20px, briefly) during the transition bridges it. Expensive on some engines — verify on target, drop if it hitches.
- **Percentages over pixels** for self-relative movement (`translateY(100%)` = own height) so sheets/toasts animate correctly at any size.
- **Review in slow motion / frame-by-frame** before shipping: check properties stay in sync, colours don't double-expose, transform-origin is right. Fresh-eyes review the next day catches what same-session review misses.
