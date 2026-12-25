> Extracted verbatim from `skills/nordcraft-registry/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

## Validation levels (label honestly — only L5 is production-verified)

| Level | Name | Establishes |
|---|---|---|
| L1 | Structural | Export is well-formed JSON; envelope/root/orphans/token references consistent (static validator) |
| L2 | Semantic | Formula/workflow/context references resolve; controlled loops coherent; no unresolved names |
| L3 | Editor | Pastes and saves correctly in the target editor build |
| L4 | Runtime | Behaviour works live: events/payloads, keyboard, focus, portals, state transitions |
| L5 | Design | Visual fidelity, responsive behaviour, light/dark, reduced motion, accessibility pass |

Static audit clean ≠ runtime verified. Never claim L4/L5 from paste inspection alone; payload shapes and focus behaviour are live checks.

