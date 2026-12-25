# Migration — <asset> v<old> → v<new> (BREAKING)

## What changed
| Kind | Old | New |
|---|---|---|
| Attribute renamed | `isDisabled` | `disabled` |
| Event payload | Spark object | bare boolean |
| Token renamed/removed | `<namespace>-border` | `<namespace>-border-strong` |
| Slot removed/renamed | … | … |

## Steps
1. Paste updated theme tokens (if any) first: `css-variables` mode.
2. Update dependent components/blocks (list).
3. Update page instances: attribute renames, event re-wiring (exact old → new JSON fragments).
4. Re-test: controlled loops, payloads, focus, light/dark.

## Compatibility
- Deprecated items remain functional until: <version/date> (one minor cycle minimum).
- Shim/alias provided: yes/no + details.
- Tested on: editor build <…>, Spark Core package <…>.
