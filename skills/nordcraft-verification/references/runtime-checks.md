# Runtime checks (L4 evidence, both workflows)

Live checks — static validation never substitutes for these:

- **Events/payloads:** observed in the running implementation (captured event, state inspection, or user recording). Undocumented keys are findings, not guesses.
- **State ownership:** controlled and uncontrolled modes tested **separately**; typing in a controlled input actually updates the owner; no double-control loops.
- **Keyboard & focus:** trigger toggles with Enter/Space; Esc closes overlays and returns focus; modal Tab trap holds; arrows/Home/End/typeahead where the primitive pattern requires; roving focus single-tabstop where applicable.
- **Portals & scroll:** popover-class components not clipped (or `fixed` chosen knowingly); scroll locks on open and **releases** on close; no layout shift from scrollbar removal.
- **Motion:** transitions run on documented classes; reduced-motion behaviour verified; exit path mirrors entry where the source specifies.
- **Evidence needed from the user** when the agent cannot observe a sequence directly: short keyboard recording, captured open-change payload, Issues output. Name it in the report; never claim it unread.

Record per check: environment (agent, editor build, installed Spark version), skills SHA, and the evidence file.
