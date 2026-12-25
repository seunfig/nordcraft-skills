---
name: heroui
description: >-
  Port FREE, open-source HeroUI v3 (web) components into Nordcraft from official version-pinned
  sources: HeroUI docs/MDX, the heroui-inc/heroui GitHub repo (React implementation +
  packages/styles CSS + theme definitions), and HeroUI MCP/agent APIs. Use when extracting
  HeroUI props/variants/CSS/motion/theme tokens, resolving Tailwind utilities and React Aria
  behaviour to native CSS + Spark Core, or building hero-* components. HeroUI v3 web ONLY —
  never NextUI-era, v2, Native, or Pro resources. Licence is Apache-2.0 for the core repo
  (verify per pinned revision); preserve notices and mark modifications. Never port from the
  React component alone — the CSS/styling package is half the recipe.
status: candidate
workflows: [A, B]
kind: adapter
authority: design-source-adapter
compatibility: {heroui: "v3 web; pin release per extraction (v3.2.9 studied)"}
---

# HeroUI to Nordcraft (v3 web, open-source core)

Rebuild HeroUI's layers natively in Nordcraft: `--hui-*` theme tokens (from HeroUI theme definitions), behaviour via Spark Core or native HTML (React Aria contracts observed, not assumed), and components styled from HeroUI's CSS recipes. **Independent design language**: HeroUI assets (`hero-*`, `--hui-*`) never merge visually or API-wise with affectUI (`affect-*`, `--aui-*`) assets — shared infrastructure (governance, registry, QA), separate design decisions.

Companions in this environment: `nordcraft` (paste grammar), `spark-core-nordcraft` (primitive behaviour), `nordcraft-governance` (layers/tokens/versioning), `nordcraft-registry` (manifests/L1–L5). This skill owns HeroUI-specific extraction and mapping only.

## Identity, version pinning, licensing (before anything else)

- **Target:** HeroUI **v3 web** architecture only. Never mix NextUI-era implementations, v2 APIs/styles, HeroUI Native, or HeroUI Pro resources — older tutorials/APIs remain widely indexed and will poison extractions.
- **Pin every extraction:** library, platform (web), major version (v3), package version, commit SHA or release tag, docs version, styling-package version matched to the component, behaviour dependency (React Aria version where relevant), licence verified at that revision. Record in the extraction sheet; a recipe without a pin is not evidence.
- **Licence (verified at `main`): Apache License 2.0** for the core repository (`heroui-inc/heroui` LICENSE). Apache-2.0 permits adaptation/redistribution subject to: distributing the licence, preserving copyright/attribution and NOTICE requirements, marking modified files, respecting trademark limits. The registry must carry licence text + notices for adapted assets (see `nordcraft-registry`). Pro components/templates/Figma assets/external icons are **not** covered by the core licence — excluded unless separately authorised; verify tier/licence per item.
- **Free-tier rule (generalised):** only resources whose licence is verified approved-open-source *for that source* — affectUI: verified free MIT items; HeroUI: verified Apache-2.0 core at the pinned revision; Arc: verify per source. When in doubt, stop and report.

## Source precedence and required inputs

Per component, collect and label gaps explicitly:

1. **Docs/MDX page** — public API, examples, defaults (via heroui.com docs or raw MDX on GitHub; agent API/MCP for discovery).
2. **React implementation** — props, composition (compound parts/slots), React Aria behaviour, render-prop values.
3. **Component CSS** (`packages/styles/components/<name>.css`) — sizes, variants, states, motion, internal variables. **Half the recipe lives here.**
4. **Shared styling sources** — base/utilities (`status-focused`, `status-disabled`, `status-pending`, focus-ring utilities), theme definitions (semantic token values light/dark), Tailwind configuration/default scales, spacing/breakpoint definitions.
5. **Behaviour contract** — React Aria semantics (press vs click, pending vs disabled, focus-visible detection, collection/selection, form integration, i18n/RTL) recorded from source/docs, then mapped — never assumed.

**Critical rule:** never port from the React implementation alone. Dimensions, state styling, shared status utilities, responsive sizes, colour mixing, focus rings, motion, theme inheritance, and component-level CSS variables live in the styles package. A HeroUI extraction is complete only when React + CSS + theme sources agree.

## Token architecture (HeroUI namespace adaptation)

HeroUI's generic global names (`--accent`, `--default`, `--danger`, `--ease-smooth`…) collide with project-level variables when distributed portably. Prefix with a documented mapping — relationships preserved, names adapted:

HeroUI `--accent` → **`--hui-accent`** · `--accent-hover` → `--hui-accent-hover` · `--accent-foreground` → `--hui-accent-foreground` · `--accent-soft-foreground` → `--hui-accent-soft-foreground` · `--default` → `--hui-default` · `--default-hover` → `--hui-default-hover` · `--danger` / `--danger-hover` / `--danger-foreground` / `--danger-soft`(+hover/foreground) → `--hui-danger*` · `--ease-smooth` → `--hui-ease-smooth` · `--ease-out` → `--hui-ease-out` · `--cursor-interactive` → `--hui-cursor-interactive`

Tiering (per governance skill): Tier-1 foundations (palette, type, spacing, radii, elevations, durations/easings) → Tier-2 semantic `--hui-*` roles above → Tier-3 component internals (e.g. Button `--button-bg/-hover/-pressed/-fg`). Extract complete theme values/aliases from upstream theme files before finalising; record the upstream→Nordcraft name map in the asset's manifest/extraction sheet. Light/Dark values come from HeroUI's own theme definitions, contrast-checked per role pair (4.5:1 text, 3:1 large/non-text/focus/thumb-track).

## Utility resolution (Tailwind → native CSS)

HeroUI component CSS is written with Tailwind utilities (`@apply`, `tv()` variant recipes in React). Resolution is part of extraction, recorded in a utility-resolution table:

- Spacing utilities (`h-9`, `md:h-8`, `px-4`, `gap-2`…) → px values using the upstream spacing scale/config — **verify the scale in source**; quarter-rem conversions (h-9 = 36px) are provisional until the config is read.
- Breakpoint/responsive utilities (`md:`, `sm:`) → Nordcraft `mediaQuery` variants with verified breakpoint definitions; hover-capability (`@media (hover: hover)`) → verified patterns only (see `nordcraft` skill media-query cautions).
- Shared utilities (`status-focused/disabled/pending`, `motion-reduce:`) → resolve to their definitions in the styles package and reproduce as Nordcraft variants/styles; note source ordering traps (e.g. `motion-reduce` must override transition — in Nordcraft, reduced-motion variant carries `transition: none`/1ms).
- Arbitrary values/var() recipes in examples (`[--gradient-border:...]`) → resolve to concrete styles or `customProperties`; do not carry Tailwind syntax into Nordcraft styles.

## React Aria → Spark Core / native mapping

Compare **observable behaviour**, never translate mechanically. Candidate mapping (verify per component from source + Spark docs):

| HeroUI candidate | Nordcraft candidate | Class |
|---|---|---|
| Button / Button Group | Native or Spark `sc-button` root (test Spark-root first, per demo evidence; document host-styling limits) | A/C |
| Avatar, Card, Chip, Spinner, Skeleton | Native compositions (Avatar may use `sc-avatar-*`) | C (A for Avatar) |
| Text Field / Text Area / Date Field | Native input compositions (no Spark text-field primitive) | C |
| Checkbox, Switch, Radio Group, Toggle Button/Group, Slider | Spark equivalents | A/B |
| Select, Tabs, Accordion, Tooltip, Popover, Dropdown/Menu, Modal/Dialog, Toast, ProgressBar/Meter | Spark equivalents | B (Progress A/C) |
| Calendar/Date Picker/Time/Color fields | Custom composition investigation | B/D |
| Table/DataGrid | Custom data component investigation | C/D |

Differences to investigate and record per component: press vs click events, pointer vs keyboard, pending vs disabled, focus-visible detection, selection keys vs values, collection state, form integration, grouped inheritance, overlay positioning, focus restoration, touch, i18n/RTL. Where Spark meets the verified contract, use it and say so; where it doesn't, document the gap — never claim full React Aria parity.

## Public API rule (source wins over house style)

Preserve the verified HeroUI API exactly — including `is*` names: Button is `isDisabled`, `isPending`, `isIconOnly`, `fullWidth`, `onPress` (not affectUI's `disabled`/`loading`/`onClick`). Different sources legitimately produce different public APIs (`affect-button` vs `hero-button`); never normalise one library's names onto another. Inside Nordcraft, map HeroUI props → attributes with those names, defaults from source, unknown enum values falling back per source behaviour.

## Workflow

1. **Pin & verify** — version/commit, licence at that revision, free/OSS status per item. Stop on Pro/commercial items.
2. **Extract** — complete `references/extraction-sheet.md`: React recipe + CSS recipe + theme recipe + behaviour contract, utility-resolution table, token map (upstream → `--hui-*`), motion numbers.
3. **Map** — native vs Spark decision, controlled pair, anatomy/slots/context, dropped behaviours with reasons. Read `references/react-aria-to-spark.md` for the mapping checklist.
4. **Generate** — via `nordcraft` (paste grammar) + `spark-core-nordcraft` (anatomy). Tokens first, dependencies in order. Responsive sizes become mediaQuery variants; press transforms skip expanded overlay triggers (`:not([aria-expanded="true"])` pattern — Spark triggers carry `trigger-open`/aria-expanded state, verify live).
5. **Validate** — L1–L5 per `nordcraft-registry`; golden loop (editor-saved copy-back diff). Record approximations (e.g. spring→cubic-bezier) as approximations.

## Scope and port order

H00 pin/licence/inventory → H01 theme+utilities audit → H02 token map + Light/Dark → H03 React-Aria→Spark mapping table → H04 Button + Button Group reference (variants, responsive sizing, press/pending, expanded-trigger rule) → H05 Card/Chip/Avatar/Spinner/Skeleton → H06 input/form family → H07 selection → H08 navigation/overlays → H09 data/feedback → H10 complex (calendar/table/color — investigate) → original `hero-block-*` compositions last. Classify every port A/B/C/D before generating.

## References

- `references/extraction-sheet.md` — per-component extraction record (version pin, licence proof, utility resolution, token map).
- `references/verified-patterns.md` — source-verified HeroUI Button anatomy/motion/tokens and general extraction lessons.
- `references/react-aria-to-spark.md` — behaviour-mapping checklist and known investigation areas.
