> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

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
 
