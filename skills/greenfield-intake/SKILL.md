---
name: greenfield-intake
version: 0.1.0
kind: intake
status: experimental
authority: blank-project-intake
workflows: [A, B]
use_when:
  - The target project is blank/new (no design system, themes, or components yet)
  - The user asks to start something from scratch and has not chosen a design system or workflow
do_not_use_when:
  - A profile and system already exist (use the audit path in WORKFLOW.md instead)
  - Scope/workflow are already approved (go straight to the gate)
requires:
  - skills/nordcraft-governance/SKILL.md
conditional_references:
  questions:
    - references/intake-questions.md
  master-plan:
    - references/master-plan.md
  blank-checks:
    - references/blank-project-checks.md
requires_evidence:
  - Blank-project inspection (themes, packages, pages, components as found)
compatibility: {}
last_verified: null
conflicts_with: []
---

# Greenfield Intake — blank project to approved plan

## Purpose and authority

This skill turns a blank Nordcraft project plus a user who knows roughly what they want into (a) a draft design-system profile, (b) a top-level master plan, and (c) a confirmation gate — before any implementation. It **asks; it never assumes**. Design-system choice, build scope, workflow (A/B), wrapper policy, and pattern opt-ins are the user's decisions, recorded in the profile/execution agreement. Undecided lower-layer questions route to `planning/decision-framing` outputs first (objects, states, flows, sitemap) — intake collects them, it does not settle research-grade questions by guessing.

## Sequence

1. **Verify blankness** (`references/blank-project-checks.md`): inventory themes, packages, pages, components, fonts as found. If a real system already exists, stop and route to the audit path — do not overwrite or re-profile silently.
2. **Interview in rounds** (`references/intake-questions.md`): what to build → which design system → behaviour/workflow posture → constraints/opt-ins. Offer choices with tradeoffs and maturity labels (adapter `status` in frontmatter); recommend, then let the user choose.
3. **Draft the profile** (`templates/design-system-profile.md` fields): source + pin, licence, adapter, token namespace, exact theme names, prefix, fonts, motion contract, wrapper policy, supplementary authorities. Unknowns stay Unknown with a decision owner.
4. **Draft the master plan** (`references/master-plan.md`): product frame, routes/sitemap, conceptual objects/states, data/auth needs, token plan, component inventory with behaviour classification, dependency-ordered batches with a pilot first, verification target per batch, risks/open questions.
5. **Present the confirmation gate** (`templates/confirmation-gate.md`) for the *first pilot batch only* (bootstrap + one component), plus the full batch roadmap for context. Wait for explicit approval. Implementation itself is `skills/project-bootstrap` (first batch) then the branch skills.

## Stop conditions

User hasn't chosen a design system or workflow → present options with a recommendation, do not proceed on a default. Scope is a research question (users/needs unknown) → route to decision-framing and record the open question in the plan. Licence for the chosen source unverifiable → intake records it as blocking for that source, offers alternatives.
