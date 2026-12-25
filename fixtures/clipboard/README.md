# Clipboard golden fixtures

Editor-saved exports live here, one directory per editor build:
`fixtures/clipboard/<editor-build>/`, each with a `manifest.json` declaring
`editorBuild` (enforced by `scripts/check_fixtures.py`).

Populate from Benchmark 02 (`benchmarks/02-clipboard.md`): simple component ·
component with attributes · with events · with slots · repeating component ·
conditional variant · context provider · context consumer · Spark-backed
component · component with motion · theme variables · node composition.
When the editor changes, diff these fixtures first — they localise envelope
drift instead of debugging the whole library. Empty until the first verified
round trip is recorded.
