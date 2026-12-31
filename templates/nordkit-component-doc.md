# <component-name> — <one-line purpose>

> **Standard:** `skills/component-concept-analysis/references/documentation-standard.md` · **Template:** `templates/nordkit-component-doc.md`
> Replace `<…>` placeholders. Mark unsupported fields `Unknown — evidence needed` or `Not applicable — <reason>`; never invent API, defaults, payloads, tokens, or test results.
> Evidence labels: **Verified / Documented / Repo-reported / Recommended / Unknown**.

## 1. Summary and status

| Field | Value |
|---|---|
| Component name / path | `<nk-name>` |
| Purpose (job) | <one paragraph> |
| Concept definition | What it is — and what it is not |
| Use when | <conditions> |
| Do not use when / alternative | <conditions + closest alternative> |
| Implementation status | Discovered / Source-extracted / Architecture-approved / Implemented / Validated / Documented / Released |
| Verification status | Level + evidence path, or `Not verified`; separate static vs runtime |
| Evidence limits | What has not been inspected/tested |
| Version / source | Version (or `not versioned`) · source/library/pin or `project-local` |
| Last updated / skills revision | <date> · <SHA> |

## 2. Anatomy

- Public parts / slots / child components:
- Visual structure (parts, geometry, layout):
- Private internals (not consumer API):

## 3. Installation and dependencies

- Theme/tokens required:
- Provider / parent context required:
- Components / packages / actions / formulas required (install order):
- Source/licence/attribution:
- Install method: <path/paste/project-local> (or `Not recorded`)

## 4. Usage

Minimal usage — mark whether verified in the project or illustrative only:

```
<minimal composition / usage>
```

## 5. API

### Attributes

| Attribute | Type | Default | Required | Description | Notes / evidence |
|---|---|---|---|---|---|
| <name> | <type> | <default> | yes/no | <behaviour> | <source> |

### Events

| Event | Trigger | Payload | Change or commit? | Evidence (documented/observed) |
|---|---|---|---|---|
| <name> | <when> | <fields or Unknown> | <…> | <…> |

### Slots, child components, exposed capabilities

| Name | Kind (slot/child/context formula/workflow) | Contract | Fallback / standalone behaviour |
|---|---|---|---|
| <…> | <…> | <…> | <…> |

## 6. State ownership

- Owner model (parent-controlled / component-owned / compound shared / derived / temporary):
- Controlled usage:
- Uncontrolled usage and defaults:
- Reset behaviour:
- Disabled behaviour:
- External value updates:
- Single/multi-value notes:

## 7. Variants, sizes, colours, and tokens

- Variants / sizes / colours and unknown-value fallback:
- Design tokens and CSS custom properties consumed/exposed:
- Theme names and contrast status (measured vs estimated):
- *Omit this section with `Not applicable` for a single fixed-style component.*

## 8. Interaction and accessibility

- Semantic role/name/value and announcements:
- Keyboard support:
- Pointer/touch support:
- Focus order and focus visibility:
- Form integration (name/submission/disabled exclusion):
- Bidirectional (LTR/RTL) support:
- Reduced motion:
- Responsive behaviour:
- Evidence status (static vs runtime; note what is unverified):

## 9. Edge cases, limitations, troubleshooting

- Edge cases (boundaries, empty/invalid values, long text, narrow containers):
- Known limitations:
- Troubleshooting (symptom → cause → action):

## 10. Implementation decisions and source references

- Classification (native / spark / spark-composite / custom / deferred) and rationale:
- Key decisions / ADR links:
- Source references (pins, files inspected, URLs):
- Deviations from source and reasons:

## 11. Verification and test coverage

| Scenario | Method | Result (passed/failed/blocked/not run) | Evidence |
|---|---|---|---|
| <…> | <…> | <…> | <…> |

- Static checks:
- Runtime / interaction checks:
- Accessibility checks:
- Visual / responsive checks:
- Open findings:

## 12. Version history

| Version | Date | Change | Migration note |
|---|---|---|---|
| <…> | <…> | <…> | <…> |

*For unversioned pilots write `Not versioned — pilot evidence only`.*
