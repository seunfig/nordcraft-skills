---
name: project-bootstrap
version: 0.1.0
kind: implementation
status: experimental
authority: bootstrap-sequence
workflows: [A, B]
use_when:
  - A blank project's first batch is approved and the foundation must be stood up before components
do_not_use_when:
  - The project already has themes/provider/packages in verified use (use the normal batch flow)
  - No approved execution agreement exists (stop; see WORKFLOW.md)
requires:
  - skills/nordcraft-governance/SKILL.md
  - skills/spark-core-nordcraft/SKILL.md
conditional_references:
  sequence:
    - references/bootstrap-sequence.md
  provider:
    - references/provider-setup.md
  pilot:
    - references/pilot-component.md
  showcase:
    - references/showcase-docs.md
requires_evidence:
  - Approved execution agreement naming bootstrap scope
  - Verification per step (theme/font specimen, sc-version + package inspection, validation)
compatibility:
  spark_core: "1.5.0 (verify installed per project)"
last_verified: null
conflicts_with: []
---

# Project Bootstrap — blank project to verified foundation

## Purpose and authority

Executes the approved **first batch** of a blank-project build: themes, fonts, tokens, package verification, provider wiring, one pilot component, and the seed showcase — in dependency order, each step verified before the next. It does not choose the design system (intake/profile did), does not expand scope beyond the agreement, and does not treat demo/starter leftovers as foundations. Workflow A/B per the agreement applies within steps (token paste via A or theme editing via B; pilot component via the approved branch).

## Sequence (detail in references)

1. **Verify state** — branch, blank-checks baseline, capability preflight current.
2. **Themes + fonts** — create/confirm exact profile theme names; declare fonts and *prove rendering* with a specimen (declared ≠ loaded).
3. **Tokens** — foundations harvested from the pinned source → semantic tier under the profile namespace; contrast pairs computed and labelled estimated.
4. **Package** — install Spark Core if absent (packages section); verify `sc-version` display **and** inspect installed parts/formulas; record label vs content honestly.
5. **Provider** — app wrapped in `sc-provider` (see `references/provider-setup.md`); toast provider only if Toast is in scope.
6. **Pilot component** — Button first, ADR recorded (`references/pilot-component.md`): root choice tested live, then golden loop (B: validate+reread; A: paste+copy-back+diff).
7. **Showcase seed** — foundations gallery page built from the live tokens/components (never duplicate demo implementations).

## Exit criteria

Themes switch correctly with tokens resolving; font specimen renders the intended family; provider verified (scroll-lock behaviour with a test dialog when overlays land); pilot component at its claimed verification level with evidence filed; diff vs blank baseline reportable file-by-file. Anything unverified is listed as an open item, not smoothed over. Subsequent batches follow the master plan, one gate at a time.
