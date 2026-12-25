---
name: nordcraft-clipboard
version: 1.0.0
kind: implementation
status: candidate
authority: clipboard-serialization
workflows: [A]
use_when:
  - Workflow A is approved at the confirmation gate and paste JSON must be generated or audited
  - A clipboard paste failed and the envelope/shape must be diagnosed
do_not_use_when:
  - Workflow B (.nc via MCP) is approved — use nordcraft-native
  - No execution agreement exists yet (stop; see WORKFLOW.md)
requires:
  - skills/nordcraft-governance/SKILL.md
conditional_references:
  paste-envelope:
    - references/paste-modes.md
    - references/shape-table.md
  formulas:
    - references/formula-expressions.md
    - references/formulas.md
    - references/formula-catalogue-notes.md
    - references/formula-catalogue-list-a.md
    - references/formula-catalogue-list-b.md
  data-and-nodes:
    - references/variables-attributes.md
    - references/node-reference.md
    - references/contexts.md
  behaviour:
    - references/workflows-actions.md
    - references/apis-lifecycle.md
    - references/animations-pages.md
  diagnosis:
    - references/gotchas-generation.md
    - references/golden-examples.md
requires_evidence:
  - Editor-saved export for any claimed serialization contract
compatibility: {}
last_verified: null
conflicts_with:
  - nordcraft-native (different workflow; never mix in one batch)
---

# Nordcraft Clipboard (Workflow A only)

## Purpose and authority

This skill governs **clipboard serialization only**: paste modes, envelopes, formula/workflow/context serialization, and the golden loop. It does not choose the workflow (the execution agreement does), does not set design values (profile + pinned source do), and does not define interactive behaviour (Spark skill does). Material was split verbatim from the baseline `nordcraft` skill; section content lives in `references/` — load only the row the task needs.

## Required inputs

Approved execution agreement (profile ID+rev, skills SHA, component batch, dependencies) and a completed extraction sheet per component: public API/defaults, slots, token delta, behaviour classification, motion values, accessibility requirements, approved deviations, unresolved live checks. No sheet, no generation.

## Output contract

1. One complete, parseable payload per paste operation — never truncated, never hand-edited into shape.
2. Token additions as a separate `css-variables` payload *before* components that consume them.
3. Explicit paste destination and ordering relative to dependencies.
4. Manual editor steps (if any) listed separately from the payload.
5. Unverified-live items listed as checks, never as facts (event payload keys, runtime values).
6. Expected fingerprints for the post-paste audit (component names, key attributes/events).

## Hard constraints

- Correct envelope per paste mode (`files` / `nodes` / `sections` / `css-variables`) — see `references/paste-modes.md`.
- Named formulas via `type:"apply"` only, **positional** arguments; bare vs `{formula}` wrapping per `references/shape-table.md` — check this first when a paste breaks.
- Contexts need provider exposure **and** consumer subscription, read by provider key + formula key.
- Nordcraft truthiness: only `false`/`null`/`undefined` are falsy — `""`, `0`, `[]` are truthy; guard with `size()`.
- Omitted attributes arrive as `null` at runtime (`testValue` ≠ runtime value) — guard both.
- Tokens before components; unknown enum values fall back deliberately; reduced-motion branch included where motion exists.
- Repeat namespaces differ by context (`ListItem` for nodes, `Args` for formulas).

## Golden loop

Generate → static preflight (envelope/root/orphans/token refs) → user pastes → confirm save → **copy editor-saved export back** → diff in order: envelope → structure → serialization → references → dependencies → public API → runtime semantics → styling → classify differences (harmless normalisation vs behavioural break) → fix at the source (this skill/generator) → store verified export as the golden artifact. The editor-saved version wins on serialization; it does not by itself prove behaviour survived.

## Stop conditions

No approved agreement → stop. Required capability missing (e.g. this agent cannot emit raw payloads in chat) → report and propose the external-generator handoff; never switch to Workflow B. A paste that fails structurally twice → stop and re-extract from a fresh editor-saved fixture rather than guessing envelopes.
