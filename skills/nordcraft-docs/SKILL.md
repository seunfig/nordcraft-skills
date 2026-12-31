---
name: nordcraft-docs
version: 0.1.0
kind: documentation
status: experimental
authority: platform-documentation
workflows: [A, B]
use_when:
  - Verifying a Nordcraft platform capability, formula, action, workflow, component composition, or package feature before relying on it
  - A repository summary is silent, ambiguous, possibly outdated, or conflicts with the installed project
  - Recording a platform limitation, citation, or undocumented behaviour
do_not_use_when:
  - The question is Spark Core v1.5.0 primitive behaviour (use spark-core-nordcraft)
  - The task is clipboard paste grammar alone (use nordcraft-clipboard)
  - The question is design-source identity, licence, or tokens (use the approved profile and adapter)
requires: []
conditional_references:
  sources:
    - references/sources.md
  evidence:
    - references/evidence-and-limitations.md
requires_evidence:
  - Exact documentation location or live read-only inspection evidence for every platform claim
compatibility: {}
last_verified: null
conflicts_with: []
---

# Nordcraft documentation skill

Teaches how to locate, interpret, verify, and cite authoritative Nordcraft knowledge. It does **not** embed copies of external documentation; it tells you which source is authoritative for a question, how to check it, and how to behave when no reliable source exists.

## 1. Trust order

For a platform claim, prefer:

1. **Direct observed evidence in the target project** — saved file reread, `files_validate` output, installed package definition inspection, live runtime evidence (state owner, build, branch recorded).
2. **Current official Nordcraft documentation** — official docs site, official reference pages, official GitHub source types, and the built-in Nordcraft skills exposed in the editor/MCP session.
3. **Repository summaries** in this library (`skills/nordcraft-clipboard/references/*`, `skills/spark-core-nordcraft/references/*`) — useful indexes, but they can lag the platform or a specific installed build.
4. **Memory or other framework conventions** — never acceptable as evidence for Nordcraft behaviour.

When sources disagree, report the conflict and its context (version/build/URL). Do not silently pick the one that suits the implementation. A repository note is not proof of current platform behaviour.

## 2. When to consult documentation

Consult before: using a formula/action/workflow you have not verified in this environment; assuming an attribute, event, slot, context, or part exists; choosing native vs Spark responsibility; explaining a validation error; handling undocumented behaviour; recording a platform limitation; checking whether a rule is current; or answering "can Nordcraft do X?".

Do not consult for purely conceptual/methodology decisions already owned by an approved repository skill (state ownership rules, design-source profile decisions) unless a platform fact is missing.

## 3. Identify the documentation category

Start with `references/sources.md` for the source table. Match the question to its category before searching:

| Question type | Primary source | Not authoritative for |
|---|---|---|
| Formula name, arguments, return behaviour, pure computation | Official formulas reference (`docs.nordcraft.com/references/formulas` as recorded) + built-in stdlib formula skill/tool | JavaScript/language assumptions from other frameworks |
| Action name, arguments, side effects, events | Official actions reference + built-in action skill/tool; observed installed action declaration | Spark component events (separate) |
| Component structure, attributes, events, slots, context, workflows, `.nc` syntax | Built-in file-type skills (`skill-component`, `skill-formula`, `skill-action`, `skill-theme`, `skill-routes` — exact names as exposed) + official docs + saved project reread | Clipboard JSON envelope (use `nordcraft-clipboard` for Workflow A) |
| Package capability / parts actually installed | Installed package files via read-only project/package inspection; package docs only as intent | What the reference version says when installed differs |
| Visual styling, CSS, animations, themes | Official styling docs + repository guardrails + observed validation | Spark Core documented behaviour |
| Spark Core primitives / utilities | `skills/spark-core-nordcraft/SKILL.md` + Spark Core docs (`sparkcoredocs.nordcraft.site` as recorded) | Nordcraft core docs or project wrapper conventions (`so-*` is not Spark API) |
| API/backend, routing, lifecycle, resources | Official docs + appropriate built-in skill for that file type | Assumptions from React/Vue router or state libraries |

## 4. Verification procedure

1. **Write the exact question** (e.g. "Does the installed slider part expose a `value` array and a commit event?"). Vague questions produce invented answers.
2. **Check current official source** for that category. Record the exact URL/page/section, its visible version/date if any, and the date checked. Do not fabricate deep links; cite the page you actually read.
3. **Check the target environment read-only** when the answer depends on installed parts, project composition, validation, or observed behaviour. Never infer installed capability from the reference version.
4. **Check repository guardrails/indexes** for known traps, but treat them as summaries. If they conflict with observed evidence, record both.
5. **Test the smallest case** when documentation is ambiguous: a read-only inspection first, then a minimal validation or runtime check only inside an approved gate/scope.
6. **Record the claim** with its evidence class and location. If step 2–5 cannot establish it, label `Unknown` or `Blocked`; do not guess.

## 5. Formulas, workflows, and composition checks

- **Formulas:** confirm the exact built-in name (names can differ from other frameworks), positional argument order, return type/unit, and purity. Remember Nordcraft truthiness (only `false`/`null`/`undefined` are falsy) when evaluating conditions. Prefer a built-in formula over custom JS when it exists.
- **Actions/workflows:** confirm side effects, trigger context, event payload keys, ordering, and cleanup expectations. Never invent payload keys from another library.
- **Composition:** confirm the actual component/part names and nesting, required provider/context wiring, public vs internal classification, slots and fallback behaviour, and controlled/uncontrolled attribute pair. Project wrapper conventions (`so-*`, `nk-*`, `app-provider`) are not platform APIs.
- **Packages:** compare the installed build with the documented reference; if they differ, investigate or escalate a compatibility decision rather than coding against the reference.
- **Validation errors:** quote the exact error, locate it, and check the built-in skill for that file type before proposing a fix.

## 6. Undocumented or unavailable behaviour

- **Undocumented:** say it is undocumented, propose the smallest read-only experiment or request the missing evidence; record as a hypothesis until verified. Do not fill gaps with another framework's semantics.
- **Documentation unavailable/offline/inaccessible:** report exactly what was attempted and what is missing; stop the dependent claim or implementation; mark the task `blocked`; use repository summaries only as provisional leads, never as verified platform truth. Never pretend to have read a page you did not fetch.
- **Platform limitations:** record environment/build, attempted alternatives, observed error or absence, and workaround (if any). Store it in the extraction sheet/verification report and, when reusable, in a learning record (`templates/learning-record.md`).

## 7. Citation and claim format

Every platform statement in an extraction sheet, ADR, lesson, or benchmark result carries an evidence label and source: for example `Documented — <official page> — checked <date>` or `Verified — <project/branch read> — <date>`. Use the repository vocabulary: **Verified / Documented / Repo-reported / Recommended / Unknown**; distinguish observation from inference. Keep citations short; paraphrase documentation rather than copying large passages.

## 8. Avoid hallucinating platform functionality

Before stating or using a capability, ask: did I read it in an authoritative source for the right version, or observe it in the installed environment? If neither, it is unknown — not a feature. Do not invent formula/action names, attributes, events, payload keys, parts, contexts, slots, CSS properties, URLs, or package versions. If a required capability does not exist, propose the smallest native/custom alternative with a stated justification instead of pretending it does.

## References

- `references/sources.md` — recorded source locations and what each is authoritative for.
- `references/evidence-and-limitations.md` — claim labels, citation patterns, conflict/staleness handling, limitation record format.
