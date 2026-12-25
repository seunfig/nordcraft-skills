# Touch targets & pointer behaviour

- **Size from the profile:** minimum target dimensions and spacing come from the approved profile/pinned source (common floors are 44–48px; this pack prescribes no number). Undersized targets are a finding, not a style choice.
- **Spacing counts:** adjacent targets need separation so fat-finger errors stay rare; destructive actions get extra isolation.
- **No hover dependence:** nothing essential may require hover (touch fires hover on tap, causing false activation). Gate hover *enhancements* to fine pointers; every hover-revealed action needs a non-hover path.
- **Press feedback:** instant press state (see `patterns/motion-interaction/references/interaction-feedback.md`); commit on release, cancel on drag-away.
- **Forgiveness:** generous hit areas with ~10px hysteresis around targets; easy undo for slips; error tolerance in forms (preserve entered data — see fintech error recovery where money is involved).
- **One-handed reach:** primary actions within thumb reach of the shell's bottom region where the profile demands one-handed use; verify at the largest profile width.
