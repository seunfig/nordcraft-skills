---
name: nordcraft-design-system-governance
description: >-
  Govern a Nordcraft-native design system over time: seven-layer architecture, three-tier token
  architecture (foundation/semantic/component), canonical Light/Dark theme contract, naming
  conventions, public-vs-internal boundaries, API consistency, asset lifecycle statuses, semver
  versioning/deprecation for paste-distributed assets, and decision records. Use whenever starting
  or structuring a Nordcraft design system (e.g. affectUI/Arc-derived), deciding token ownership,
  naming components/tokens, planning batches/releases, or resolving architecture/versioning
  questions. Distinct from the generic `design-system-governance` skill (org/process) — this skill
  is the Nordcraft implementation governance layer. Paste grammar lives in `nordcraft`, behaviour
  contracts in `spark-core-nordcraft`, source ports in `affectui-to-nordcraft`.
---

# Nordcraft Design System Governance

This skill governs *structure and evolution* of a Nordcraft design system. It does not replace the implementation skills: `nordcraft` (paste grammar), `spark-core-nordcraft` (primitive behaviour), `affectui-to-nordcraft` (source ports), or `nordcraft-registry` (packaging/releases/verification levels). For org/process questions (ownership models, contribution by teams) the generic `design-system-governance` skill is an *external, optional* reference — it is not part of this repository's skill set and nothing here depends on it.

## The three methodologies (keep them separate)

- **Design methodology** — what we build and how it should look/feel (source library intent: affectUI classic, Arc, or original).
- **Implementation methodology** — how it is built (native editor authoring and/or paste-JSON generation; Spark Core where behaviour warrants).
- **Distribution methodology** — how verified assets travel (editor-saved clipboard exports + manifests in a registry repo; see `nordcraft-registry`).

Conflating these is how systems rot: a paste format is a *distribution* choice, not an authoring mandate; the editor is the *authoring/verification* surface; skills are the *knowledge* layer.

## Seven-layer architecture

Build bottom-up, validate top-down. Each layer depends only on layers below it.

1. **Foundations** — colour palette, typography, spacing, radius, elevation, iconography, motion tokens (raw values).
2. **Semantic tokens** — backgrounds, surfaces, foregrounds, borders, interactive/feedback states, focus (meanings, aliased to foundations).
3. **Behaviour primitives** — native HTML where affectUI/source is native; Spark Core where overlay/focus/keyboard/selection behaviour warrants; shared actions/formulas.
4. **UI components** — actions, inputs, selection, navigation, overlays, feedback, data display. Public API = source library's prop names.
5. **Composites** — form compositions, interactive cards, search patterns, AI interfaces, product patterns.
6. **Blocks** — auth, settings, dashboards, app navigation, AI workspaces. A block must never redefine a button or a global colour.
7. **Documentation & playground** — foundations galleries, component catalogue with *live production components* (no duplicate demo implementations), states playground, accessibility notes. Built from the first release, grown per family.

## Token architecture (three tiers)

- **Tier 1 — Foundation tokens:** raw reusable values extracted from source (palette, font families/sizes/weights/line-heights, spacing scale, radii, elevations/shadows, control sizes, durations, easings, z-layers). Extract from actual source across several components before finalising scales — do not impose a generic 4/8px system over source values.
- **Tier 2 — Semantic tokens:** role names (`--aui-background`, `--aui-surface`, `--aui-ink`, `--aui-border`, `--aui-danger`, `--aui-focus`, …). **Preserve source token names where the source library defines them** (affectUI: `--aui-*` globals); additions are documented extensions, never silent renames. Aliases stay aliases (`var(--…)`) — one source of truth per value.
- **Tier 3 — Component tokens:** internal per-component variables (source `--ui-*` recipes, heights/padding/icon sizes/gradients/press transforms) scoped to the component via `customProperties`/variant styles. Promote to Tier 2 only when genuinely shared.

**Canonical theme contract (for distributed assets):** theme names `Light` and `Dark` (exact strings — token `values` keys match by exact name), namespace by design language (`--aui-*` for affectUI-derived), default appearance Light, system preference supported where the host allows. Projects with different theme names (Day/Night, brand variants) need a mapping guide — never assume their structure matches. Font-family tokens require the font to actually be loaded in the project, or they silently fall back.

**Contrast floors:** normal text 4.5:1 · large text 3:1 · control boundaries 3:1 · meaningful icons 3:1 · focus indicators 3:1 · switch thumb/track 3:1 · disabled states checked for readability (not exempt). Measure per role pair (border/page ≠ thumb/track ≠ text/tint); deliberate deviations (e.g. darkened danger fill for white foreground) are recorded with ratios.

## Naming conventions

| Thing | Convention | Example |
|---|---|---|
| Public components | `<source>-<slug>` (affectUI → `affect-*`) | `affect-button` |
| Component parts | `<source>-<component>-<part>` | `affect-dialog-header` |
| Internal helpers | `<source>-internal-*` | `affect-internal-spinner` |
| Original compositions | `pattern-*` | `pattern-search-field` |
| Original blocks | `block-*`; verified free source blocks may keep identity via `<source>-block-*` | `block-profile-settings` |
| Documentation components / pages | `docs-*` / `Docs*` | `docs-component-preview`, `DocsFoundations` |
| Theme variables | source namespace | `--aui-surface` |

Attribute naming: preserve the source library's actual prop names (`variant`, `size`, `loading`, `disabled`, `open`, `value`) — never invent `is*`/`show*` variants. If a legacy component already shipped a different convention, record it as a documented deviation with a migration path; do not silently propagate both.

## Boundaries and API consistency

- **Public vs internal:** consumers use public components (`affect-dialog`); Spark internals (`sc-*`, `_sc-*`) and internal helpers are never consumer-facing API. Wrapper complexity (context providers, controlled-sync) stays inside Tier-4 components.
- **Native vs Spark is an architecture decision,** recorded per component in its extraction sheet (see `affectui-to-nordcraft`): Spark where its behaviour contracts serve the source API; native where the source is native and exact styling matters. Never expose Spark implementation details through a public API unless composition genuinely requires it.
- **Composition over configuration by default:** slots for variable content, attributes for states/variants. Don't grow attribute surfaces to imitate React prop drilling.
- **State ownership:** the primitive owns its state when uncontrolled; wrappers own state only when the public API is controlled. Never double-control (bind controlled props **or** mirror into wrapper variables — see `spark-core-nordcraft` wrapper warning). *Documented exception:* a self-managed uncontrolled wrapper may own internal state (its own variables, no controlled binding passed to the primitive) when the public API is deliberately uncontrolled — record the exception in the asset's extraction sheet.

## Asset lifecycle statuses

Every resource progresses explicitly; never collapse states into "done":

`Discovered → Free-verified → Source-extracted → Architecture-approved → Tokens-mapped → Implemented → Validated → Visually-verified → Documented → Released`

`Applied` requires user confirmation or editor-export proof. Superseded drafts are marked `do-not-paste` so they never return. Pro/licensed-out items exit at identification.

## Versioning, deprecation, breaking changes (paste-distributed assets)

Semantic versioning per asset, recorded in its manifest + changelog (see `nordcraft-registry`):

| Change | Bump |
|---|---|
| Bug fix (focus styling, contrast correction), docs fix | Patch |
| Improved reduced-motion behaviour (non-breaking) | Patch |
| New optional variant/attribute/component | Minor |
| Renamed attribute, changed event payload, removed slot/component, incompatible new dependency | Major |

Rules: every release ships changelog + migration notes + token-change list; breaking changes are marked `BREAKING:` with a migration path (rename map / replacement component); deprecated items stay functional for at least one minor cycle before removal; **never assume re-pasting over a customised installed component is a safe upgrade** — the editor's overwrite behaviour must be tested per asset class before promising in-place upgrades.

## Decision records

Record decisions, not just outcomes: architecture choices (native vs Spark, split vs self-contained), token deviations with measured contrast, naming exceptions, dropped behaviours. A decision without its reason will be re-litigated or silently reversed. Keep records with the asset (extraction sheet / registry verification file), not in chat history.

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
