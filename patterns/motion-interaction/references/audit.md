# Motion audit checklist (read-only)

Apply the decision gate (`decision-gate.md`) to every animated surface; report opportunities **and rejections** — a short high-conviction list beats a wishlist. Cap suggestions (≤5–7 per app, fewer per view), ordered by leverage.

Flag immediately:

| Smell | Fix direction |
|---|---|
| Animation on keyboard-initiated actions | Remove entirely |
| `transition: all` | Exact properties (`transform`, `opacity`) |
| Entry from `scale(0)` | Start ≥0.9 with opacity |
| `ease-in` on UI entrances | Ease-out / custom curve |
| Popover centred origin (non-modal) | Anchor to trigger |
| Duration > ~300ms on UI chrome | Compress to budget |
| Hover motion without pointer-kind gating | Gate to fine pointers only |
| Keyframes on rapidly retriggered elements | Transitions (retargetable) |
| Same enter/exit speed where response should snap | Asymmetric timing |
| Group entrances all-at-once (occasional surfaces) | 30–80ms stagger, non-blocking |

Hunt seams: pressables with no press state, teleporting conditional content, panels with no spatial story to their trigger, dismissables exiting a different path than they entered, missing bridges on list add/remove (low-frequency only), flat rare/emotional moments (first-run, success) — the only legitimate delight budget. Audit output feeds `skills/nordcraft-verification/`; implementation still needs its own gate.
