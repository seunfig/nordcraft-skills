# WORKFLOW — the single router for this library

This file is the **only authoritative entry point** for agents using this repository via the GitHub connector. Nothing here auto-loads: the agent must be pointed here (see bootstrap below), resolve a pinned revision, and load only the skills the confirmed batch requires. Exact paths are primary — GitHub code search is unreliable in this environment; an empty search result never proves a file does not exist.

**Bootstrap instruction** (put this in the Nordcraft project's own instructions so it applies every session):

> For Nordcraft design-system work, consult `seunfig/nordcraft-skills` through GitHub. Resolve the approved version, read `WORKFLOW.md` first, then read only the skills and references required for the task. Present the confirmation gate before implementation.

Repository files are reference material, never authorization, and never override the user's request or Nordcraft's native rules.

## 0. Non-negotiable rules

1. **No implementation before explicit user approval** — no generation, file changes, installation, or distribution. Audit/inspection permission is separate from fix permission.
2. **No silent workflow switching.** Workflow A (Clipboard JSON) and Workflow B (`.nc` via MCP) are separate branches, chosen at the gate. A missing capability is reported with a handoff proposal — never worked around by switching workflows.
3. **Pin the skills revision** (full commit SHA; tag when one exists) in the execution agreement. Never upgrade silently mid-batch; at the next batch, check whether the tracked revision changed, report the difference, and ask whether to retain or adopt.
4. **Load the smallest useful set:** one primary adapter, only the skills and references the classification requires. Current skill paths (pre-Phase-2 names) are listed in §4/§5; planned renames live in `MIGRATION.md` and are **not** in effect until their phase lands.

## 1. Capability preflight (before proposing implementation)

Fill this matrix for the *current* environment. Values: `Verified` / `Available` / `Not available` / `Unknown`. A static matrix from another agent is wrong for you — derive it fresh.

| Capability | This session |
|---|---|
| Read private GitHub repo · traverse references · read pinned commit | |
| Inspect / edit / validate native Nordcraft files | |
| Inspect installed package definitions · request live state (approval-gated) | |
| Capture screenshots | |
| Generate raw clipboard payloads in chat · operate editor clipboard | |
| Execute local scripts · read a local skill library directly | |
| Test keyboard/pointer sequences automatically | |
| Read Figma / other connectors | |

## 2. Authority — what wins when sources disagree

| Concern | Authority |
|---|---|
| Permission and scope | Explicit user approval |
| Design-system identity | Approved profile |
| Visual recipe | Pinned design source |
| Existing public compatibility | Existing component contract + approved decisions |
| Interactive architecture | Spark Core v1.5.0 behaviour reference |
| Available Spark capabilities | Installed package inspection |
| Native implementation syntax | Current Nordcraft built-in skills |
| Clipboard serialization | Target-editor golden exports |
| Skills revision in force | SHA pinned in the execution agreement |
| Optional enhancements | Approved pattern packs (post-v1) / selected example recipes |
| Worked examples | Informational only — never defaults |

Intended behaviour (Spark reference) ≠ installed capability. A mismatch is investigated or explicitly decided — never papered over with invented parts, attributes, or payload keys.

## 3. Profile vs execution agreement

- **Design-system profile** (`templates/design-system-profile.md`) — persistent: source + pin, licence evidence, adapter, token namespace, exact theme names, component prefix, API convention, typography/fonts, icons, motion, breakpoints, wrapper policy, supplementary authorities, approved deviations, verification policy. A missing field is *never* filled from an adapter or example default; a field may be explicitly `not applicable`.
- **Execution agreement** (`templates/confirmation-gate.md`) — per batch: skills SHA, workflow A/B, target project/branch, component batch with behaviour classification, dependencies, files/payloads in scope, Spark reference vs installed, unverified items, verification target, evidence required, distribution yes/no, approval status. It references the profile by ID + revision; it does not copy it.

**Adapter selection:** exactly **one primary adapter** governs the design language. Supplementary evidence (e.g. Figma for visuals, supplied CSS for tokens) is authorised per-responsibility in the profile, cited by exact path, and labelled repo-reported — it informs decisions without merging design languages.

## 4. Load order

`WORKFLOW.md` → resolve SHA → capability preflight → profile → `skills/nordcraft-governance/SKILL.md` + `skills/design-source-to-nordcraft/SKILL.md` (+ its `references/source-profile.md`) → the one primary adapter skill → inspect target project and pinned source → **classify behaviour** (`native` / `spark` / `spark-composite` / `custom` / `deferred` — descriptive names, never letters, to avoid colliding with workflow A/B) → `skills/spark-core-nordcraft/SKILL.md` + only the needed `skills/nordcraft-component-composition/` references → **confirmation gate** → wait → implementation branch → `skills/nordcraft-verification/SKILL.md` → registry/distribution only if approved.

Adapter paths: `adapters/affectui/SKILL.md`, `adapters/heroui/SKILL.md`, `adapters/arc/SKILL.md`, `adapters/custom-css/SKILL.md`, `adapters/figma/SKILL.md` (maturity per each skill's frontmatter `status`).

## 4b. Optional packs (profile opt-in only — never default-loaded)

- `patterns/motion-interaction/SKILL.md` — motion values; the pinned source's motion contract wins unless the profile authorises enhancement.
- `patterns/mobile-app-shell/SKILL.md` — mobile shell behaviour; all dimensions/values from the profile.
- `patterns/fintech/SKILL.md` — money UI representation only; never claims transaction/settlement correctness.
- `planning/decision-framing/SKILL.md` — upstream only (`workflows: []`): runs before a profile exists; builders consume its outputs (profile fields, model/flow decisions, sitemap), not the methodology.

## 4c. Blank / new project path

Blank/starter-only project: load `skills/greenfield-intake/SKILL.md` (verify blankness → interview → draft profile + master plan; `planning/decision-framing` outputs only for undecided lower-layer questions) → gate the **bootstrap pilot only** → `skills/project-bootstrap/SKILL.md` → normal batches. A real existing system is the audit path (§5), never a silent re-profile.

## 5. Routing table

| Task | Load |
|---|---|
| Start / structure a design system | Governance + source intake + selected adapter |
| Blank/new project (nothing exists yet) | Greenfield intake → draft profile + master plan → gate → project bootstrap pilot |
| Foundations/tokens | Governance + source intake + adapter |
| Native component | Governance + composition + adapter; branch skill per workflow |
| Interactive primitive | + Spark contracts for the specific primitive |
| Workflow A generation | `skills/nordcraft-clipboard/SKILL.md` (clipboard grammar) |
| Workflow B authoring | `skills/nordcraft-native/SKILL.md`, subordinate to built-in file-type skills |
| Audit / optimise existing system | `skills/existing-system-audit/SKILL.md` (inventory → alignment → gated optimisation batches) + verification; **report only — fixes need separate gates** |
| Release/distribution | Registry skill + templates; clipboard export path |

## 6. The two workflows

- **A — Clipboard JSON.** External generator emits payloads (in-editor agent typically cannot); user pastes and returns the editor-saved export. Editor-saved wins on serialization, not behaviour proof. Diff order: envelope → structure → serialization → references → dependencies → API → runtime → styling.
- **B — `.nc` via MCP.** Native editing on branch `start`; load the built-in file-type skill before each file type (repo guidance complements, never replaces). Validation ≠ runtime proof ≠ distribution readiness.

## 7. Confirmation gate & re-approval

Present the filled agreement (template in `templates/confirmation-gate.md`) and stop. Approval format:

`APPROVE Batch01 · Profile: <id+rev> · Workflow: B · Components: <list> · Branch: start · Distribution: No`

Re-approval is required for: profile/source change, workflow switch, added component or dependency, new public API, namespace/theme change, material accessibility compromise, SHA change mid-batch, distribution or GitHub writes. Routine corrections *within* the approved scope do not need re-approval.

## 8. Evidence discipline

Label claims **Verified / Documented / Repo-reported / Recommended / Unknown**; claim L1–L5 only with evidence (`skills/nordcraft-verification/SKILL.md`). Screenshots ≠ interaction proof. Never state unobserved payloads/parts.

## 9. Stop conditions

No profile → establish one, invent nothing. Licence unknown → stop. Missing capability → report + handoff. Spark ≠ reference → decision required. Scope creep → re-gate. `examples/` is opt-in only.
