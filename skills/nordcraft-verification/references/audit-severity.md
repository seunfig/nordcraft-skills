# Audit severity & finding format

| Severity | Meaning |
|---|---|
| P0 | Broken core operation, unusable interaction, or critical accessibility failure |
| P1 | Material behavioural, dependency, accessibility, or fidelity defect |
| P2 | Non-blocking inconsistency or maintainability concern |
| P3 | Optional refinement |

Per finding: **observed evidence** (file/evidence reference) · **expected contract + its authority** (profile, source pin, Spark reference, installed package, fixture) · **user impact** · **minimum proposed fix** · **regression check** · **confidence + remaining uncertainty**. Separate confirmed defects from suspected ones; never claim payload/keyboard/focus/visual verification without its evidence. An audit modifies nothing — fixes require their own confirmation gate.
