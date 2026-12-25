# Pilot component — Button first, ADR recorded

Button settles conventions everything inherits (root choice, styling surface, loading, press feedback). Test live before trusting either candidate; record the outcome as an ADR (`templates/architecture-decision.md`).

**Candidate roots:**
- **Spark-root:** `sc-button` as instance root (works inside any Spark trigger/close slot; styling must reach the inner button — verify host styling/customProperties actually apply).
- **Native root:** raw `<button>` (exact styling control; incompatible with Spark trigger slots unless a bridge wraps it).

**Decision questions:** trigger-slot compatibility needed? loading pattern (stay focusable with busy semantics where schema allows — check the installed `sc-button` attrs, don't assume); unknown variant fallbacks; press scale + expanded-trigger suppression; reduced-motion branch; icon slot behaviour.

**Procedure:** build the pilot per the approved branch (A: extraction sheet → payload → paste → copy-back diff; B: built-in component skill → edit → validate → reread). Verify L1–L3 minimum, L4/L5 items listed with evidence needs. The editor-saved result becomes **golden example #1** — most later components copy its conventions, so a sloppy pilot compounds. If neither root works cleanly, stop and record the tradeoff as an ADR open item rather than forcing one.

Only after the pilot passes its gate does fan-out begin (next simplest family, then overlays).
