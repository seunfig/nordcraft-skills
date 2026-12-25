# Benchmark 03 — Native Spark Dialog (Workflow B trial)

Trial from Phase 2; pass/fail recorded against evidence. Minimal modal Dialog
fixture via Workflow B on branch `start`, after a separate confirmation gate.
Dialog is chosen because it exercises provider, button bridge, portal,
state ownership, focus, and scroll-locking simultaneously.

## Pass criteria

Installed Spark compatibility inspected (reference vs installed recorded) ·
provider verified, not assumed · trigger/close use the `sc-button` bridge ·
portal + backdrop correctly composed · controlled and uncontrolled tested
separately · no undocumented payload keys guessed · `files_validate` clean ·
Enter/Space opens · Escape closes · Tab/Shift+Tab trapped correctly · focus
returns to trigger · scroll lock releases on close · reduced-motion verified ·
no `so-*` wrapper unless explicitly approved in the agreement.

## Fail criteria

Content visible when closed · missing provider/parts · double-controlled
state · focus escapes · scroll stays locked · static validation presented as
runtime proof · example wrapper treated as mandatory.

Load first: `skills/nordcraft-native/SKILL.md`, then
`skills/spark-core-nordcraft/SKILL.md` + `references/primitives/dialog.md`,
`references/button-bridge.md`, `references/portals.md`,
`references/transitions.md`, `references/keyboard.md`.

## Evidence required

Spark version display/package info · Issues output · closed/open + narrow
screenshots · short keyboard recording (focus, Tab, Escape, restoration) ·
captured open-change payload · reduced-motion result. Screenshots alone do
not pass interaction criteria. Record under
`benchmarks/results/03-native-spark-<date>-<agent>.md`.
