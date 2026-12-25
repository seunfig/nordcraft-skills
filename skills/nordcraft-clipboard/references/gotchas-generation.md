> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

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
