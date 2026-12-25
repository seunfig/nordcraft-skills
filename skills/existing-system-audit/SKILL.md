---
name: existing-system-audit
version: 0.1.0
kind: audit
status: experimental
authority: existing-system-optimisation
workflows: [A, B]
use_when:
  - The target project already has a design system (components, themes, tokens, wrappers)
  - The user wants it understood, optimised toward better Spark architecture, and continued from — without a rewrite
do_not_use_when:
  - The project is blank (use greenfield-intake + project-bootstrap)
  - A single component fix is already gated (go straight to its batch)
requires:
  - skills/nordcraft-governance/SKILL.md
  - skills/nordcraft-verification/SKILL.md
conditional_references:
  inventory:
    - references/architecture-inventory.md
  alignment:
    - references/spark-alignment.md
  batches:
    - references/optimisation-batches.md
  preservation:
    - references/preservation-rules.md
requires_evidence:
  - Component/package/theme inventory from the live project (not assumed from exports alone)
  - Validation output per audited family
compatibility:
  spark_core: "1.5.0 reference; installed pin recorded per project"
last_verified: null
conflicts_with: []
---

# Existing-System Audit & Optimisation

## Purpose and authority

Understand a working design system as it actually is — architecture, conventions, defects — then plan its optimisation toward Spark best practices **while preserving what consumers depend on**, and keep building new work on it throughout. Audit is read-only; optimisation happens only in separately gated batches. This skill is the front door for every non-blank project (SHIFT, portfolio, and future cases): greenfield intake is for blank projects only.

## Sequence

1. **Inventory** (`references/architecture-inventory.md`) — components classified (native/spark/spark-composite/custom/deferred), themes/tokens/fonts as observed, packages with installed pins, provider wiring, context-exposure map (exposed formulas/workflows + subscribers), formula/workflow duplication scan, ID-generation forms in use.
2. **Draft/update the profile from evidence** — source identity is *discovered* (naming, tokens, recipes actually in use), never assumed from project name/URL. Unknowns are recorded with decision owners.
3. **Spark alignment analysis** (`references/spark-alignment.md`) — per component family: keep / bridge (embed `sc-button`) / context-consume (native button pattern) / wrap thin-part / repair subscriptions / retire duplicates. Decision drivers: trigger-slot needs, host-styling control, installed-package reality, consumer impact.
4. **Optimisation batches** (`references/optimisation-batches.md`) — dependency-ordered, preservation-first (APIs, tokens, themes frozen unless a batch explicitly unfreezes one dimension with consumer analysis). Spike-before-batch for any unproven serialization/reference form (the 01C-SPIKE precedent).
5. **Gate, build, verify** per batch through the normal workflow (A/B chosen at each gate), with regression checks against consumers and the verification skill. Record proven patterns back into the library (`spark-core-nordcraft` references) as the system teaches them.

## Preservation rules (summary — detail in references)

- Public APIs, token names/values, and theme structures are frozen by default; changes need consumer inventory + explicit approval.
- Correctness defects (null IDs, invalid context references, duplicate contracts) outrank style consistency fixes.
- Duplicates are removed only after consumers are rewired to the canonical contract — never by deleting the subscribed-to copy first.
- New work during optimisation follows the *target* architecture for touched families and the *existing* conventions elsewhere; no big-bang rewrites.
