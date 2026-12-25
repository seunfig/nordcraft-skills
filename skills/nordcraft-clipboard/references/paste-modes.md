> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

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
 
