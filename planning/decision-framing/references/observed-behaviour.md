# Observed behaviour — evidence, confidence-labelled

Plan from what users actually do, with confidence stated per finding:

- Sources ranked: direct observation/analytics > support/contact patterns > interviews > stakeholder assertion. Label each finding with its source and confidence (high/medium/low) — low-confidence behaviour must not silently become profile constraints.
- Capture workarounds and failures, not just happy paths: where people abandon, mis-tap, or invent their own systems.
- Reconcile conflicts between data and testimony by designing the check that settles it (a benchmark, an instrumented prototype), not by picking a side.

**Output:** findings list (behaviour → evidence → confidence → implication for profile/build), feeding verification policy and benchmark design. This reference is also the upstream source of the library's evidence-labelling discipline.
