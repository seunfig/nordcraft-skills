> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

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
 
