> Extracted verbatim from `skills/nordcraft/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

## Complete Built-in Formula Reference
 
_Authoritative — generated from the engine source (github.com/nordcraftengine/nordcraft, `packages/lib/formulas/*/formula.json`). Trust THIS over older tables; earlier versions of this skill had many wrong names._
 
### CRITICAL: formula arguments are POSITIONAL
A handler receives arguments by **array order** — `handler([arg0, arg1, ...])`. The `name` on each argument (`Input`, `Delimiter`, …) is only an editor label and does NOT affect evaluation. A 'wrong argument name' is never the cause of a broken formula; order and values are what matter.
 
### These names were WRONG in older versions of this skill
| Old (WRONG) | Real engine name |
|---|---|
| `@toddle/toNumber` | `@toddle/number` |
| `@toddle/toString` | `@toddle/string` |
| `@toddle/matchAll` | `@toddle/matches` |
| `@toddle/greaterOrEqual` | `@toddle/greaterOrEqueal *(engine misspelling — real)*` |
| `@toddle/notEquals` | `@toddle/notEqual` |
| `@toddle/replace` | `@toddle/replaceAll` |
| `@toddle/toLowerCase / toUpperCase` | `@toddle/lowercase / uppercase` |
| `@toddle/decodeJSON` | `@toddle/parseJSON` |
| `@toddle/random` | `@toddle/randomNumber` |
| `@toddle/sort` | `@toddle/sort_by` |
| `@toddle/delete` | `@toddle/deleteKey` |
| `@toddle/sqrt` | `@toddle/squareRoot` |
| `@toddle/log` | `@toddle/logarithm` |
| `@toddle/ceil / floor` | `@toddle/roundUp / roundDown` |
 
### Behavioral gotchas (verified from handlers)
- **Truthiness is Nordcraft's, not JavaScript's:** `toBoolean(value)` is `value !== false && value !== undefined && value !== null` (`packages/core/src/utils/util.ts`). So `""`, `0`, `[]` and `{}` are **truthy** everywhere (conditions, classes, switch cases). **`@toddle/defaultTo` returns the first value that is not `false`/`null`/`undefined`**, else null: `defaultTo("", "x")` → `""`, `defaultTo(0, 5)` → `0`, `defaultTo(false, "x")` → `"x"`. To fall back on empty string/array, test `size(value)` explicitly in a `switch`.
- **`@toddle/get` indexes strings by number**: `get("abc",1)` → `"b"`. No need to `split` a string to read a character. Path may be a single key or an array of keys.
- **`@toddle/range(min,max)` is INCLUSIVE** both ends: `range(0,6)` → 7 items. For N items use `range(0,N-1)` or `dropLast(range(0,N),1)`.
- **`@toddle/size`** → length for array/object/string, else null. **`min`/`max`** do `Math.min(...args.map(Number))` (Number(null)=0).
- **`@toddle/matches(input, regex, global, ignoreCase, multiline)`** → `Array<string>`; null-safe (returns `[]` for non-strings).
