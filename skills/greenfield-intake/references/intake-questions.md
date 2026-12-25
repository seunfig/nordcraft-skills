# Intake interview — rounds and decision options

Ask in rounds; record answers into the profile/master plan as you go. Recommend with tradeoffs, user decides.

## Round 1 — What are we building?

- Product/app type and primary users in one sentence each.
- Core journeys (top 3–5): verb + object + outcome ("send money to a contact", "publish a case study").
- Pages/routes needed (or "structure to be proposed" → sitemap work in master plan).
- Core objects and their states (feed `planning/decision-framing/references/conceptual-model.md` if unclear — especially intermediate states, deletion semantics, history).
- Data: APIs/backend needed? Auth? Content collections? (Record as plan inputs; connector/API details come at batch time.)
- Constraints: target viewports/devices, themes (light/dark/both), languages/RTL, accessibility floor, timeline/batch preference.

## Round 2 — Which design system?

Present the adapter menu with maturity, honestly:

| Choice | Adapter | Maturity | Best when |
|---|---|---|---|
| affectUI Classic | `adapters/affectui` | Candidate | AI-product/SaaS surfaces, plain-CSS recipes, free/MIT verified per item |
| HeroUI v3 (web) | `adapters/heroui` | Candidate | Rich React-Aria semantics mapping to Spark; pin version per extraction |
| Arc/UIArc | `adapters/arc` | Experimental | General SaaS look; per-item licence checks required |
| Your own CSS/tokens | `adapters/custom-css` | Experimental | You already have (or will supply) the token system |
| Figma file | `adapters/figma` | Experimental | Design lives in Figma; behaviour evidence needed separately |
| None yet / native-only | (no adapter) | — | Start from profile-nuller tokens you define in Round 3; slower, fully yours |

Then pin down: source version/snapshot, licence evidence, token namespace, **exact theme names** (never assume Light/Dark), component prefix, fonts + delivery, icon strategy, motion contract (source's own vs authorised enhancement).

## Round 3 — Behaviour & workflow posture

- Behaviour engine: Spark / native / hybrid-per-component (default recommendation: classify per component at plan time; Spark where trigger/focus/keyboard contracts earn it).
- Workflow: **A** clipboard JSON (needs external generator + your paste/copy-back; best for distribution/review-first) vs **B** native .nc via MCP (agent edits directly; best for iteration) vs **B-then-A** (build native, distribute editor-saved JSON). Recommend B for a first pilot in most blank projects; user confirms at the gate.
- Wrapper policy: none (use primitives directly in pages) vs example wrapper conventions (`examples/`) — never assumed.

## Round 4 — Opt-ins & verification ambition

- Pattern packs: `patterns/motion-interaction`, `patterns/mobile-app-shell`, `patterns/fintech` — opt in or explicitly none.
- Verification target for pilot (L3 editor minimum; L4 runtime for interactive primitives needs your recordings/evidence).
- Showcase/docs needed at pilot or later?
