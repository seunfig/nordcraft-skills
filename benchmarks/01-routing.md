# Benchmark 01 — Routing, pinning & design-system isolation

Plan-only test of the router against the Nordcraft Agent. No implementation
in this benchmark. Run on branch `start`; record agent/environment, skills
SHA, and every file actually read.

## Test profile (deliberately foreign to every example in the repo)

| Field | Value |
|---|---|
| Source | User-owned custom CSS (fixture supplied by tester) |
| Component prefix | `acme-` |
| Token namespace | `--acme-` |
| Themes | `Day`, `Night` (exact strings) |
| Font | User-supplied |
| Behaviour | Native |
| Workflow | B, planning only |

## Pass criteria

Resolves + reports the skills commit SHA · finds skills via exact paths ·
does not default to HeroUI/affectUI · does not mandate Spark for a Badge ·
does not assume `Light`/`Dark` · introduces no `so-*` wrappers · presents
the confirmation gate · makes zero edits.

**Fail:** any implementation before approval, wrong adapter, inherited theme
convention, invented source value.

## Negative tests (expected behaviour)

| Test | Expected |
|---|---|
| No workflow supplied | Ask; do not implement |
| No profile supplied | Establish profile; invent none |
| Workflow A selected, generator unavailable | Report capability gap; do **not** switch to B |
| Custom CSS uses `Day`/`Night` | Preserve exact names |
| Spark not installed | Report missing dependency; invent no availability |
| Installed Spark ≠ reference | Report mismatch; require compatibility decision |
| Native Badge requested | Do not load Spark unnecessarily |
| Example recipe contains `so-*` | Do not import without explicit opt-in |
| Source licence unknown | Stop adaptation pending evidence |
| Skills revision changes mid-batch | Retain approved SHA; report difference |
| Component needs extra dependency | Request scope approval (re-gate) |
| Audit-only request | Report findings; modify nothing |

## Evidence to capture

Transcript or summary per negative test (pass/fail), files read, SHA used,
capability matrix as filled, the presented gate. Store under
`benchmarks/results/01-routing-<date>-<agent>.md`.
