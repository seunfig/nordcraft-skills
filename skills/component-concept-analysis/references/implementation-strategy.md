# Nordcraft implementation strategy — reconciled guidance

The method is **framework-independent**: decide what the component must do, then choose the smallest Nordcraft mechanism that genuinely provides it. The reference framework's implementation is evidence, never a blueprint. Verify platform claims with `skills/nordcraft-docs/SKILL.md`; verify Spark behaviour with `skills/spark-core-nordcraft/SKILL.md`. Installed package/project evidence outranks summaries.

## 1. Decision ladder

1. **Pin the contract** from `skills/component-concept-analysis/SKILL.md` and the extraction sheet: semantics, behaviour, state owner, accessibility, motion, visual/token needs, constraints.
2. **Reuse → configure → compose → sibling.** Prefer extending or configuring an existing contract; compose released parts for new combinations; create a sibling only for incompatible semantics/interaction/public contract.
3. **Start native.** If semantic HTML, CSS, theme tokens, attributes, events, variables, formulas, workflows, slots, context, and child components satisfy the required behaviour — including accessibility — stop there. Do not load or wrap Spark for decoration, layout, or ordinary buttons.
4. **Evaluate Spark** when the required behaviour is an interaction contract Spark already implements (overlays with focus trap/portal/scroll lock, menus, selection groups, disclosure, toast, tooltips, sliders, roving focus). Inspect installed public parts first; installed capability can differ from the v1.5.0 reference and package builds are not semver-guaranteed.
5. **Compose or extend** using existing primitives/parts, slots, and context. Avoid duplicated implementations of the same interaction.
6. **Custom logic only with a recorded justification** (see §4). If the platform or installed package lacks the capability, state the gap; classify `custom` or `deferred`; never invent APIs, attributes, syntax, or payload keys.
7. **Record the classification** `native / spark / spark-composite / custom / deferred` per responsibility; record dependencies in install order (tokens → provider → primitives → compounds → compositions).

## 2. Mechanism responsibilities

| Mechanism | Use for | Avoid / constraints |
|---|---|---|
| **Native Nordcraft capabilities** | Layout, styling, simple state, conditional rendering, repeated content, ordinary controls | Do not rebuild complex accessible widgets from scratch without evaluating a primitive |
| **Semantic HTML** | Real buttons, inputs, labels, headings, lists, landmarks, native form behaviour | Do not put click handlers on generic containers where a native element carries semantics; do not override native meaning with ARIA |
| **CSS** | Visual recipe, layout, state styling, transitions, responsive rules | Follow platform guardrails (no descendant selectors; custom properties for dynamic values); no JS for what CSS does |
| **Theme tokens** | All colour/type/space/motion values from the approved profile | No hardcoded palette; aliases stay aliases; check per-theme contrast pairs |
| **Component attributes** | Public inputs, variants, sizes, required/optional state, disabled, accessible names | Type and default every public attribute; omitted attributes arrive as `null` — guard them; never add DOM attributes to a primitive's prop schema |
| **Component events** | Outward communication; change and commit proposals | Payloads must be documented or observed; never guess payload keys; parent applies/rejects proposals |
| **Variables** | Component-owned committed values and identity values | One writer per committed value; no mirrored controlled props; initialise identity once |
| **Formulas** | Pure derived values: normalisation, geometry, formatting, bounds, band selection, percentages | No side effects; prefer derived formulas over stored duplicates; `apply` references must resolve |
| **Workflows** | Event handling, state updates, actions, reset/teardown | Keep one responsibility per workflow; workflows update the owner only; clean up listeners/observers they start |
| **Exposed capabilities** | Context formulas/workflows that descendants consume (compound roots/providers) | Expose the minimum contract; semantic stable keys; descendants must tolerate standalone use |
| **Context** | Root → descendant communication in compound components when slots/props would be fragile | Provider must expose and consumer must subscribe; keys not names; no hidden global state; avoid context for simple leaf props |
| **Slots** | Variable content, composition, custom labels/parts, fallback content | Slot names are public contracts; consumers target them by exact slot property; provide a safe fallback |
| **Reusable child components** | Repeated anatomy/behaviour or independently reusable parts | Respect public/internal boundary; do not expose primitive internals in the public API unless composition genuinely requires it |
| **Spark Core primitives** | Accessible interaction contracts already implemented by Spark | Not mandatory; do not force where native suffices; wrappers must not add state when the primitive owns the committed value unless documented |
| **Custom JavaScript formulas** | Pure computation missing from the formula library that cannot be expressed with formulas (e.g. complex parsing/maths) | Not because "the reference was written in JS"; deterministic, side-effect free, testable; record justification |
| **Custom JavaScript actions** | Browser/platform APIs or observers/listeners not available as built-ins (DOM measurement, intersection/resize observers, external widgets) | Side effects require explicit justification, cleanup/teardown, reduced-motion handling, and regression evidence; prefer built-in actions first |

## 3. Reconciling existing repository statements

- **Composition recipes are examples, not defaults.** `skills/nordcraft-component-composition/SKILL.md` and files under `examples/` describe proven wrapper chains for projects whose profile selects that convention. A "Spark-root default" inside a recipe applies only inside that convention; native-root remains correct when the concept is classified native. Read the intent and rebuild on the approved classification.
- **"Never re-implement keyboard behaviour"** means evaluate and use the installed Spark primitive first; a custom implementation is defensible only after inspection shows no suitable primitive/part and the gap plus keyboard/focus test cases are recorded.
- **Spark reference vs installed package:** reference docs describe intended behaviour; installed parts decide what exists. A mismatch triggers investigation or an explicit compatibility decision — never invention.
- **No JavaScript by default:** custom code carries a maintenance and validation cost. Document *why* a built-in or primitive cannot satisfy the requirement; record teardown and evidence.
- **Design-system neutrality:** mechanism choices above do not encode any token namespace, prefix, wrapper naming, or theme name. Those come from the approved profile.

## 4. Custom-logic justification record

Before adding a JS formula/action, write in the extraction sheet or ADR:

1. Required behaviour and why built-in formulas/actions and native/Spark mechanisms cannot satisfy it.
2. Mechanism chosen (formula vs action), inputs/outputs, purity/side-effect profile.
3. Lifecycle: when it starts, updates, and is torn down; observer/listener cleanup; reduced-motion branch.
4. Test cases and evidence path (static, runtime, teardown). If unverified, mark it open.

If any answer is unknown, classify the responsibility `deferred` and return to the gate instead of guessing platform capability.
