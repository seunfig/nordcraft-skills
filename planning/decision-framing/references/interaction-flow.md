# Interaction structure & flow — without committing to visuals

Map places, affordances, connections, and flow logic before any surface exists:

- **Places & transitions:** where the user can be, how they move, what each move requires/provides.
- **Post-action state:** after submit, what does the user see? Does a list immediately reflect the change (read-model lag named explicitly)?
- **Optimistic vs pessimistic updates:** show the assumed result before server confirmation, or wait? State the preference per action; where implementation decides, record it as a named open question for engineering — don't force a premature answer.
- **Every lifecycle designed:** empty, loading, partial, and error states per place; error and failure paths (validation, server, offline, concurrent edit) are required design steps, not afterthoughts.
- **Control & escape:** "user control and freedom" is decided here — undo, cancel, back, exit paths per flow.

**Output:** place/state/transition map (a small diagram earns its place only if it encodes decisions) feeding page/route batches, form behaviour, and verification scenarios. Keep visual form out — that's `surface.md`.
