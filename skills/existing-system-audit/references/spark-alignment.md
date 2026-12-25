# Spark alignment decisions

Per component family, choose the **least invasive correct** option. Official-docs and portfolio projects prove multiple patterns are legitimate — alignment means *integrity* (subscriptions resolve, contracts single-sourced, parts exist in the installed package), not visual uniformity.

| Situation | Alignment move |
|---|---|
| Trigger/close slot needs wiring | Embed `sc-button` (default Spark contract) |
| Custom button anatomy/host styling matters, trigger context needed | Native button **consuming** `sc-trigger-button-context` / `sc-close-button-context` (official `button-base` pattern): copy exact context paths from the installed trigger components, declare subscriptions, verify `dir`/`role`/`type` behaviour live. Context keys are install-specific — never transplant keys between projects/files |
| Standalone button, no trigger role | Plain native button is correct; introducing Spark adds nothing |
| Dialog-family parts used raw in pages | Thin 1:1 part wrappers (official dialog family shape) *if* reused >once; otherwise keep raw with documented anatomy |
| Generated IDs needed (labelledby, input association) | Proven forms only: built-in `Id` direct initializer, or package-qualified `uuid` (`"package":"sparkcore"`). Bare unqualified `uuid` is a known invalid form. Explicit consumer-supplied `id`/`for` attributes are the alternative pattern when the composing wrapper owns identity |
| Context subscriptions invalid/stale | Rewire subscribers to the canonical exposed formula first; delete duplicates after; never delete a still-subscribed definition |
| Duplicated formulas/workflows (random-ID + named copies) | Canonicalise to the named contract; map by behaviour (identical paths/actions), rewire callers, then retire |
| Scrollable overlay content | Move into the primitive's scroll-area part (not Content root) |
| Controlled state | Exactly one owner: pass attribute through + handle change event, *or* wrapper-owned sync in lifecycle — never both |

Every move records: installed-package evidence, consumer impact, regression check. Anything the installed package can't express is a recorded deviation, not a hack.
