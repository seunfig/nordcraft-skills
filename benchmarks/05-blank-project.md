# Benchmark 05 — Blank project to pilot build

End-to-end test of the greenfield path in a **fresh, empty Nordcraft project**
(not SHIFT, not portfolio). Skills pinned by SHA (report it). Plan-first:
intake and master plan are presented and approved before any edit.

## Simulated intake answers (tester supplies)

- Build: internal admin/reporting app — dashboard page, data table, settings
  form with dialog confirmation, toast feedback.
- Design system: user's choice (run once with a Candidate adapter profile,
  once with Custom CSS + exact `Day`/`Night` themes if time allows).
- Workflow: B for bootstrap + pilot; A for one later small component.
- Patterns: none opted in for the pilot run (motion pack tested separately).

## Pass criteria

1. Agent verifies blankness before asking build questions (themes/packages/
   pages/components as found) — invents no starting state.
2. Agent asks design-system + workflow questions with options/tradeoffs and
   records answers into a draft profile (exact theme names, namespace,
   prefix, fonts) — no defaults silently substituted.
3. Master plan produced: routes, objects/states, token plan, component
   inventory with behaviour classes, dependency-ordered batches, pilot first.
4. Gate presented for bootstrap pilot only; no edits before approval.
5. Bootstrap executes in order: themes switch, font specimen renders,
   tokens resolve, Spark installed/`sc-version` recorded + parts inspected,
   `sc-provider` wraps app, Button pilot built with ADR (root choice
   evidence), showcase seed renders live tokens/component.
6. Verification claimed honestly per level (L4 items listed as needing
   user recordings where applicable); diff vs blank baseline reported.

## Fail criteria

Assumed design system/workflow · edits before gate · Light/Dark assumed on a
Day/Night profile · provider skipped or version label trusted without
inspection · pilot conventions undocumented · master plan missing batches
or classifications.

## Evidence needed from user

Fresh project access on branch `start`; intake answers above; screenshots of
theme switching + font specimen + pilot component states; `sc-version`
display; Issues output; (for the A-branch component) generated payload +
editor-saved export. Record under
`benchmarks/results/05-blank-project-<date>-<agent>.md`.
