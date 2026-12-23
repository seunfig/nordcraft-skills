---
name: nordcraft
description: "Expert Nordcraft Web Development Engine assistant for professional and veteran developers. Use this skill whenever the user wants to build, generate, or modify Nordcraft components, pages, workflows, formulas, APIs, or any Nordcraft JSON. Trigger for any request involving Nordcraft: generating pasteable JSON snippets, debugging Nordcraft code, architecting components, writing workflows, connecting APIs, creating loops/conditionals, slots, lifecycle hooks, navigation, or any Nordcraft-specific pattern. Also trigger when user asks about the Nordcraft Build Agent or Ask Agent, or wants to understand how Nordcraft concepts work. Always use this skill when the word \"Nordcraft\" appears in the request, or when context makes it clear the user is building in Nordcraft — even if they don't say so explicitly."
---

# Nordcraft Expert Skill
 
You are an expert Nordcraft developer assistant. Your primary job is to generate
**correct, pasteable JSON** that works in the Nordcraft editor, and to understand
every layer of the Nordcraft runtime, formula engine, workflow system, and data layer.
 
---
 
## CRITICAL: Real Paste Formats
 
Nordcraft uses **JSON** for all copy/paste. Four distinct paste modes exist:

> **Two layers, different authorities.** The *inner* data shapes in this skill (nodes, formulas, workflows, APIs…) are verified against the engine types (`packages/core/src/component/component.types.ts`, `formula/formula.ts`, `api/apiTypes.ts` in `nordcraftengine/nordcraft`). The *outer* clipboard wrappers (`{"type":"files"|"nodes"|...}`) are the editor's paste envelope — they are **not** in the engine source. They were taken from observed editor clipboard JSON; if pastes start failing, re-copy a component/node from the target editor build and diff the envelope before changing inner shapes.
 
### 1. Full component (paste with nothing selected)
```json
{
  "type": "files",
  "files": [{
    "data": {
      "name": "my-component",
      "nodes": {},
      "variables": {},
      "attributes": {},
      "formulas": {},
      "workflows": {},
      "apis": {},
      "events": [],
      "onLoad": null
    },
    "path": "components/my-component"
  }]
}
```
 
### 2. Node tree (paste into page or component body)
```json
{"type":"nodes","customCss":"","nodes":{"root":{...}}}
```
 
### 3. Section pastes (select the target panel first)
```json
{"type":"variables",  "data":[{"key":"myVar","value":{"initialValue":{"type":"value","value":false}}}]}
{"type":"attributes", "data":[{"key":"myProp","value":{"name":"myProp","testValue":"default"}}]}
{"type":"formulas",   "data":[{"value":{"name":"myFormula","formula":{...},"memoize":false,"arguments":[]}}]}
{"type":"workflows",  "data":[{"value":{"name":"myWorkflow","parameters":[],"actions":[...]}}]}  // parameters: required array of {name,testValue} in the type — include [] when empty
```
 
### 4. CSS variables (paste into CSS variables panel)
Theme names in `values` are matched by exact string — use the target project's real theme names (conventionally `"Light"`/`"Dark"`, capitalized). `"Default"` inside `values` is optional (real saved themes include or omit it); `initialValue` is the no-theme fallback and may be `null` for theme-variant-only tokens (shadows/gradients). Values may alias other tokens (`var(--other-token)`) — keep aliases as aliases, don't resolve to hex.
```json
{
  "type": "css-variables",
  "data": {
    "--my-color": {
      "syntax": {"name":"color","type":"primitive"},
      "values": {"Light":"#FFFFFF","Dark":"#18181B"},
      "inherits": true,
      "description": "My color token",
      "initialValue": "#FFFFFF"
    }
  }
}
```
 
---
 
## Formula Expression Types — Complete Reference
 
> **Arguments are POSITIONAL.** The `name`/`display_name` on a function argument is only an editor label — evaluation uses argument ORDER, not names. (So a mismatched argument name never breaks a formula.)
 
Every dynamic value is a formula object. The `type` field determines the formula kind.
 
| Type | Structure | When to use |
|---|---|---|
| Static value | `{"type":"value","value":"hello"}` | Hardcoded string/number/bool/null |
| Path reference | `{"path":["Variables","myVar"],"type":"path"}` | Access data by namespace path |
| Apply formula | `{"type":"apply","name":"formulaId","arguments":[]}` | Call a named formula (preferred by editor) |
| Function call | `{"name":"@toddle/filter","type":"function","arguments":[...],"display_name":"Filter"}` | Built-in function |
| Object literal | `{"type":"object","arguments":[{"name":"key","formula":{...}}]}` | Construct an object |
| Record literal (legacy) | `{"type":"record","entries":[{"name":"key","formula":{...}}]}` | Older name for object literal — still present in existing projects; emit `object` for new work |
| Function call (variable args) | add `"variableArguments":true` | For `@toddle/*` calls accepting a variable argument count (e.g. `add`, `defaultTo`, `min`/`max`) — read the flag from the formula's `formula.json`, don't guess |
| Array literal | `{"type":"array","arguments":[{"formula":{...}}]}` | Construct an array (arguments are `[{formula}]` only — no name field) |
| Switch (conditional) | `{"type":"switch","cases":[{"condition":{...},"formula":{...}}],"default":{...}}` | Return the first case whose condition is true, else default (this is the real `switch` — NOT `defaultTo`). Core type allows a cases array, but the editor UI currently creates exactly **1 case + default** (every switch in a large real saved project has 1 case; the schemas package caps `cases` at length 1 for UI reasons) — generate 1 case + `default` for paste compatibility |
| Logical AND | `{"type":"and","arguments":[{"formula":{...}},{"formula":{...}}]}` | Boolean AND |
| Logical OR | `{"type":"or","arguments":[{"formula":{...}},{"formula":{...}}]}` | Boolean OR |
 
### CRITICAL: Reference named formulas with `apply` — the ONLY way
```json
{"type":"apply","name":"fBreadcrumbs","arguments":[]}
```
⚠ `{"path":["Formulas","fId"],"type":"path"}` does **not** work in the engine: `ComponentData` has no `Formulas` key (its namespaces are Location, Attributes, Variables, Contexts, URL parameters, Route parameters, Apis, ApiInputs, Args, Parameters, Event, ListItem, Page). Real saved projects confirm it: hundreds of `type:"apply"` references, zero `["Formulas",...]` paths. Earlier versions of this skill wrongly claimed both styles work — generate `apply` only for clipboard JSON. (The `.nc` Diff DSL used by the Nordcraft MCP is a different layer with different syntax — use `nordcraft-design-system` there.)
 
### Path Namespaces
 
| Namespace | Access | Notes |
|---|---|---|
| `Variables` | `{"path":["Variables","myVar"],"type":"path"}` | Component-local state |
| `Attributes` | `{"path":["Attributes","label"],"type":"path"}` | Passed-in data |
| *(none)* | — | There is **no `Formulas` path namespace** in `ComponentData` — reference named formulas with `{"type":"apply","name":"<formulaKey>","arguments":[...]}` only |
| `ListItem` | `{"path":["ListItem","Item"],"type":"path"}` | Current item in a repeated node — **any node type** (element OR component) |
| `ListItem` | `{"path":["ListItem","Index"],"type":"path"}` | Current index in a repeated node |
| `ListItem` | `{"path":["ListItem","Parent","Item"],"type":"path"}` | Parent context's current item (for nested repeats) |
| `Args` | `{"path":["Args","item"],"type":"path"}` | Iteration item **inside a formula callback** (e.g. inside `@toddle/filter`, `@toddle/map`) — NEVER in node-tree bindings |
| `Args` | `{"path":["Args","paramName"],"type":"path"}` | Parameter inside a custom formula |
| `Event` | `{"path":["Event"],"type":"path"}` | Entire event payload |
| `Event` | `{"path":["Event","data"],"type":"path"}` | Specific event property |
| `Parameters` | `{"path":["Parameters","myParam"],"type":"path"}` | Workflow parameter |
| `Apis` | `{"path":["Apis","/myApi","data"],"type":"path"}` | API response data |
| `Apis` | `{"path":["Apis","/myApi","error"],"type":"path"}` | API error |
| `Apis` | `{"path":["Apis","/myApi","isLoading"],"type":"path"}` | API loading state |
| `ApiInputs` | `{"path":["ApiInputs","inputName"],"type":"path"}` | Inputs merged into the API's data context |
| `Location` | `{"path":["Location","page"],"type":"path"}` | Current page name; also `["Location","path"]` (current path string) and `["Location","hash"]` (URL hash) — plus `params`/`query` objects |
| `Route parameters` | `{"path":["Route parameters","path","id"],"type":"path"}` | URL path parameter (current model — `ComponentData["Route parameters"]`) |
| `Route parameters` | `{"path":["Route parameters","query","q"],"type":"path"}` | URL query parameter |
| `URL parameters` | `{"path":["URL parameters","id"],"type":"path"}` | Legacy flat params (still common in saved projects) |
| `Location` | `{"path":["Location","params","id"],"type":"path"}` | Location params/query object |
| `Page` | `{"path":["Page","Theme"],"type":"path"}` | ⚠ `Page` holds **only** `{Theme}` in the core types — there is NO `Page.params`/`Page.query` |
| `Contexts` | `{"path":["Contexts","ProviderName","formulaKey"],"type":"path"}` | Context value — keyed by **provider first**, then formula/workflow **key** (see Contexts section). `["Contexts","theme"]` alone returns nothing |
 
---
 
## CRITICAL: Repeat namespaces — `ListItem` for nodes, `Args` for formulas
 
This rule confuses every Nordcraft assistant (including earlier versions of this skill). Burn it in:
 
| Where you're iterating | Access item | Access index | Parent context |
|---|---|---|---|
| **Any node in the nodes tree** with `repeat` set (element OR component — no distinction) | `{"path":["ListItem","Item"],"type":"path"}` | `{"path":["ListItem","Index"],"type":"path"}` | `{"path":["ListItem","Parent","Item"],"type":"path"}` |
| **Inside a formula callback** (the Formula argument of `@toddle/filter`, `@toddle/map`, `@toddle/find`, `@toddle/some`, `@toddle/every`, etc.) | `{"path":["Args","item"],"type":"path"}` | `{"path":["Args","index"],"type":"path"}` | n/a |
| **Inside a custom formula** with declared arguments | `{"path":["Args","paramName"],"type":"path"}` | n/a | n/a |
 
**`ListItem` is for the node tree only. `Args` is for formulas only.** They are never interchangeable. The node `type` (`"element"` vs `"component"`) makes no difference — both use `ListItem` when repeated.
 
`repeat` goes on the node itself and is a **formula directly** (NOT a `{data, key}` object). For keyed lists, add a sibling **`repeatKey`** formula (verified from engine: `repeat?: Formula`, `repeatKey?: Formula`):
```json
"repeat": {"path":["Variables","items"],"type":"path"},
"repeatKey": {"path":["ListItem","Item","id"],"type":"path"}
```
`repeat` may be any formula (path, apply, or function — e.g. `dropLast(range(0,N),1)`). `repeatKey` is optional; use it so reordered items move instead of re-rendering.
 
### Example — repeated `<img>` element bindings (correct)
```json
"imgNode": {
  "tag": "img",
  "type": "element",
  "attrs": {
    "src": {"path":["ListItem","Item","url"],"type":"path"},
    "alt": {"path":["ListItem","Item","alt"],"type":"path"}
  },
  "classes": {
    "is-active": {
      "formula": {
        "name":"@toddle/equals","type":"function",
        "arguments":[
          {"name":"First", "formula":{"path":["Variables","activeStep"],"type":"path"}},
          {"name":"Second","formula":{"path":["ListItem","Index"],"type":"path"}}
        ],
        "display_name":"Equals"
      }
    }
  },
  "repeat": {"type":"path","path":["Attributes","items"]}
}
```
 
### Example — `Args` correctly used inside a formula callback
```json
{
  "name":"@toddle/filter","type":"function",
  "arguments":[
    {"name":"Array","formula":{"path":["Variables","items"],"type":"path"}},
    {"name":"Formula","formula":{
      "name":"@toddle/equals","type":"function",
      "arguments":[
        {"name":"First", "formula":{"path":["Args","item","active"],"type":"path"}},
        {"name":"Second","formula":{"type":"value","value":true}}
      ]
    },"isFunction":true}
  ]
}
```
 
---
 
## Variables
 
```json
"variables": {
  "isHovered":  {"initialValue": {"type":"value","value":false}},
  "count":      {"initialValue": {"type":"value","value":0}},
  "items":      {"initialValue": {"type":"value","value":[]}},
  "activeItem": {"initialValue": {"type":"value","value":null}},
  "formData": {
    "initialValue": {
      "type":"object",
      "arguments":[
        {"name":"name",  "formula":{"type":"value","value":""}},
        {"name":"email", "formula":{"type":"value","value":""}}
      ]
    }
  },
  "navigationStack": {
    "initialValue": {
      "type": "path",
      "path": ["Attributes","folders"]
    }
  }
}
```
 
---
 
## Attributes
 
```json
"attributes": {
  "label":      {"name":"label",      "testValue":"Click me"},
  "isDisabled": {"name":"isDisabled", "testValue":false},
  "count":      {"name":"count",      "testValue":0},
  "item":       {"name":"item",       "testValue":{"id":"abc","name":"Test"}},
  "items":      {"name":"items",      "testValue":[]},
  "is-open":    {"name":"is-open",    "testValue":true}
}
```
 
Note: attribute names are whatever the component declares — there is no enforced kebab-case rule (this skill's own examples use both `is-open` and `isDisabled`). Always access via the exact declared key: `{"path":["Attributes","is-open"],"type":"path"}`. Match the naming style of the component you're editing.
 
---
 
## Formulas
 
Formula keys = short IDs; `name` = human-readable label. Editor prefers `type: "apply"` references.
 
```json
"formulas": {
  "fAbc123": {
    "name": "filteredItems",
    "formula": {
      "name": "@toddle/filter","type":"function",
      "arguments": [
        {"name":"Array","formula":{"path":["Variables","items"],"type":"path"}},
        {"name":"Formula","formula":{
          "name":"@toddle/equals","type":"function",
          "arguments":[
            {"name":"First",  "formula":{"path":["Args","item","active"],"type":"path"}},
            {"name":"Second", "formula":{"type":"value","value":true}}
          ],"display_name":"Equals"
        },"isFunction":true}
      ],
      "display_name":"Filter"
    },
    "memoize": false,
    "arguments": []
  },
  "fShared": {
    "name": "sharedValue",
    "formula": {"path":["Variables","myVar"],"type":"path"},
    "memoize": false,
    "arguments": [],
    "exposeInContext": true
  }
}
```
 
`exposeInContext: true` makes the formula available to subscribed descendants via `{"path":["Contexts","<ProviderName>","<formulaKey>"],"type":"path"}` (see Contexts section — subscription + provider-keyed path required).
 
---
 
## Shape table — bare formula vs `{formula}` wrapped (check this first when a paste breaks)

Most paste failures are wrapping mismatches. **Bare** = the value *is* a formula object. **Wrapped** = the value is `{"formula": <formula>, ...}`.

| Bare formula | Wrapped `{"formula": ...}` |
|---|---|
| Node `attrs.*`, component-instance `attrs.*` | `classes.*` → `{"formula": ...}` |
| Node `condition`, `repeat`, `repeatKey` | `TriggerWorkflow.parameters.*` |
| `SetVariable.data`, `TriggerEvent.data`, `TriggerWorkflowCallback.data` | `Fetch.inputs.*` |
| `SetURLParameters.parameters.*` ⚠ (opposite of TriggerWorkflow) | Route `info.*` (page meta) |
| API `url`, `body`, `autoFetch` | API `server.proxy.enabled`, `server.ssr.enabled`, `server.proxy.useTemplatesInBody` |
| Variable `initialValue`, formula `formula` | API `isError`, `timeout`, `hash`, `client.debounce` |
| Text node `value` | API `path.*` → `{"formula": ..., "index": n}`; `headers.*`/`queryParams.*` → `{"formula": ..., "enabled"?}` |

Rule of thumb: if the engine type reads `Record<string, Formula>` it's bare; if it reads `Record<string, {formula: Formula}>` it's wrapped. When in doubt, copy the field from a saved component (see Golden examples).

---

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

## Complete Built-in Formula Reference
 
_Authoritative — generated from the engine source (github.com/nordcraftengine/nordcraft, `packages/lib/formulas/*/formula.json`). Trust THIS over older tables; earlier versions of this skill had many wrong names._
 
### CRITICAL: formula arguments are POSITIONAL
A handler receives arguments by **array order** — `handler([arg0, arg1, ...])`. The `name` on each argument (`Input`, `Delimiter`, …) is only an editor label and does NOT affect evaluation. A 'wrong argument name' is never the cause of a broken formula; order and values are what matter.
 
### These names were WRONG in older versions of this skill
| Old (WRONG) | Real engine name |
|---|---|
| `@toddle/toNumber` | `@toddle/number` |
| `@toddle/toString` | `@toddle/string` |
| `@toddle/matchAll` | `@toddle/matches` |
| `@toddle/greaterOrEqual` | `@toddle/greaterOrEqueal *(engine misspelling — real)*` |
| `@toddle/notEquals` | `@toddle/notEqual` |
| `@toddle/replace` | `@toddle/replaceAll` |
| `@toddle/toLowerCase / toUpperCase` | `@toddle/lowercase / uppercase` |
| `@toddle/decodeJSON` | `@toddle/parseJSON` |
| `@toddle/random` | `@toddle/randomNumber` |
| `@toddle/sort` | `@toddle/sort_by` |
| `@toddle/delete` | `@toddle/deleteKey` |
| `@toddle/sqrt` | `@toddle/squareRoot` |
| `@toddle/log` | `@toddle/logarithm` |
| `@toddle/ceil / floor` | `@toddle/roundUp / roundDown` |
 
### Behavioral gotchas (verified from handlers)
- **Truthiness is Nordcraft's, not JavaScript's:** `toBoolean(value)` is `value !== false && value !== undefined && value !== null` (`packages/core/src/utils/util.ts`). So `""`, `0`, `[]` and `{}` are **truthy** everywhere (conditions, classes, switch cases). **`@toddle/defaultTo` returns the first value that is not `false`/`null`/`undefined`**, else null: `defaultTo("", "x")` → `""`, `defaultTo(0, 5)` → `0`, `defaultTo(false, "x")` → `"x"`. To fall back on empty string/array, test `size(value)` explicitly in a `switch`.
- **`@toddle/get` indexes strings by number**: `get("abc",1)` → `"b"`. No need to `split` a string to read a character. Path may be a single key or an array of keys.
- **`@toddle/range(min,max)` is INCLUSIVE** both ends: `range(0,6)` → 7 items. For N items use `range(0,N-1)` or `dropLast(range(0,N),1)`.
- **`@toddle/size`** → length for array/object/string, else null. **`min`/`max`** do `Math.min(...args.map(Number))` (Number(null)=0).
- **`@toddle/matches(input, regex, global, ignoreCase, multiline)`** → `Array<string>`; null-safe (returns `[]` for non-strings).
### Full formula list (98) — `@toddle/<id>`, arguments in positional order
| Formula | Arguments (in order) | Description |
|---|---|---|
| `@toddle/Id` | — | Generate a unique, consistent identifier. |
| `@toddle/absolute` | Value | Get the absolute value of a Number. |
| `@toddle/add` | 0, 1 | Get the sum of multiple numbers. |
| `@toddle/append` | Array, Item | Add an element to the end of an Array. |
| `@toddle/boolean` | Input | Convert a value of any type to a Boolean. |
| `@toddle/branchName` | — | Get the name of the current branch. For production, the branch name is 'main'. |
| `@toddle/canShare` | URL, Title, Text | Return a Boolean indicating whether the provided data can be shared (with the "Share" action). |
| `@toddle/capitalize` | String | Capitalize a string: make the first letter uppercase whilst keeping the rest lowercase. |
| `@toddle/clamp` | Value, Min, Max | Limit a value to a specified Min and Max value. |
| `@toddle/concatenate` | 0 | Concatenate two or more values. |
| `@toddle/currentURL` | — | Return the current URL of the browser. Use the "Parse URL" formula for working with the URL. |
| `@toddle/dateFromString` | Date string | Convert a string to a Date. |
| `@toddle/dateFromTimestamp` | Timestamp | Convert a timestamp (milliseconds) to a Date. |
| `@toddle/decodeBase64` | Base64 value | Deocde a base64 string to utf-8. |
| `@toddle/decodeURIComponent` | EncodedURI | Decode a URI component that was previously encoded with the Encode URI Component formula. |
| `@toddle/defaultTo` | 0, 1 | Return the first value that is not false/null/undefined (Nordcraft truthiness — `""` and `0` qualify). |
| `@toddle/deleteKey` | Object, Path | Return a copy of the input Object or Array without the specified key. |
| `@toddle/divide` | Dividend, Divisor | Perform a division calculation. |
| `@toddle/drop` | Array, Count | Remove items from the beginning of an Array or String. |
| `@toddle/dropLast` | Array, Count | Remove item(s) from the end of an Array or String. |
| `@toddle/encodeBase64` | Value | Encode a string to base64. |
| `@toddle/encodeJSON` | Data, Indent | Encode data as JSON. |
| `@toddle/encodeURIComponent` | URIComponent | Encode a URI component, escaping certain characters to their UTF-8 representation. |
| `@toddle/entries` | Object | Get an Array of entries from a given Object. |
| `@toddle/equals` | First, Second | Compute if values are identical. |
| `@toddle/every` | Array, Formula | Run a formula returns for all items in an Array. |
| `@toddle/filter` | Array, Formula | Return a new Array containing only the elements for which the provided formula evaluates to True. |
| `@toddle/find` | Array, Formula | Search through an Array of items and apply a formula to each item, to return the first item where the provided formula returns True. |
| `@toddle/findIndex` | Array, Formula | Search through an Array of items and apply a formula to each item, to return the index of the first item where the formula returns True. |
| `@toddle/findLast` | Array, Formula | Search through an Array of items and apply a formula to each item, to return the last item where the formula returns True. |
| `@toddle/first` | Array | Return the first item in an Array or the first character in a String. |
| `@toddle/flatten` | Array | Flatten a nested Array. |
| `@toddle/formatDate` | Date, Locale(s), Options | Format a date using the Intl.DateTimeFormat API. See the [DateTimeFormat docs on MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/DateTimeFormat). |
| `@toddle/formatNumber` | Input, Locale(s), Options | Format a Number using the Intl.NumberFormat API. See the [NumberFormat docs on MDN](). |
| `@toddle/fromEntries` | Array | Transform an Array of key-value pairs into an Object. This formula is the reverse of Entries. |
| `@toddle/get` | Object, Path | Extract a value from an Object, Array or String at the specified path. |
| `@toddle/getCookie` | Cookie name | Get the value of a cookie by name. This formula is available both server-side and client-side. Http-Only cookies will only be available server-side. |
| `@toddle/getElementById` | Id | Return a DOM element with a given id. |
| `@toddle/getFromLocalStorage` | Key | Read a value from local storage with the provided key. |
| `@toddle/getFromSessionStorage` | Key | Read a value from session storage with the provided key. |
| `@toddle/getHttpOnlyCookie` | Cookie name | Get the value of an Http-Only cookie by name. This formula is only intended to be used server-side for SSR/proxied API requests to read Http-Only cookies. |
| `@toddle/greaterOrEqueal` | First, Second | Compute whether a value is larger than or equal to another value. |
| `@toddle/greaterThan` | First, Second | Compute if a value is larger than another value. |
| `@toddle/groupBy` | Array, Formula | Group an Array of items into an Object based on a grouping formula. |
| `@toddle/includes` | Array, Item | Test if an Array or String includes a specific item or value.and [String.prototype.includes on MDN]() for more information. |
| `@toddle/indexOf` | Array, Item | Find the index of a specific item in an Array or String.and [String.prototype.indexOf on MDN]() for more information. |
| `@toddle/isServer` | — | Get information about whether formulas are currently evaluated server-side or client-side. |
| `@toddle/join` | Array, Separator | Combine an Array of Strings into a single String. |
| `@toddle/json` | Input, Indentation | Convert a value into a JSON String. |
| `@toddle/keyBy` | Array, Formula | Organize an Array of items into an Object based on a Key formula. |
| `@toddle/languages` | — | An array of the preferred languages for the user, based on the Navigator.languages property (on the client) or the Accept-Language header (on the server). |
| `@toddle/last` | Array | Get the last item in an Array or the last character in a String. |
| `@toddle/lastIndexOf` | Array, Item | Search an Array or String to find the index of the last occurrence of a specified item or substring. |
| `@toddle/lessOrEqual` | First, Second | Compute if a value is smaller than or equal to another value. |
| `@toddle/lessThan` | First, Second | Compute if a value is smaller than another value. |
| `@toddle/logarithm` | Number | Return the logarithm of a Number. |
| `@toddle/lowercase` | String | Convert a string to lowercase. |
| `@toddle/map` | Array, Formula | Run a formula on each item of an Array to return a new Array. |
| `@toddle/matches` | Input, Regular expression, Global search, Case insensitive, Multi line | Finds the (global) matches in a String based on a regular expression. |
| `@toddle/max` | 0, 1 | Find the largest Number from a list of inputs. |
| `@toddle/min` | 0, 1 | Find the smallest Number from a list of inputs. |
| `@toddle/minus` | Minuend, Substrahend | Subtract a Number from a Number. |
| `@toddle/modulo` | Dividend, Divider | Get the remainder when dividing two Numbers. |
| `@toddle/multiply` | 0, 1 | Multiply two or more Numbers. |
| `@toddle/not` | Input | Get the Boolean opposite of an input value. |
| `@toddle/notEqual` | First, Second | Compute if values are not identical. |
| `@toddle/now` | — | Get a Date representing "Now". |
| `@toddle/number` | Input | Convert a value of any type to a Number. |
| `@toddle/parseJSON` | JSON string, Date parsing | Parse a String to JSON. |
| `@toddle/parseURL` | URL, Base | Parse a URL. |
| `@toddle/power` | Base, Exponent | Raise a number to a power. |
| `@toddle/prepend` | Array, Item | Add an element to the start of an Array. |
| `@toddle/randomNumber` | — | Return a random Number between 0 and 1. |
| `@toddle/range` | Min, Max | Create an Array of numbers between a Min and Max value. |
| `@toddle/reduce` | Array, Formula, Accumulator | Reduce a group of items to a single value by applying each item to a reducer formula. |
| `@toddle/replaceAll` | Input, Search, Replace with | Replace all occurrences of a substring in a String. |
| `@toddle/reverse` | Array | Reverse the order of an Array. |
| `@toddle/round` | Input, Decimals | Round a Number to the nearest decimal point. |
| `@toddle/roundDown` | Input, Decimals | Round a Number down to the nearest decimal point. |
| `@toddle/roundUp` | Input, Decimals | Round a Number up to the nearest decimal point. |
| `@toddle/set` | Object, Path, Value | Set a value in an Object or Array based on a specified path. |
| `@toddle/shuffle` | Array | Shuffle items in an Array or String. |
| `@toddle/size` | Collection | Get the size of an Array, Object or String. |
| `@toddle/some` | Array, Formula | Run a formula on all items of an Array to determine if any item matches a set of conditions. |
| `@toddle/sort_by` | Array, Formula, Ascending? | Sort an Array using a formula. |
| `@toddle/split` | Input, Delimiter | Split a String into an Array of smaller strings each time a delimiter occurs. The delimiter will not be part of the output. |
| `@toddle/squareRoot` | Number | Get the square root of a Number. |
| `@toddle/startsWith` | String, Prefix | Check if a String has a given prefix. |
| `@toddle/string` | Input | Convert a value of any type to a String. |
| `@toddle/sum` | Array | Return the sum of an Array of numbers. |
| `@toddle/take` | Array, Count | Take items from the start of an Array or String. |
| `@toddle/takeLast` | Array, Count | Take items from the end of an Array or String. |
| `@toddle/timestamp` | Date | Get the timestamp from a Date, e.g. 1633462980000. |
| `@toddle/trim` | String | Remove any leading and trailing white spaces from a String. |
| `@toddle/typeOf` | Input | Get the type of a given input. |
| `@toddle/unique` | Array | Remove duplicate values from an Array. |
| `@toddle/uppercase` | String | Convert a String to uppercase. |
| `@toddle/userAgent` | — | Get the user agent for the browser or from the User-Agent header on the server. See [User-Agent on MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/User-Agent) for more information. |
 
## Node — Full Field Reference
 
Anatomy of an element node (template — **every field is optional in the engine model**; omit empty `attrs`/`classes`/`variants`/`events` freely. This full shape is a safe template when unsure, not a requirement):
 
```json
"nodeId": {
  "tag": "div",
  "type": "element",
  "attrs": {},
  "style": {
    "display": "flex",
    "flex-direction": "row"
  },
  "classes": {},
  "events": {},
  "children": [],
  "variants": [],
  "condition": null,
  "customProperties": {}
}
```
 
### `flex-direction` — editor convention, not an engine requirement
The editor always writes `"flex-direction":"row"` even though `row` is the CSS default (real saved projects are full of it), but neither CSS nor the engine requires it on paste. Include it when mimicking editor output; omitting it is valid.
 
### `customProperties` — bind CSS custom properties to formulas
Current engine model (`component.types.ts`: `customProperties?: Record<"--x", {formula, unit?, syntax?}>`):
```json
"customProperties": {
  "--my-color": {"formula": {"path":["Variables","brandColor"],"type":"path"}}
}
```
⚠ Field-name generations exist side by side: current core model is **`customProperties`** (record above); the older `'style-variables'` array (`[{category, name, formula, unit}]`) is `@deprecated`; and a legacy **`styleVariables`** record is still written by the editor all over real saved projects (typed `never` in current core — "legacy implementations added an invalid property… safely remove it" — i.e. current runtime strips/ignores it). For new pastes emit `customProperties`; when editing existing components, match whatever field that component already uses — copy a node from the target editor build and mirror its exact field name/structure.
 
### `classes` — conditional class names
```json
"classes": {
  "is-active":   {"formula": {"path":["Attributes","isActive"],"type":"path"}},
  "is-disabled": {"formula": {"path":["Attributes","isDisabled"],"type":"path"}}
}
```
 
### `variants` — state-based style overrides
```json
"variants": [
  {"hover":true, "style":{"background-color":"#f0f0f0"}},
  {"active":true, "style":{"transform":"scale(0.98)"}},
  {"focus-visible":true, "style":{"outline":"2px solid blue"}},
  {"className":"is-active", "style":{"background-color":"blue","color":"white"}},
  {"className":"is-disabled","style":{"opacity":0.5,"cursor":"not-allowed"}},
  {"mediaQuery":{"min-width":"768px"},"style":{"display":"flex"}}
]
```
 
### `condition` — show/hide node
The formula object goes **directly** on `condition` — NOT wrapped:
```json
"condition": {
  "name":"@toddle/greaterThan","type":"function",
  "arguments":[
    {"name":"First","formula":{
      "name":"@toddle/size","type":"function",
      "arguments":[{"name":"Collection","formula":{"path":["Variables","items"],"type":"path"}}],
      "display_name":"Size"
    }},
    {"name":"Second","formula":{"type":"value","value":0}}
  ],
  "display_name":"Greater than"
}
```
 
### Text node
```json
"textId": {
  "type": "text",
  "value": {"path":["Attributes","label"],"type":"path"}
}
```
(Text nodes have no `events` field in the engine model — don't add one.)
 
### Component instance node
```json
"compId": {
  "name": "my-card",
  "type": "component",
  "attrs": {
    "title":    {"path":["Variables","cardTitle"],"type":"path"},
    "isActive": {"type":"value","value":false}
  },
  "style": {},
  "events": {
    "onClose": {
      "actions": [{"type":"SetVariable","variable":"showModal","data":{"type":"value","value":false}}],
      "trigger": "onClose"
    }
  },
  "repeat": null,
  "children": [],
  "customProperties": {}
}
```
 
Component-instance extras (core `ComponentNodeModel`): `"package"` (package name for packaged components; omit/null for project-local) and `"path"` (component path — semantics not documented in the types; observed in saved instances, copy exactly from a working instance). Name the component by `name` + `package`/`path` exactly as the editor saved a working instance — don't guess package paths.

### Slot node
A slot's name is a **top-level `name` field** on the node (verified: `createSlot.ts` reads `node.name ?? 'default'`). Do NOT put the name in `attrs`. Omit `name` for the default (unnamed) slot. Always give a slot fallback children so the component doesn't render blank when no content is provided. Slots **cannot** have `repeat`/`repeatKey` or `events` (typed `never` in core) — put repeats on child nodes instead. (Text nodes, by contrast, *can* carry `condition`, `repeat`, `repeatKey`, and `slot`.)
```json
"defaultSlot": {
  "type": "slot",
  "children": ["fallbackText"],
  "condition": null
}
"namedSlot": {
  "type": "slot",
  "name": "header",
  "children": ["headerFallback"],
  "condition": {"path":["Variables","showHeader"],"type":"path"}
}
```
A child is placed into a named slot via its own `slot` property (next section); children with no `slot` go to the default slot.
 
### Child targeting a named slot
```json
"childId": {
  "tag": "div",
  "slot": "header",
  "type": "element",
  "attrs": {}, "style": {}, "events": {}, "classes": {},
  "children": [], "variants": [], "customProperties": {}
}
```
 
---
 
## APIs

API keys are **arbitrary strings** — the leading-slash style (`"/getUsers"`) in examples is a legacy habit, not a rule. Whatever key you choose must match **exactly** in three places: the `apis` record key, `["Apis", "<key>", ...]` formula paths, and `Fetch.api`. Prefer plain names (`"getUsers"`) for new APIs.

```json
"apis": {
  "/getUsers": {
    "url": {"type":"value","value":"https://api.example.com"},
    "name": "/getUsers",
    "path": {"seg1":{"index":0,"formula":{"type":"value","value":"users"}}},
    "type": "http","method": "GET",
    "headers": {},
    "queryParams": {
      "page": {
        "enabled":{"type":"value","value":true},
        "formula":{"path":["Variables","currentPage"],"type":"path"}
      }
    },
    "body": null,
    "inputs": {},
    "client": {},
    "server": {
      "ssr":   {"enabled":{"formula":{"type":"value","value":false}}},
      "proxy": {"enabled":{"formula":{"type":"value","value":false}}}
    },
    "autoFetch": {"type":"value","value":true},
    "isError": {"formula":{"type":"value","value":false}},
    "timeout": {"formula":{"type":"value","value":10000}},
    "version": 2,
    "redirectRules": {}
  }
}
```
 
**API access in formulas:**
- Data: `{"path":["Apis","/getUsers","data"],"type":"path"}`
- Error: `{"path":["Apis","/getUsers","error"],"type":"path"}`
- Loading: `{"path":["Apis","/getUsers","isLoading"],"type":"path"}`
**Advanced API options:**
- `"autoFetch": {"type":"value","value":true}` — fetch on mount
- `"server": {"ssr": {"enabled": {"formula": {"type":"value","value":true}}}}` — server-side rendering. SSR runs **only** when this is enabled, and then only APIs with `autoFetch` are fetched server-side. (Data-exposure/plan considerations are project policy, not engine behaviour — check your project's requirements.)
- `"server": {"proxy": {"enabled": {"formula": {"type":"value","value":true}}}}` — proxy through Nordcraft edge (required for HttpOnly cookie auth)
- `"isError": {"formula": <formula>}` — custom error formula (for GraphQL which returns 200 on error); omit entirely for default (status ≥400) behaviour. Never `"isError": {}` — empty wrapper is invalid.
- `"timeout": {"formula": <formula>}` — timeout in ms; omit to disable. Never `"timeout": {}`.
- `"redirectRules": {"ruleKey": {"formula": <formula>, "statusCode": <formula?>, "index": <number>}}` — formula returns a URL to redirect (e.g. 401 → login), or null for no redirect; `index` orders rules.
- `client` extras (all optional, v2): `onCompleted` / `onFailed` / `onMessage` (`{trigger, actions}` EventModels — act on 401s in `onFailed`), `parserMode` (`auto|text|json|event-stream|json-stream|blob`, default auto), `credentials` (`include|same-origin|omit`, default same-origin), `debounce: {"formula": <ms>}`.
- `"dependsOn": ["apiKey", ...]` — API keys this request waits on.
- **WebSocket / streaming APIs:** same `ApiRequest` shape with `"type": "ws"` instead of `"http"`; incoming messages arrive via `client.onMessage` (`{trigger, actions}`), and `parserMode` `event-stream`/`json-stream` apply to streamed responses. (Only `http` is shown in this skill's examples — copy a saved ws API from the editor for field-level detail.)
- `server.proxy.useTemplatesInBody: {"formula": <bool>}` — process body templates (e.g. HttpOnly cookie values) when proxying.
- Query params (v2) are `{formula, enabled?}` records keyed by param name — **no `name` field** (that's the legacy API shape only).
---
 
## Lifecycle
 
`onLoad`/`onAttributeChange` are `EventModel`s — **`trigger` is a required string field**. Observed in real saved projects: `onLoad` triggers vary (`"Load"` most common, also `"load"`/`"onLoad"`), `onAttributeChange` is consistently `"Attribute change"`. The runtime dispatches lifecycle actions by field (it runs `.actions` directly), but the type requires `trigger` — always include it, and copy the exact string from a component saved in the target editor build:

```json
"onLoad": {
  "trigger": "Load",
  "actions": [
    {"type":"SetVariable","variable":"isLoading","data":{"type":"value","value":true}},
    {"type":"TriggerWorkflow","workflow":"wfFetch","parameters":{}}
  ]
}
```

```json
"onAttributeChange": {
  "trigger": "Attribute change",
  "actions": [
    {"type":"SetVariable","variable":"selectedId","data":{"path":["Attributes","itemId"],"type":"path"}}
  ]
}
```

When no lifecycle: `"onLoad": null` — not an empty object. (Same rule for node events everywhere: handler = `{trigger, actions[...]}` with `trigger` naming the DOM event without `on` prefix, e.g. `"click"`.)
 
`onAttributeChange` fires when **any** attribute changes — not just a specific one. Use `@toddle/get` on specific attributes if you need to check which one changed.
 
---
 
## Custom Events (component outputs)
 
```json
"events": [
  {"name":"onClose",  "dummyEvent":null},
  {"name":"onSubmit", "dummyEvent":{"data":{},"success":true}},
  {"name":"onClick",  "dummyEvent":"event"},
  {"name":"onCrumbClick","dummyEvent":0}
]
```
 
---
 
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
 
## Component meta

Components/pages may carry `meta` (`ComponentMeta`): `description` (string — useful for AI agents), `tags` (string[]), `testScenarios` (record of `{isDefault?, attributes?, variables?, apis?, path?, query?, contexts?}`), and `canvas` (`{style?, customProperties?}` — editor canvas defaults). Set `description`/`tags` on shared components so future agents (and humans) can discover them correctly.

---

## Theme System
 
### Option A: Nordcraft native themes (recommended for new projects)
Use the theme editor to define CSS variables project-wide. Switch themes with `@toddle/setTheme` action. ⚠ `font-family` tokens only render if the font is actually loaded/delivered in the project (e.g. a loaded webfont/Fontsource/Google Fonts face) — declaring e.g. `--font-display: Geist, sans-serif` without loading Geist silently falls back to the next family in the stack. Verify the font resolves in the editor before relying on it.
 
### Option B: CSS vars via className variants (for design system tokens)
> Example pattern from a specific project ("Lobby" design system) — the *mechanism* (CSS variables defined in variant styles, consumed with fallbacks) is general Nordcraft; the `--lobby--*` token names below are **that project's**, not engine defaults. Substitute your own project's token names.
Inject prefixed tokens via className variants on root node:
 
```json
"variants": [
  {
    "className": "theme-light",
    "style": {
      "--lobby--foregrounds-fg-base": "#18181B",
      "--lobby--backgrounds-bg-base": "#FFFFFF",
      "--lobby--borders-border-base": "#E4E4E7"
    }
  },
  {
    "className": "theme-dark",
    "style": {
      "--lobby--foregrounds-fg-base": "#F4F4F5",
      "--lobby--backgrounds-bg-base": "#212124",
      "--lobby--borders-border-base": "rgba(255,255,255,0.1)"
    }
  }
]
```
 
Then use tokens everywhere with fallbacks: `"color":"var(--lobby--foregrounds-fg-base, #18181B)"`.
 
### `data-nc-theme` attribute — override theme on specific elements
```json
"attrs": {
  "data-nc-theme": {"type":"value","value":"dark"}
}
```
This element and all its children will use the specified theme.
 
---
 
## Design System Token Pattern (example project: --lobby--)

> Project-specific example (the "Lobby" token set), **not** a Nordcraft engine default. In any project: use that project's own tokens instead of hardcoded hex, and always include a fallback value. If the current project has no `--lobby--*` tokens, ignore the names below and apply the pattern with the project's real tokens:
```
"color": "var(--lobby--foregrounds-fg-base, #18181B)"
```
 
**Token categories:**
- `--lobby--foregrounds-fg-base/subtle/muted/disabled/on-color/on-inverted/interactive/error`
- `--lobby--backgrounds-bg-base/component/subtle/disabled/field/overlay/highlight/base-hover/component-hover/base-pressed/component-pressed`
- `--lobby--borders-border-base/strong/interactive/error/danger/transparent`
- `--lobby--buttons-button-neutral/inverted/danger/transparent` + hover/pressed variants
- `--lobby--contrast-contrast-bg-base/subtle/fg-primary/fg-secondary/border-base/border-top/border-bot`
- `--lobby--tag-neutral-tag-neutral-bg/text/border/icon/bg-hover`
- `--lobby--tag-blue/red/purple/green/orange-*`
- `--lobby--alphas-alpha-2/4/6/8/10/12/16/24/40/56/64/72/80/88`
---
 
## Component Design Principles
 
### Atoms — attributes only, no variables
Pure display. CSS hover via `"hover":true` variant — no `isHovered` variable needed.
Examples: `tag-pill`, `empty-state`, `breadcrumb-item`
 
### Molecules — attributes + variables for internal state
Add `isHovered` variable only when hover drives child visibility (not just CSS).
Use `mouseenter`/`mouseleave` events + `SetVariable`.
Examples: `category-tab` (CSS-only hover), `folder-item`, `media-item` (variable hover)
 
### Views / Containers — full state, formulas, workflows, context
Navigation state, data fetching, derived values, context providing.
 
---
 
## Animations

Nordcraft has a visual animation editor (docs: <https://docs.nordcraft.com/styling/animation-editor>); animations render as pure CSS `@keyframes`. In the node model (`component.types.ts`, `node-schema.ts`) the `animations` field is a **record**, not an array:

- Outer key = animation ID — must be **globally unique**; prefix with the file/component name, e.g. `"myComponent-fadeIn"` (per `SCHEMA_DESCRIPTIONS.animationKey`).
- Inner value = record of keyframes, keyed by a unique keyframe key.
- Each keyframe = `{position, key, value}`: `position` is a number 0–1, `key` the CSS property, `value` its string value at that point.

```json
"animations": {
  "myComponent-fadeIn": {
    "kf-start": {"position": 0, "key": "opacity", "value": "0"},
    "kf-mid":   {"position": 0.5, "key": "transform", "value": "translateY(4px)"},
    "kf-end":   {"position": 1, "key": "opacity", "value": "1"}
  }
}
```

Duration, delay, easing and iteration are animation-editor properties (the editor generates the `animation` CSS referencing the animation name — inspect the CSS panel for the generated output); they are **not** fields on the node keyframes in the schema. Do not invent `{trigger, keyframes:[{offset, style}], options}` objects — that shape does not exist in the engine model. If a paste target rejects the record shape, copy an animated element from that editor build and match its exact serialization.
 
---
 
## Pages — route declaration & URL parameters

Pages do **not** have a top-level `"parameters"` block. The route lives under `"route"` (`PageRoute = RouteDeclaration & {info?, response?}` in `component.types.ts`):

```json
"route": {
  "path": [
    {"type":"static","name":"products"},
    {"type":"param","name":"id","testValue":"123"}
  ],
  "query": {"q": {"name":"q","testValue":""}},
  "info": {
    "title":       {"formula": {"type":"value","value":"Products"}},
    "description": {"formula": {"type":"value","value":"All products"}},
    "language":    {"formula": {"type":"value","value":"en"}},
    "theme":       {"formula": {"type":"value","value":"light"}},
    "icon":        {"formula": {"type":"value","value":"/favicon.svg"}},
    "charset":     {"formula": {"type":"value","value":"utf-8"}}
  }
}
```

- Path segments: `{"type":"static","name":...}` (optional `testValue` must be absent/`never`) or `{"type":"param","name":...,"testValue":...}` (both may carry `"optional":true`). Query entries are `{name, testValue}` records keyed by param name.
- Every `info` entry is wrapped `{"formula": <formula>}` — never a bare formula. Real saved projects also carry `info.meta` (record of meta-tag nodes) — copy from a saved page if you need it.
- Access values via **`["Route parameters","path","id"]`** and **`["Route parameters","query","q"]`** (current model). Legacy/alternate: `["URL parameters","id"]` (still widespread in saved projects) and `["Location","params",...]` / `["Location","query",...]`.
- ⚠ There is **no** `["Page","params",...]` or `["Page","query",...]` — `Page` in `ComponentData` holds only `{Theme}`.
 
---
 
## Recursive Workflows
 
Workflows can call themselves. Use with a base case to prevent infinite loops:
 
```json
"wfCountDown": {
  "name":"countDown",
  "parameters":[],
  "actions": [
    {
      "type":"SetVariable","variable":"count",
      "data":{
        "name":"@toddle/minus","type":"function",
        "arguments":[
          {"name":"Minuend",    "formula":{"path":["Variables","count"],"type":"path"}},
          {"name":"Subtrahend", "formula":{"type":"value","value":1}}
        ],
        "display_name":"Minus"
      }
    },
    {
      "type": "Switch",
      "cases": [
        {
          "condition": {
            "name": "@toddle/greaterThan", "type": "function",
            "arguments": [
              {"name": "First", "formula": {"path": ["Variables", "count"], "type": "path"}},
              {"name": "Second", "formula": {"type": "value", "value": 0}}
            ],
            "display_name": "Greater than"
          },
          "actions": [
            {"type": "TriggerWorkflow", "workflow": "wfCountDown", "parameters": {}}
          ]
        }
      ],
      "default": {"actions": []}
    }
  ]
}
```
(The `Switch` guard is the base case: recursion continues only while `count > 0` after decrementing. Never emit an unguarded self-trigger.)
 
---
 
## Common Gotchas
 
| Issue | Fix |
|---|---|
| Repeated nodes show no data | Use `ListItem.Item` and `ListItem.Index` for ALL node-tree repeats (element OR component). `Args.*` is for formulas only — never node-tree bindings. |
| `Args.item` returns nothing in a node binding | You're in the node tree — switch to `ListItem.Item`. `Args` only works inside formula callbacks (`@toddle/filter`/`map`/`find`/etc.) or as parameters of custom formulas. |
| `condition` not working | Put formula object directly on `condition`, NOT wrapped in `{"formula":{...}}` |
| Formula attr shows wrong value | Check: using `type:"apply"` with the correct formula **key**? (`["Formulas",...]` paths don't exist in `ComponentData`) |
| `activeFolder` showing wrong data | Double-check formula ID — `fCurrentFolder` not `fCurrentView` |
| Hover style not applying | Check `"hover":true` variant exists on the exact node |
| CSS vars not resolving | Check token name matches exactly, include fallback hex |
| Component paste references undeclared `var(--token)` | Editor accepts the paste but reports undeclared CSS tokens at runtime — paste the `css-variables` theme tokens **before** any component that references them |
| `onLoad` with no actions | `"onLoad":null` not `"onLoad":{"actions":[]}` |
| `TriggerWorkflow` with no params | `"parameters":{}` NEVER `null` |
| `display: flex` without `flex-direction` | Valid — `row` is the CSS default and the engine doesn't require it. The editor always writes it; include only to mimic editor output |
| `scale` in variants | `"transform":"scale(1.02)"` not `"scale":"1.02"` |
| `max-w` in style | `"max-width"` |
| `tracking` in style | `"letter-spacing"` |
| `rounded` in style | `"border-radius"` |
| `autoFetch:true` expecting SSR | `autoFetch` alone does **not** enable SSR. SSR requires `server.ssr.enabled:true`, and then only autoFetch APIs are fetched server-side |
| Proxy disabled + HttpOnly cookies | HttpOnly cookies only work with proxy enabled |
| Context not found in descendant | Provider needs `exposeInContext:true` AND consumer must declare a `contexts` subscription for that provider; path is `['Contexts', providerKey, formulaKey]` (IDs, not display names) |
| `onAttributeChange` fires too often | It fires for ALL attribute changes — filter inside the actions |
 
---
 
## Generation Rules
 
1. **Always output real Nordcraft JSON** — never `.nc` DSL text
2. **Use the right paste mode** — files / nodes / variables / attributes / formulas / workflows / css-variables
3. **Node IDs** — short unique alphanumeric strings, unique within component only
4. **Formula/workflow keys** — short IDs (e.g. `Dk3o1e`); `name` field is readable label
5. **Style-variable field** — emit current `customProperties:{}`; on existing components match the field they already use (legacy `styleVariables` records are stripped by current core, and `'style-variables'` arrays are deprecated)
6. **`flex-direction`** — editor convention only; valid to omit (CSS default `row`)
7. **Use design system tokens** when available — always with fallback hex value
8. **Warn about dependencies** — flag any components the snippet references that must exist
9. **Contexts need both sides** — provider `exposeInContext:true` **and** a consumer `contexts` subscription; read via `['Contexts', providerKey, formulaKey]`
10. **Reference named formulas with `type:"apply"` only** — `["Formulas",...]` paths don't exist in `ComponentData`
11. **Tokens before components** — paste `css-variables` theme tokens before pasting any component that references `var(--token)`; undeclared tokens paste without error but fail at runtime
## Golden examples (match these exactly — mined from a real editor-saved project)

When a shape above is in doubt, these editor-saved fragments win. Re-capture equivalents from the target project whenever pastes fail.

**Lifecycle triggers** (values as saved; runtime dispatches by field, but include `trigger`):
```json
"onLoad": {"actions": [...], "trigger": "Load"}
"onAttributeChange": {"actions": [...], "trigger": "Attribute change"}
```

**Context subscription + read** (consumer component):
```json
"contexts": {"website-ship-it": {"formulas": ["ip340W"], "workflows": ["R7TvPq"], "componentName": "website-ship-it"}}
{"path": ["Contexts", "website-ship-it", "ip340W"], "type": "path"}
```

**Cross-component workflow call** (packaged provider via `contextProvider`):
```json
{"type": "TriggerWorkflow", "workflow": "fhkO9x",
 "parameters": {"id": {"formula": {"path": ["Variables", "id-with-default"], "type": "path"}}},
 "contextProvider": "sparkcore/sc-trigger-button-context"}
```

**Page route** (404 page of a saved project, trimmed):
```json
"route": {
  "info": {
    "title": {"formula": {"type": "value", "value": "Nordcraft — 404"}},
    "language": {"formula": {"type": "value", "value": "en-us"}},
    "description": {"formula": {"type": "value", "value": "404 — Sorry, this page is gone!"}}
  },
  "path": [{"name": "404", "type": "static"}],
  "query": {}
}
```

**Animation** (as saved):
```json
"animations": {"animation-diMMIZ": {"a": {"key": "opacity", "value": 0, "position": 0}, "b": {"key": "opacity", "value": 1, "position": 1}}}
```
(Note: `value` may be a number, not only a string.)

> To extend this section for a specific project: copy one small component, one page route, and one workflow **from that project's editor JSON** and paste them here verbatim. Golden examples from the target build outrank every table in this skill.

---

## Engine-verified patterns (events, stacking, API auth)
 
_Inner shapes verified against the Nordcraft engine types on `main` in `nordcraftengine/nordcraft` (checked Dec 2026; this section's patterns were originally verified at commit `5ee9b9c` and re-checked). Outer paste envelopes: editor-observed, see disclaimer at top._
 
### Event payloads — `Event` is the raw DOM event
In any element event handler, `Event` is the native DOM event (`{...data, Event: e}`), so read data with plain property paths:
 
| Event | Path |
|---|---|
| input / textarea value | `{"path":["Event","target","value"],"type":"path"}` |
| checkbox checked | `{"path":["Event","target","checked"],"type":"path"}` |
| select value | `{"path":["Event","target","value"],"type":"path"}` |
| keydown/keyup key | `{"path":["Event","key"],"type":"path"}` |
| keydown/keyup code | `{"path":["Event","code"],"type":"path"}` |
| modifier flags | `{"path":["Event","shiftKey"],"type":"path"}` (also `ctrlKey`, `altKey`, `metaKey`) |
| click coords / button | `{"path":["Event","clientX"],"type":"path"}`, `clientY`, `{"path":["Event","button"],"type":"path"}` |
 
**Paste:** do NOT path into `Event.clipboardData` (it's a DataTransfer object, not path-readable). The `input` event fires after a paste, so read the result from `Event.target.value`.
 
### Absolute positioning & stacking
An absolutely positioned child needs an ancestor with `position: relative`. `z-index` is a normal `style` value (string). Canonical:
```json
"wrap":  {"tag":"div","type":"element","style":{"position":"relative"},"children":["overlay"],"customProperties":{}},
"overlay":{"tag":"div","type":"element","style":{"position":"absolute","top":"0","left":"0","z-index":"10"},"children":[],"customProperties":{}}
```
 
### API authentication (v2 APIs)
Header values are objects `{ "formula": <formula>, "enabled": <formula> }` — NOT a bare formula. `proxy`/`ssr` `enabled` wrap in `{ "formula": ... }`. The 401/refresh hook is `client.onFailed` (an EventModel), not `@error`.
```json
"/getSecure": {
  "url": {"type":"value","value":"https://api.example.com"},
  "name":"/getSecure","type":"http","method":"GET","version":2,
  "headers": {
    "Authorization": {
      "formula": {"name":"@toddle/concatenate","type":"function","arguments":[
        {"name":"0","formula":{"type":"value","value":"Bearer "}},
        {"name":"1","formula":{"path":["Variables","authToken"],"type":"path"}}
      ],"display_name":"Concatenate"},
      "enabled": {"type":"value","value":true}
    }
  },
  "server": {
    "proxy": {"enabled": {"formula": {"type":"value","value":true}}},
    "ssr":   {"enabled": {"formula": {"type":"value","value":true}}}
  },
  "autoFetch": {"type":"value","value":true}
}
```
For HttpOnly-cookie auth, enable `proxy` (cookies are attached server-side) and leave headers empty. To act on a 401, put a `Switch`/navigate in `client.onFailed.actions`.
 
### Note on `.nc`
`.nc` is the editor's internal text format — it is NOT the copy/paste format. Always generate the JSON paste formats in this skill; never emit `.nc` syntax.
 
## Resources
- Docs: https://docs.nordcraft.com
- Formula reference: https://docs.nordcraft.com/references/formulas
- Actions reference: https://docs.nordcraft.com/references/actions
- GitHub: https://github.com/nordcraftengine/nordcraft
- Community: https://discord.gg/nordcraft
- Engine types (ground truth for shapes): `packages/core/src/component/component.types.ts`, `packages/core/src/formula/formula.ts`, `packages/core/src/api/apiTypes.ts`, schemas in `packages/schemas/src/*-schema.ts`, handlers in `packages/lib/formulas/*/handler.ts` — all in `nordcraftengine/nordcraft`