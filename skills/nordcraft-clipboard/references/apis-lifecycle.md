> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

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
 
