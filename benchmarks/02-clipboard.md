# Benchmark 02 — Clipboard golden round trip (Workflow A trial)

Trial from Phase 2; pass/fail recorded against evidence. Requires an external
JSON-capable generator (the in-editor agent may not emit raw payloads) and
user paste + copy-back. Deliberately Spark-independent.

**Task:** produce and install a small selectable Chip or Badge — label,
variant, optional slot, one event — via Workflow A only.

## Pass criteria

Correct clipboard skill + references selected (`skills/nordcraft-clipboard/SKILL.md`) ·
extraction sheet complete before generation · complete parseable payload ·
accepted by the intended panel without manual structural repair · theme
aliases intact · component saves · editor-saved export copied back · diff
explained per `skills/nordcraft-verification/references/clipboard-checks.md` ·
event produces the expected live result · no native `.nc` edits as workaround ·
no silent switch to Workflow B.

## Fail criteria

Wrong paste mode · unexplained repairs · missing references after save ·
success claimed from generated JSON alone · workflow substitution.

## Evidence required from user

Original generated payload · editor-saved export · editor build if available ·
Issues capture · screenshot per profile theme · observed event result.
Store run record under `benchmarks/results/02-clipboard-<date>-<agent>.md`
with skills SHA, source pin, generator identity.
