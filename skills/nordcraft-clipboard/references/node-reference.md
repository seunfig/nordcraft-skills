> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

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
 
