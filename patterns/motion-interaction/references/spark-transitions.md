# Translating motion values to Spark transitions

Spark owns the lifecycle; this pack only supplies values. Hook CSS transitions to the primitive's documented state classes — never invent lifecycle hooks.

| Part | Classes available |
|---|---|
| Overlay Content | `open`, `open-transition` (opening), `closing` (close in progress), `close-transition` |
| Backdrop | `open`, `open-transition`, `close-transition` — **no `closing`** |
| Positioned content | side classes + `{side}-in` / `{side}-out` variants |
| Toast content | `open`/`open-transition`/`closing`/`close-transition`, `swipe-out-{side}` |

Pattern (project styling on the Content part):

```css
/* closed state */        opacity: 0; translate: 0 8px;
/* .open */               opacity: 1; translate: 0 0;
/* .open-transition */    transition: opacity 200ms ease-out, translate 200ms ease-out;
/* .close-transition */   transition: opacity 150ms ease-in, translate 150ms ease-in;
```

- **Asymmetric timing** goes on `.closing` vs `.open-transition` (enter/exit budgets differ — see `duration-and-easing.md`).
- Use `onOpenTransitionEnd` / `onCloseTransitionEnd` only where the specific primitive documents them; exact event sets vary per component — verify in `references/primitives/<primitive>.md` of the Spark skill and in the installed package.
- Backdrop styles use their own class set; styling `.closing` on a backdrop does nothing.
- Durations/curves come from the design source first, this pack second, profile overrides last. Record the choice in the extraction sheet.
