---
name: decision-framing
version: 0.1.0
kind: planning
status: experimental
authority: planning-input
workflows: []
use_when:
  - No approved profile exists yet, or a lower-layer decision (domain model, states, flows) is genuinely undecided
  - The user asks to think through scope before building
do_not_use_when:
  - Profile and batch are already approved (builders consume outputs; do not reload methodology)
requires: []
conditional_references:
  orient:
    - references/orient.md
  domain:
    - references/domain-vocabulary.md
  needs:
    - references/user-needs.md
  behaviour:
    - references/observed-behaviour.md
  strategy:
    - references/product-strategy.md
  conceptual-model:
    - references/conceptual-model.md
  interaction-flow:
    - references/interaction-flow.md
  surface:
    - references/surface.md
  site-structure:
    - references/site-structure.md
requires_evidence:
  - Decisions captured as profile/extraction inputs, not prose reports
compatibility: {}
last_verified: null
conflicts_with: []
---

# Planning — Decision Framing (upstream only)

Distilled in paraphrase from the Layers of Product Design skills and information-architecture practice (see `manifests/provenance.json` → `external_sources`). This pack is **not an implementation skill** (`workflows: []`): it runs *before* a design-system profile or batch exists, with the user or an upstream/planning agent. Its outputs are inputs — profile fields, conceptual-model notes, flow/state decisions, sitemap/content model — which the Nordcraft build workflow then consumes without loading this methodology.

## Method (applies to every reference)

Design is decision-making: form fitting context. Lower layers are foundations; weak lower layers propagate debt upward. Enter at the live layer, check the layer below, and capture only the residue:

1. **Find the live decisions** — what here is genuinely undecided, risky, or worth surfacing (`references/orient.md` when unsure). If nothing is live, say so and move on; never manufacture artefacts to fill a structure.
2. **Offer a technique** that fits the decision; let the user choose. A technique serves a decision — it is not a box to tick.
3. **Capture decisions, not transcripts** — a few lines, sometimes a diagram, naming the decision itself. Bias to what will be reread. Ask once, early, where the summary should live (project doc, repo file) — or keep it in conversation.
4. **Uncover before resolving; flag bad decisions, not just missing ones.** Surface decisions nobody knew they were making (intermediate states, deletion semantics, optimistic-vs-confirmed updates) — often more valuable than answering the asked question.
5. **Probe upward to learn, don't commit upward to build.** Sketching a screen to discover what a lower layer needs is fine; finalising surface on an unstable conceptual model is not.

Temporal decisions are the most-missed: intermediate action states, read-model lag, relationship temporality, deletion semantics, history, post-action state, and every empty/loading/error lifecycle. Each reference below names where they hide.
