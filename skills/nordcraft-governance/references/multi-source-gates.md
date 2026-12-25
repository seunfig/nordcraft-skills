> Extracted verbatim from `skills/nordcraft-design-system-governance/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

## Multi-source rule (independent design languages, shared infrastructure)

A system may host several design languages (affectUI, HeroUI, Arc, original) under one governance/registry, but their visual systems and public APIs stay independent: **never** one universal component with a language-switching attribute, and never merge palettes/token systems across languages. Shared: engineering infrastructure (paste grammar, Spark behaviour, QA levels, registry format, golden loop). Per-source: token namespace (`--aui-*`, `--hui-*`, `--arc-*`), component prefixes (`affect-*`, `hero-*`), prop names (affectUI `disabled` vs HeroUI `isDisabled` are both correct — preserve the source's verified API), motion personality, and licence policy:

| Source | Permitted policy |
|---|---|
| affectUI Classic | Verified free MIT items only |
| HeroUI v3 core | Verified Apache-2.0 open-source resources at the pinned revision (notices preserved, modifications marked) |
| Arc | Verify licence per source/item |
| Original | Project-owned assets |
| Pro/commercial (any source) | Excluded unless separately authorised |

Each asset's manifest records its source, licence evidence, and namespace mapping (see `nordcraft-registry`).

## Gates (never ship)

- A component referencing tokens/components/packages that are not yet declared (tokens-before-components).
- A public API that leaks primitive internals or undocumented event payloads as settled fact.
- Visual parity claimed without L5 verification (see `nordcraft-registry` validation levels).
- A breaking change without migration notes and a major-version bump.
- Classic/clean (or source-library) style mixing inside one system.
- Hardcoded colours/spacing in components where a semantic token exists.
