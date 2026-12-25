> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

## Contexts — Share data/workflows to descendants
 
### Provider side (ancestor component — expose a formula)
```json
"formulas": {
  "fTheme": {
    "name":"theme",
    "formula":{"path":["Variables","currentTheme"],"type":"path"},
    "memoize":false,
    "arguments":[],
    "exposeInContext": true
  }
}
```
 
### Provider side (expose a workflow)
```json
"workflows": {
  "wfNavigate": {
    "name":"navigate",
    "parameters":[],
    "actions":[...],
    "exposeInContext": true
  }
}
```
(Workflow definitions: `parameters` is a **required** array of `{name, testValue}` in the type — include `[]` when empty, even though some saved projects omit it. `callbacks` is an optional array of `{name, testValue}` declaring callback names the workflow may fire via `TriggerWorkflowCallback`.)

### Consumer side (descendant component — subscription is mandatory)
A child reads **nothing** from context until it subscribes. On the consumer component declare a `contexts` record keyed by provider (`componentName`, or `packageName/componentName` for packaged providers), listing the provider's formula/workflow **keys (IDs)** it subscribes to:

```json
"contexts": {
  "website-ship-it": {
    "formulas": ["ip340W"],
    "workflows": ["R7TvPq"],
    "componentName": "website-ship-it"
  }
}
```
(Field shape: `ComponentContext {formulas: string[], workflows: string[], componentName?, package?}`. For packaged providers the key is e.g. `"sparkcore/sc-trigger-button-context"` with `"package":"sparkcore"`.)

Then read by provider key first, then the formula **key** (not its display name):
```json
{"path":["Contexts","website-ship-it","ip340W"],"type":"path"}
```
⚠ `["Contexts","theme"]` (name-only, no provider key) returns nothing — that was wrong in older versions of this skill. Triggering an exposed workflow from a *different* component goes through `TriggerWorkflow` with `"contextProvider": "<providerKey>"` (see Workflows).
(Evidence the third segment is the formula **key**, not its display name: in a real saved project, provider `website-ship-it` exposes formula key `ip340W` whose name is `selectedFeature` — consumers subscribe/read `ip340W`, never `selectedFeature`.)
 
---
 
