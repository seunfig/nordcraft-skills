> Extracted verbatim from `skills/spark-core-nordcraft/SKILL.md §` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

 ## 3. Provider (`sc-provider`) — required app wrapper

Docs: *"a required wrapper for applications using Spark Core components"*; place the whole app in
its default slot. It manages modal/overlay behaviour and scroll prevention, and exposes context:

| Context | Kind | Doc-sourced behaviour |
|---|---|---|
| `sc-provider / registerModal` | workflow | Register a modal by unique `id` (required). ≥1 registered modal **prevents page scrolling**. |
| `sc-provider / unregisterModal` | workflow | Remove by the same `id`; scrolling restored when none remain. |
| `sc-provider / openModals` | formula | Array of IDs of currently registered open modals (since v1.2.2). |
| `sc-provider / scrollbarCorrection` | formula | Padding applied to `<body>` while scroll is prevented, so removing the scrollbar causes no layout shift. |
| `sc-provider / isIphone` · `isAndroid` · `isIpad` | formulas | Device-detection booleans for platform-specific behaviour. |

Notes: the docs state *that* scrolling is prevented, not the exact CSS mechanism — don't assert
`overflow:hidden` specifics as documented fact. A Rubies wrapper named `app-provider` around
`sc-provider` is a project convention (Appendix A), not required by Spark Core.

