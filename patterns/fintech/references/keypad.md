# Custom keypads (PIN/amount entry)

- **Never the only input method.** A custom keypad must have an equivalent standard path (physical keyboard, switch/assistive input, screen-reader operable buttons with labels). Keypad keys are real buttons with accessible names, in logical order.
- Target sizes from the profile/pinned source; press feedback is immediate (pointer-down), pattern follows `patterns/motion-interaction` if opted in.
- **No echo of secrets:** PIN entry shows no characters (or the domain's specified masking only); never log, persist, or display entered secrets beyond the entry moment (see `sensitive-data-display.md`).
- Error feedback is immediate and non-blocking (inline state + message), not a modal interruption mid-entry; attempts/lockout copy comes from the domain contract, stated plainly.
- Haptic/sound feedback, where the platform supports it, fires on the same event as the visual state change and only for meaningful moments (digit accepted, error, success) — utility over decoration.
- Verify with keyboard-only and screen-reader passes; a keypad that only works by touch fails verification regardless of screenshots.
