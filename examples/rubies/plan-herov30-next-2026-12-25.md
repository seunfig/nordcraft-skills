# Optimisation & next-work plan — rubiesherov30 (from static study)

Basis: `examples/rubies/study-herov30-2026-12-25.md` (72 components, HeroUI
tokens, Spark pin `d13a6f22…`). Evidence class: static export analysis;
runtime items marked for editor verification. User intent: continue building
new product work on this system after a short optimisation pass.

## Verified strengths (preserve, build from)

- Zero literal hex in `hero-*` nodes; 134 `--hui-*` tokens; Light/Dark
  contrast for foreground/background (16.3:1), muted (5.7/7.7:1), accent-as-text
  (5.7/9.4:1), danger-as-text (5.5/8.9:1) — all pass by calculation.
- Filled-button foregrounds use dedicated tokens (`--hui-accent-foreground`,
  `--hui-danger-foreground`: snow in Light, eclipse in Dark) — the naive
  snow-on-accent Dark pair (2.1:1) is **not** the rendered pair. Rendered
  verification still owed (screenshot), expected pass.
- ID generation correct: `@toddle/Id` (prefixed `"rubies-"` in inputs) in
  hero-input/textarea/select/list-box/scroll-shadow; zero bare `uuid`.
- `hero-input` already composes `rubies-field-root` internally — the two
  field systems are integrated, not competing.
- `app-provider` complete (sc-provider + toast system). `mc-icon` decorative
  by default. Minimal context surface (1 exposed formula).

## Project batches (proposed, each separately gated)

- **P0 — Confirm rendering** (evidence only): dark-theme button/danger
  screenshots (foreground-token pairs), font-loading specimen (theme declares
  no fonts — locate page-level delivery and verify family per weight),
  `sc-version` display vs manifest pin. No edits expected.
- **P1 — Publish the system contract:** profile for this project in its docs
  (HeroUI pin, `--hui-*`, Default container + Light/Dark, `hero-` prefix,
  Spark-root button incl. pending/`aria-busy` behaviour as built);
  classify `*-spark-test` + harness/demo components **internal** (exclude
  from any distribution manifest); document canonical field entry points
  (public: `hero-input`/`hero-textarea`/`hero-select`; internal parts:
  `rubies-field-*`).
- **P2 — Small consolidation (optional):** one project formula for prefixed
  ID generation (`concatenate(prefix, @toddle/Id)`) replacing the pattern
  repeated in input/textarea/select — only if touch is already scheduled;
  behaviour identical, do not churn for its own sake.
- **P3 — User's new product work:** new pages/components composed from
  released `hero-*`/`rubies-field-*` parts per the master-plan/gate flow.
  This is the main event the optimisation pass unblocks.

## Library (skills repo) updates made with this study

- `examples/profiles/rubies-herov30.md` — worked HeroUI profile.
- `existing-system-audit/references/spark-alignment.md` — field-identity
  decision table (generated / explicit / explicit+context) evidenced by
  SHIFT, portfolio, and this project.
- `adapters/heroui/references/rubies-field-pattern.md` — the
  explicit-`field-id` + single exposed `controlId` composition pattern and
  prefixed-`uid` generation pattern, as adapter-local guidance.
- `nordcraft-verification/references/accessibility.md` — filled-variant
  foreground-token pair checking (evaluate the token pair actually rendered
  per theme, e.g. `accent-foreground` on `accent`, never a guessed pair).
