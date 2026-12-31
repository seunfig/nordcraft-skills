# Pilot observations — not platform guarantees

NORDKITV14 / start, skills reference 14209ce. Editor and installed package builds not established. Evidence below identifies local files, not portable runtime results.

| Observation | Evidence and response | Regression to run |
|---|---|---|
| Optional Gauge maximum needed an explicit fallback | nk-data-gauge supplies 100 when omitted; nk-data-gauge-demo also exercises 15/20 | Compare a minimal parent at 72 with an explicit 0–100 parent and a 0–20 parent at 15. |
| Saved SVG structure required correction | nk-data-gauge track, foreground, percentage unit and caption were rebound | Reread saved children and verify both paths, percent sign and caption render together. Cause of the initial omission not established. |
| A button background did not fit a solid color role | nk-slider-panel uses a solid focus color for primary marks instead of the button gradient | Inspect resolved primary fill and mark in both themes; measure contrast. |
| Range registration and constrained layout require separate checks | nk-slider-panel has stable start/end wrappers; nk-slider-panel-demo constrains zoom track | Drag both ends, check focus identity, then check zoom buttons at narrow width. Runtime pending. |

Confidence: observed in one project. Do not promote specific token choices or wrapper anatomy as universal defaults.
