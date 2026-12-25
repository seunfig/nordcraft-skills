# Verification report — <asset name> v<version>

- Asset / manifest version:
- Claimed level: L1 | L2 | L3 | L4 | L5 (only L5 may be called production-verified)
- Editor build / project:
- Date / verifier:

## Structural (L1)
- [ ] Workflow A: valid JSON, correct paste mode/envelope · Workflow B: accepted native file structure, `files_validate` clean (delete inapplicable)
- [ ] Parse/validation check run (command + result):

## Semantic (L2)
- [ ] All formula references resolve (`apply` keys exist)
- [ ] Workflow parameters/callbacks complete (`parameters: []` present)
- [ ] Context provider exposed + consumer subscription matches (keys, not names)
- [ ] Dependencies in manifest all present in target project

## Editor (L3)
- [ ] Workflow A: paste accepted without repair; component saves; golden copy-back diffed · Workflow B: edits saved, files reread and validated (attach diff summary):

## Runtime (L4)
- [ ] Live checks: keyboard / focus / Esc / Tab-trap / controlled state / event payloads (list each with result):
- [ ] Issues panel clear for this asset:

## Design (L5)
- [ ] Visual fidelity vs source (screenshots per profile theme + narrow/wide attached):
- [ ] Contrast pairs measured (list pairs + ratios):
- [ ] Reduced motion verified:
- [ ] Responsive breakpoints verified:

## Findings / deviations
| # | Severity | Finding | Resolution |
|---|---|---|---|
|   |   |   |   |

## Verdict
READY / READY-WITH-FIXES / NOT-READY — rationale:
