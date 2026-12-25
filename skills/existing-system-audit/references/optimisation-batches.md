# Optimisation batches — sequencing rules

1. **Correctness before consistency.** Null IDs, invalid context references, broken associations first; naming/token tidiness last.
2. **Spike before batch** for any unproven reference/serialization form: one component, prove it live (validation + state), report, *then* generalise. (Precedent: 01C-SPIKE proved built-in `Id`; official docs supply the package-qualified `uuid` form — still verify per project pin before batch use.)
3. **Preservation-first ordering:** untouched families → low-risk cosmetic alignment → contract repairs → structural migrations (button strategy, wrapper introduction) last, each behind its own gate.
4. **One canonical contract per concept.** Dedupe order is always: inventory subscribers → rewire to canonical → prove → delete duplicates → re-validate consumers.
5. **Regression surface per batch:** direct consumers (instance search), validation counts before/after per touched family, live-state spot checks, screenshots at rest where visual change is claimed. Runtime claims need runtime evidence (user recordings where the agent can't capture).
6. **Rollback per batch:** diffs reported per file; each batch independently reversible without touching frozen APIs/tokens.
7. **Feed the library:** every proven repair pattern (reference forms, subscription repair, context-consumption wiring) is recorded into the relevant skills reference with evidence (project, date, skills SHA) — the audited system improves the methodology for the next project.
8. **Build-from-it rule:** new features during optimisation compose from *released* existing components and the target pattern for touched families; they never wait for a big-bang migration, and they never copy a known defect pattern forward.
