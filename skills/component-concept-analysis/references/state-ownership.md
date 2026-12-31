# State ownership — reconciled guidance

Applies to every component, adapter, template, and example in this repository. It replaces absolute statements such as "wrappers never own state", "every component owns its state", or "always sync attributes in lifecycle". This is a decision model, not a universal rule.

**Core rule:** every committed value has exactly one writer at any time. Ownership is chosen per value and recorded in the extraction sheet (owner, reset, mode changes). Presentation, derived, and transient interaction state may have different owners from the committed value.

## 1. Owner models and when each fits

| Model | What owns the committed value | Choose when | Avoid when |
|---|---|---|---|
| **Parent-controlled** | The parent supplies the value (`value`, `open`, `checked`, …) and receives proposed changes. The component renders the input and emits events only. | The value must be shared, validated, persisted, or coordinated outside the component (forms, wizards, server state, sibling sync) | The parent cannot reasonably hold it, or every keystroke would require parent round-trips with no benefit |
| **Component-owned (uncontrolled)** | One primitive or one wrapper owns the value. Public API exposes a default/initial input, not a continuous value. | Self-contained behaviour with a sensible initial state; callers do not need to observe/override each update | Callers need to reject or externally override updates; multiple parts need the same value unless a compound owner is used |
| **Compound shared** | One root/provider (or the underlying primitive's documented root) owns the value; descendants read it via context/attributes/slots and report proposed changes upward. | Multi-part or compound components (slider with handles, accordion, tabs, field with label/input/description) | Independent sibling instances that must not share state; a single leaf with no coordination need |
| **Derived** | No stored owner — a formula computes the value from owned inputs/props | Any value fully determined by other state (percentage, formatted label, active band, fill geometry, disabled state) | The value can diverge from its inputs (then it is committed state that needs an owner) |
| **Temporary interaction** | The component locally (focus ring, hover/pressed preview, pointer position, drag-in-progress frame, animation progress) | Short-lived visual/interaction detail that does not change business data | The temporary value must affect other parts or survive interaction, or it is the component's actual committed value |

**Shared state outside a compound:** lift the value to the nearest common parent (or a provider with an explicit contract). Do not duplicate it in two siblings. If sharing requires a context contract, expose only what consumers need and keep keys semantic and stable.

## 2. Mode rules

- **Uncontrolled / component-owned:** the initial/default input is read for initialisation only (document the timing). It is **not** a continuous reset signal. If a wrapper owns the value, it controls the primitive's value or gives the primitive its default once — never both. Reset is only via a documented API or remounting. Persisted state survives unrelated re-renders.
- **Controlled / parent-owned:** render the parent's input directly as the source of truth. Emit a proposed change; if the parent rejects it, the displayed value must keep following the parent. Never mechanically mirror the controlled prop into local state via load/attribute-change hooks. External updates flow by the parent changing its prop. Reset is the parent setting a new value. Initial/default props must not override parent input.
- **Supporting both:** use only the documented per-primitive pair (`value`/`default-value`, `open`/`default-open`, …) and make the mode detection explicit and stable. Document what happens if the mode changes at runtime; a mode change must not duplicate state or silently discard the current value.
- **Compound:** the root is the single owner; children receive `modelValue`-style input through the documented context, slots, or attributes and emit proposals to the owner. Children keep no committed shadow copy. If a child needs a local draft for transient interaction, it is temporary state with defined commit/cancel behaviour.
- **Wrapper-owned state is legitimate when the wrapper is the documented owner** — for example a self-contained field context that exposes value and identity to label/input/description parts. It is not "the one exception"; it is one instance of the component-owned model. It becomes wrong only when a controlled prop and a local variable both claim the committed value.
- **Form participation:** a named control contributes its current value when enabled (or no entry when disabled/excluded, per the platform contract). The form value is the same committed value above, not a second state. Verify actual form entries rather than assuming native-like behaviour.

## 3. Events: change versus commit

- **Change** reports every proposed edit as it happens (typing, dragging, incrementing). **Commit** reports a settled value (release, blur, confirmed step, selection finished). Use both only when the source/contract requires both, and name them per the public API contract.
- Events carry the proposed value plus any documented payload; never invent payload keys. Change events never mutate the owner directly — the owner applies or rejects them.
- Internal workflow names are not public contracts; exposed events/attributes/formulas/workflows are. Emit on both Workflow A and B implementations consistently.
- **Disabled:** a disabled component still renders the owner's value but emits no change/commit events, accepts no keyboard/pointer/touch edit, and is removed from focus/activation per its contract. Disabled is an attribute, not an ownership mode.

## 4. Reset, external updates, and multi-value

- **Reset:** controlled → parent changes the value; uncontrolled → documented reset API or remount. A "reset on prop change" must be documented; never treat a new initial prop as an implicit reset in uncontrolled mode.
- **External value update:** controlled → prop update immediately renders; uncontrolled → only through a documented programmatic API or remount. Do not silently overwrite local edits from unrelated rerenders.
- **Multi-value (ranges, arrays):** the owner holds the whole array/object; normalise/order per contract once at the boundary; emit one complete committed value. Treat inputs as immutable — do not mutate caller arrays/objects. Precision/rounding rules belong to the shared normalisation, not to individual child parts.
- **Derived state:** compute in formulas (format, percentage, band, bounds, disabled). Do not store a variable that can drift from its inputs; recompute instead.

## 5. Contradictions reconciled in this repository

| Earlier wording | Issue | Reconciled guidance |
|---|---|---|
| "Wrappers own state only when the public API is controlled" (`nordcraft-governance/references/boundaries-lifecycle.md`) | Backwards: in controlled mode the parent owns the committed value; wrappers render parent input | Parent owns committed value when controlled; component/primitive owns it when uncontrolled; wrapper may own temporary/derived state with a recorded rationale |
| "Never mirror controlled values into local state" vs "sync `Attributes.*` to variables in onLoad/onAttributeChange" (`nordcraft-native/references/guardrails.md`) | Blanket sync double-controls controlled props | Sync only for a wrapper-owned uncontrolled value/UI state; never for parent-controlled props (shape to the owner model) |
| "Never double-control" vs "either pass through or own the state — not both" (`spark-core-nordcraft/references/controlled-state.md`) | Ambiguous for wrappers that also have presentation state | Decide the owner per value: pass controlled attrs through **or** make the wrapper the owner (controlling the primitive or starting it uncontrolled) — never re-sync a controlled prop into a second copy. See §2 |
| "Field pattern is the one justified exception" (`nordcraft-component-composition/SKILL.md`) | Over-absolute; other compound wrappers legitimately own shared state | Any documented wrapper-owned compound state is valid under the same rules; child parts subscribe/emit and stay null-safe standalone |
| "No wrapper state when primitive owns it" | Correct only for the *committed* value | Wrapper-local temporary/derived state remains allowed; committed value stays with the primitive |
| "Wrappers that own internal state sync from attributes in onLoad/onAttributeChange" (`examples/rubies/spark-wrapper-conventions.md`, project archive) | Legitimate only when the wrapper is the documented owner; not a general wrapper duty | Wrapper-owned state uses one wrapper value; controlled wrappers pass the parent's prop through without mirroring |

## 6. Verification checks

Test controlled and uncontrolled separately: controlled parent rejects then accepts a proposal; external prop update renders immediately; uncontrolled retains edits across rerender and ignores non-initial prop changes; default input applies only at initialisation; reset behaves as documented; disabled emits nothing; change/commit order and payloads are observed; compound children share one owner; range arrays stay ordered and immutable; no two writers or circular event loops. Runtime claims require runtime evidence; static inspection proves only structure.
