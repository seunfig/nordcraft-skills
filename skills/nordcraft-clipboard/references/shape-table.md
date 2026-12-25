> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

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

