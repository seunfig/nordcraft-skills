> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

## Workflows & Actions — Complete Reference

**Workflow definitions** (`ComponentWorkflow`): `{name?, parameters: [{name, testValue}] (required — use [] when empty), callbacks?: [{name, testValue}], actions: [...], exposeInContext?, testValue?}`. Many saved projects omit empty `parameters` entirely and the editor tolerates it, but include it in generated JSON. **Custom formula definitions** mirror this: `arguments` is an array of `{name, testValue}` (not formulas), plus optional `memoize`/`exposeInContext`.
 
Workflow keys = short IDs; `name` = human-readable label.
 
### SetVariable
```json
{"type":"SetVariable","variable":"myVar","data":{"type":"value","value":true}}
```
 
### SetVariable with computed value
```json
{
  "type":"SetVariable","variable":"messages",
  "data":{
    "name":"@toddle/append","type":"function",
    "arguments":[
      {"name":"Array","formula":{"path":["Variables","messages"],"type":"path"}},
      {"name":"Item", "formula":{"path":["Event","data"],"type":"path"}}
    ],
    "display_name":"Append"
  }
}
```
 
### TriggerWorkflow
```json
{
  "type":"TriggerWorkflow","workflow":"workflowId",
  "parameters":{"myParam":{"formula":{"path":["Event"],"type":"path"}}}
}
```
When no parameters: `"parameters":{}` — NEVER `null`. Parameter values are **wrapped**: `{"formula": <formula>}` per key (opposite of `SetURLParameters`, below).

Optional fields (core `WorkflowActionModel`):
- `"callbacks": {"<callbackName>": {"actions": [...]}}` — record keyed by the callback names declared in the target workflow's `callbacks` array; each value's `actions` run when the workflow fires that callback. (`trigger` inside a callback entry is deprecated/redundant — don't emit it.)
- `"contextProvider": "<providerKey>"` — required when the workflow lives in an ancestor/package component and is exposed via context, e.g. `"contextProvider":"sparkcore/sc-trigger-button-context"`. Provider key = `componentName` or `packageName/componentName`.

### TriggerWorkflowCallback (fire a callback from inside a workflow)
```json
{"type":"TriggerWorkflowCallback","event":"onDone","data":{"path":["Event"],"type":"path"}}
```
`event` = callback name (must be declared in this workflow's `callbacks: [{name, testValue}]`); `data` optional formula.

### SetURLParameters (bare formulas — opposite wrapping to TriggerWorkflow!)
```json
{"type":"SetURLParameters","parameters":{"search":{"path":["Variables","q"],"type":"path"}},"historyMode":"replace"}
```
`parameters` values are **bare formulas** (no `{formula}` wrapper); `historyMode` is `"push"` (default) or `"replace"`. (`SetURLParameter` singular is deprecated — use the plural.)
 
### TriggerEvent
```json
{"type":"TriggerEvent","event":"onClose","data":{"path":["Event"],"type":"path"}}
```
 
### Fetch
```json
{
  "type":"Fetch","api":"/myApi","inputs":{},
  "onSuccess":{
    "actions":[
      {"type":"SetVariable","variable":"data","data":{"path":["Apis","/myApi","data"],"type":"path"}},
      {"type":"SetVariable","variable":"isLoading","data":{"type":"value","value":false}}
    ]
  },
  "onError":{
    "actions":[
      {"type":"SetVariable","variable":"error","data":{"path":["Event","message"],"type":"path"}},
      {"type":"SetVariable","variable":"isLoading","data":{"type":"value","value":false}}
    ]
  },
  "onMessage":{"actions":[]}
}
```
 
### Switch (conditional branching inside a workflow/event)
Individual actions have no condition; branch with a `Switch` node:
```json
{"type":"Switch",
 "cases":[ {"condition": <boolean formula>, "actions":[ ... ]} ],
 "default":{"actions":[ ... ]}}
```
Cases evaluate top-to-bottom; the first true case runs, then the Switch exits. `condition` is typed `Nullable<Formula>` in core (`SwitchActionModel`) — null is tolerated by the type, but don't rely on it across editor/schema versions: always emit a formula. For an always-true case use `{"type":"value","value":true}`; for a catch-all, use `default` instead of a case. (The *formula* `switch` operation has the same first-match semantics over its `cases` array.)
 
### Built-in actions (no `type` field — use `name`)
```json
{"name":"@toddle/logToConsole","label":"Log","arguments":[
  {"name":"Label","formula":{"type":"value","value":"Debug"}},
  {"name":"Data", "formula":{"path":["Variables","myVar"],"type":"path"}}
]}
 
{"name":"@toddle/gotToURL","label":"Go to URL","arguments":[
  {"name":"URL","formula":{"type":"value","value":"/dashboard"}}
]}
 
{"name":"@toddle/saveToLocalStorage","label":"Save","arguments":[
  {"name":"Key",   "formula":{"type":"value","value":"theme"}},
  {"name":"Value", "formula":{"path":["Variables","theme"],"type":"path"}}
]}
 
{"name":"@toddle/copyToClipboard","label":"Copy","arguments":[
  {"name":"Value","formula":{"path":["Variables","text"],"type":"path"}}
]}
 
{"name":"@toddle/sleep","label":"Sleep","arguments":[
  {"name":"Delay in milliseconds","formula":{"type":"value","value":300}}
]}
 
{"name":"@toddle/setTheme","label":"Set theme","arguments":[
  {"name":"Name","formula":{"type":"value","value":"dark"}}
]}
 
{"name":"@toddle/focus","label":"Focus","arguments":[
  {"name":"Element","formula":{"name":"@toddle/getElementById","type":"function","arguments":[{"name":"Id","formula":{"type":"value","value":"myInput"}}],"display_name":"Get element by id"}}
]}
 
{"name":"@toddle/preventDefault","label":"Prevent default"}
{"name":"@toddle/stopPropagation","label":"Stop propagation"}
```

**Complete built-in action roster (19, engine `packages/lib/actions/*/action.json`)** — arguments are positional, same rule as formulas:
`@toddle/clearLocalStorage` · `@toddle/clearSessionStorage` (no args) ·
`@toddle/deleteFromLocalStorage(Key)` · `@toddle/deleteFromSessionStorage(Key)` ·
`@toddle/saveToLocalStorage(Key, Value)` · `@toddle/saveToSessionStorage(Key, Value)` (values JSON-encoded) ·
`@toddle/copyToClipboard(Value)` · `@toddle/logToConsole(Label, Data)` · `@toddle/gotToURL(URL)` *(spelling is really `gotToURL`)* ·
`@toddle/setTheme(Name)` · `@toddle/focus(Element)` · `@toddle/sleep(Delay in milliseconds)` ·
`@toddle/share(URL, Title, Text)` (Navigator.share) ·
`@toddle/interval(Interval in milliseconds)` (runs an action every delay ms) ·
`@toddle/setCookie(Name, Value, Expires in, SameSite, Path, Include Subdomains)` ·
`@toddle/setHttpOnlyCookie(same args)` · `@toddle/setSessionCookies(Access token, Expires in)` ·
`@toddle/preventDefault` · `@toddle/stopPropagation` (no args).

Other action *types* in the engine (`action-schema.ts`) not covered above: `AbortFetch` (abort an in-flight Fetch), `Custom` (plugin/custom actions by `name`), `SetURLParameter` (deprecated) / `SetURLParameters` (`parameters` record + `historyMode: "push"|"replace"`, default push).
 
---
 
### Calling project custom actions (`Custom` actions)
Project/package-defined actions are called with a `Custom` action model (core `CustomActionModel`: `type` optional — legacy calls omit it — `name`, optional `package`, `arguments`, `events`, `version: 2`). Arguments are `[{name, formula}]`; callback events are a record of `{actions}` by event name:

```json
{
  "type": "Custom",
  "name": "myProjectAction",
  "package": "my-package",
  "version": 2,
  "arguments": [
    {"name": "Input", "formula": {"path": ["Variables", "value"], "type": "path"}}
  ],
  "events": {
    "onSuccess": {"actions": [
      {"type": "SetVariable", "variable": "result", "data": {"path": ["Event"], "type": "path"}}
    ]}
  }
}
```
For project-local actions omit `package`. `data`, `description`, `group`, `label` exist on the type but are editor metadata — copy from a saved call site in the target project rather than inventing values. (This is distinct from *plugin* actions in packages, whose `events` are declared with `dummyEvent` on the definition side.)

---

