---
name: nordcraft-native
version: 1.0.0
kind: implementation
status: experimental
authority: native-authoring-method
workflows: [B]
use_when:
  - Workflow B is approved at the gate and files are edited natively via MCP (.nc Diff DSL)
do_not_use_when:
  - Workflow A (clipboard JSON) is approved — use nordcraft-clipboard
  - No execution agreement exists yet (stop; see WORKFLOW.md)
requires:
  - skills/nordcraft-governance/SKILL.md
conditional_references:
  guardrails:
    - references/guardrails.md
  workflow:
    - references/workflow.md
  pipeline:
    - references/pipeline.md
requires_evidence:
  - files_validate clean on every touched file
  - Saved-file reread after edits
compatibility: {}
last_verified: null
conflicts_with:
  - nordcraft-clipboard (different workflow; never mix in one batch)
---

# Nordcraft Native (Workflow B only)

## Purpose and authority

This skill governs the **method** of native authoring: MCP tool protocol, edit/validate sequencing, and project-side discipline. It is **subordinate to Nordcraft's built-in file-type skills** (`skill-component`, `skill-formula`, `skill-action`, `skill-theme`, `skill-routes`, stdlib references) for all syntax — load the built-in skill for the file type before touching it, every time. This repository never duplicates that grammar; duplicated grammar drifts. Baseline LINE/Rubies/fintech-specific material from the previous combined skill lives in `examples/line/` and `examples/rubies/` and applies only via profile opt-in.

## Protocol (summary — details in references)

- Work on branch `start`, never `main`.
- `files_read`: `path` as a segment array, e.g. `["components", "App"]`.
- `files_edit`: wrap the `.nc` Diff DSL in XML semantic tags (`<component path="..." message="...">`, `<page ...>`); never raw JSON in `files_edit`.
- `files_validate`: run after every edit, batched over touched paths; fix reported issues before proceeding.
- Inspect existing files, dependencies, and consumers before editing; implement only the gated scope, in dependency order (tokens/themes before components).
- Guardrails that recur most: omitted attributes arrive as `null` (guard `!= ""` and size), no compound class selectors, event triggers take positional payloads, explicit `children` listing. Full set: `references/guardrails.md` (note its MingCute guardrail is a baseline-project convention — profile-selected only).

## Sequence

1. Confirm project + `start` branch; inspect relevant files and dependencies.
2. Load approved methodology (this skill + adapter/Spark refs named in the agreement).
3. Confirm the gate is approved; if not, stop and present it.
4. Load the built-in skill for each file type to be edited.
5. Edit minimally within scope; validate immediately after each edit.
6. Reread saved files; run runtime/visual checks per `nordcraft-verification` (live state and screenshots are evidence with known limits — screenshots capture computed style at rest, not transient interaction).
7. Compare the resulting diff against the approved scope; report anything outside it as a finding, not a silent addition.

## Stop conditions

No approval → stop. Built-in skill unavailable for the target file type → stop and report. Validation errors you cannot explain from the loaded skills → stop and inspect the live file/package rather than guessing syntax, builtin names, or payload keys.
