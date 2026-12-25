> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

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
 
