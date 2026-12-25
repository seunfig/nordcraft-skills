> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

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
 
