> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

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
 
