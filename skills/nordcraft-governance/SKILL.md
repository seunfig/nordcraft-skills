---
name: nordcraft-governance
version: 1.0.0
kind: governance
status: candidate
authority: architecture-and-lifecycle
workflows: [A, B]
use_when:
  - Structuring a design system (layers, tiers, naming, lifecycle)
  - Deciding token architecture, themes, or asset versioning
do_not_use_when:
  - The batch only implements an already-approved component (load the adapter/branch skills)
requires: []
conditional_references:
  architecture:
    - references/architecture.md
  tokens:
    - references/token-architecture.md
  naming:
    - references/naming.md
  boundaries:
    - references/boundaries-lifecycle.md
  versioning:
    - references/versioning-decisions.md
  multi-source:
    - references/multi-source-gates.md
requires_evidence:
  - Approved profile for any namespace/theme/prefix value
compatibility: {}
last_verified: null
conflicts_with: []
---

# Nordcraft Governance

## Purpose and authority

Governance decides **structure and evolution**: how a system is layered, how tokens are tiered, how assets are named, versioned, deprecated, and gated. It never supplies design *values* (colour, type, motion) — those come from the approved profile and pinned source. Theme names, token namespaces, and component prefixes are profile-derived; nothing here assumes `Light`/`Dark`, `--aui-*`, or any source's prefix.

## The three methodologies (keep separate)

Design (what it should look like — from the source), implementation (how it's built — Workflow A or B), distribution (how verified assets travel — registry). Conflating them is how systems rot: a paste format is a distribution choice, not an authoring mandate.

## Seven-layer architecture (build bottom-up, validate top-down)

1. Foundations (raw values) → 2. Semantic tokens → 3. Behaviour primitives (Spark or native) → 4. UI components (public API preserves source prop names) → 5. Composites → 6. Blocks (a block never redefines a button or a global colour) → 7. Documentation/playground built from live components. Detail: `references/architecture.md`.

## Non-negotiables

- Tokens before components; dependencies before consumers.
- Aliases stay aliases (`var(--…)`) — one source of truth per value; promote tier-3 component tokens only when genuinely shared.
- Public vs internal boundary: consumers never touch primitive internals or internal helpers.
- Asset lifecycle is explicit (`Discovered → … → Released`); `Applied` requires user confirmation or editor-export proof; superseded drafts are marked `do-not-paste`.
- Semver per asset: bug/docs fix = patch; new optional surface = minor; renamed attribute/event/slot, incompatible dependency = major with `BREAKING:` note + migration path. Deprecated items stay functional ≥1 minor.
- Record decisions (ADRs in extraction sheets), not just outcomes.
- Gates in `references/multi-source-gates.md` and `references/boundaries-lifecycle.md` are never-ship conditions.

## Contrast floors

Normal text 4.5:1 · large text 3:1 · control boundaries 3:1 · meaningful icons 3:1 · focus indicators 3:1 — measured per role pair; deliberate deviations recorded with ratios. Font-family tokens require the font actually loaded in the project, or they silently fall back.
