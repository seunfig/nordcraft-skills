# Benchmark checkpoint 01A — so-badge preservation (SHIFT DESIGN SYSTEM)

- Date: 2026-12-25 · Agent: Nordcraft in-editor AI · Skills SHA pinned:
  `5e18e213d4e5e30181c60dbbc635a9a6a97e6393` · Workflow B · Branch `start`
  · Project edits: **0** · GitHub writes: 0 · Package/token changes: 0

## Verdict (Agent-reported)

PRESERVED — native validation clean (so-badge, example-badge,
example-data-list: 0 errors/warnings/info), unchanged vs main, no rollback
required. Component contract verified: native inline container, attributes
`size` (default md) + `color` (default brand), default slot ("New"), no
events/state/workflows/Spark deps. Consumers: example-badge ×8,
example-data-list ×1. Visual: all sizes/colours verified at 375px + 1280px
at rest; dark-theme rendering, Geist loading, long labels, empty slot,
200% zoom **not** exercised. Upstream recipe fidelity: **Unknown** — no
independently pinned Badge source in profile; comparison was against
existing project tokens/examples/baseline only (correctly not substituted).

Static export check (this repo, `nordcraft-export-heroui-start.json`):
attributes `size`/`color` with testValues `md`/`brand`, 0 formulas,
0 workflows, 0 variables — consistent with the Agent's contract.

## Finding 01A-01 (P1, accessibility) — dark-theme badge contrast

Calculated (Agent) vs independently recomputed here from the reported
resolved dark pairs, backgrounds composited over showcase surface `#1C1C1C`:

| Variant | Agent calc | Recomputed | vs 4.5:1 floor |
|---|---|---|---|
| Brand `#1F3BAD` on `#476CFF1A` | ≈1.7:1 | 1.68:1 | **Fail** (any dark surface) |
| Success `#47B3B3` on `#2E93933D` | ≈4.0:1 | 4.97:1 over `#1C1C1C` | **Surface-dependent** — fails on lighter dark surfaces; rendered value unverified |
| Critical `#F04040` on `#E228283D` | ≈3.6:1 | 3.64:1 | **Fail** |
| Neutral / Warning | pass | 6.76 / 6.68:1 | Pass |

Disposition: recorded, **not fixed** in 01A (preservation scope; global
palette freeze). Fix requires a separately authorised remediation evaluating
existing semantic alternatives per variant — not a Badge-only palette change.
Evidence still needed: dark-theme rendered examples + browser-computed
fg/bg on real parent surfaces.

## Verification level claimed

L1 Pass · L2 Pass · L3 Pass (existing saved baseline; no edit transaction
occurred) · L4 Not claimed · L5 Not achieved (contrast finding + no pinned
upstream comparison).

## Next gate

01C-SPIKE (so-field ID-generation proof) proposed by Agent with honest
partial/blocked criteria. Approved sequencing and spike constraints are in
the accompanying user reply; FULL field repair and Popover remain separate
subsequent gates.
