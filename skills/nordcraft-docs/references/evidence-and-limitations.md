# Evidence, citations, conflicts, and limitations

Companion to `skills/nordcraft-docs/SKILL.md`. Use this when recording what is known, unknown, or limited about Nordcraft platform behaviour.

## 1. Claim labels

| Label | Meaning | Minimum support |
|---|---|---|
| **Verified** | Directly observed in the stated environment | Project read/reread, validation output, captured runtime evidence; record project/branch/date |
| **Documented** | Stated by an official/authoritative source | Exact source and section/page + date checked |
| **Repo-reported** | Stated by a repository file or project export study | File path and revision; not independently re-tested |
| **Recommended** | A design/engineering recommendation from this library | Rationale and applicability; not a platform fact |
| **Unknown** | Not established | State the question and what evidence would settle it |
| **Hypothesis** | Proposed explanation, not yet tested | Mark clearly; convert to Verified or discard after test |

Do not promote an Inference into Documented or Verified. "It worked once in this project" is Verified for that environment only; scope it accordingly.

## 2. Citation pattern

Use compact inline records in extraction sheets, ADRs, lessons, benchmark results, and verification reports:

- `Documented — <official page/section> — checked <yyyy-mm-dd>`
- `Verified — <project>/<branch> read via <tool> — <yyyy-mm-dd>`
- `Repo-reported — <repo path> @ <short SHA>`
- `Unknown — needs <inspection/test>`
- `Blocked — <what was attempted>; <missing access/evidence>`

Record environment details once per document (project, branch, editor build if known, installed package version/build, skills SHA/date). Never invent a date, version, URL, or test result to complete a citation.

## 3. Handling source conflicts and staleness

1. Name both sources and what each claims; do not silently merge.
2. Prefer closer-to-environment evidence for installed capability; prefer current official docs for platform intent; repository summaries are leads.
3. Check dates/versions where available. A repo summary or old export may lag. An installed package may differ from reference docs.
4. If the conflict changes implementation, stop and record a compatibility decision request in the confirmation gate/extraction sheet. Do not code around it speculatively.
5. After resolution, update the learning record and, if reusable, the relevant skill through review — do not patch canonical guidance silently.

## 4. Undocumented behaviour record

When behaviour is not documented:

- State question and attempted sources (`Documented? No — searched <sources> on <date>`).
- Describe the smallest reproducible experiment (setup, action, observation) — read-only first; modify a live project only under an approved scope/isolated environment.
- Record observation and class: **Hypothesis** until reproduced; **Verified** with environment for observed instance; portability to other builds remains **Unknown**.
- Record limitation if no experiment is possible: what is missing, impact, workaround (if evidenced), and follow-up owner.

Store reusable findings in `templates/learning-record.md`; project-specific decisions stay in that asset's extraction sheet/ADR. Limitations that affect a public contract must appear in component documentation (`references/documentation-standard.md` in `component-concept-analysis`).

## 5. When documentation is unavailable

- Report exactly which source/category was required and why it was inaccessible.
- Do not substitute another framework's documentation, memory, or guesswork as fact.
- Mark dependent claims `Blocked`/`Unknown`; complete independent repository-side work if it does not compromise correctness.
- Ask for the minimum additional evidence (page excerpt, saved export, validation output, read-only project access).
- Never present a blocked check as passed; benchmark/verification status stays `blocked` or `not run`.
