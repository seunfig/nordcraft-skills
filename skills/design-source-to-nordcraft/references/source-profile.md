# Source Profiles

Fill one profile per design source before its first port. Dedicated adapter skills (where they exist) **are** the profile + method — this file holds the fallback profiles for sources without a dedicated skill yet.

## Template

- **Name / homepage / repo:**
- **Access:** MCP? registry JSON? docs MDX/markdown? GitHub source? token/CSS files? llms.txt?
- **Licence + tier policy:** (verified at pinned revision; free/open-source scope; notice obligations)
- **Version pin:** release/tag/commit + date:
- **Style system:** plain CSS / component CSS files / Tailwind utilities / CSS variables / CSS-in-JS — and where the real values live:
- **Token system:** global names, namespace adaptation for Nordcraft, theme mechanism (Light/Dark values vs class/ancestor), aliasing:
- **Variant system:** mechanism (tv()/cva/data-*/class modifiers/props) + unknown-value fallback:
- **Behaviour base:** Radix / React Aria / native / custom — Spark mapping outlook:
- **Motion system:** transitions/keyframes/WAAPI/spring lib + reduced-motion handling:
- **API naming conventions:** disabled-style (`disabled` vs `isDisabled`), loading, press/click events:
- **Library-internal variants to exclude:** (e.g. clean styles, older majors, Native/Pro editions):
- **Nordcraft naming:** component prefix (`affect-*`, `hero-*`, `arc-*`, …), token namespace (`--aui-*`, `--hui-*`, …):

## Example profile — affectUI Classic (adapter: `affectui-to-nordcraft` skill)

- Access: MCP (`search_components`, `list_components`, `get_component`, `get_source`), registry `affectui.com/r/<slug>.json`, llms.txt. Single-file TSX with injected CSS; React 19 `<style>` hoisting.
- Licence/tier: 75 free MIT items; rest Pro — free only, verified per item.
- Style system: plain CSS in-file; per-component internal vars (`--ui-*`) over global `--aui-*` with fallbacks; dark via ancestor `.dark`/`[data-theme]` in source → Nordcraft Light/Dark token values.
- Behaviour: native-first components; Radix-style overlays where present → Spark mapping per component.
- Motion: CSS transitions/keyframes + occasional WAAPI (width morph); reduced-motion branch always shipped.
- API: `variant/size/loading/icon/disabled/onClick`; loading keeps focus (`aria-busy`, no native `disabled`).
- Exclude: `-clean` slugs (classic strictly), Pro items.
- Nordcraft naming: `affect-<slug>`, tokens `--aui-*` (source names preserved).

## Example profile — HeroUI v3 web (adapter: `heroui-to-nordcraft` skill)

- Access: docs MDX (raw GitHub linked per page), Docs Agent API + MCP servers (read-only, no account for docs), source in `heroui-inc/heroui` (`packages/styles` CSS + React components), theme files.
- Licence/tier: Apache-2.0 core at pinned revision (notices preserved, modifications marked); Pro components/templates excluded.
- Style system: Tailwind v4 utilities + `tailwind-variants` (`tv()`) recipes + BEM component CSS files; shared utilities live in the styles package — resolve, don't copy class names.
- Behaviour base: React Aria → Spark Core/native mapping per observable contract (see adapter skill).
- Motion: CSS transitions in component CSS (per-component numbers; press scales vary by size; expanded-trigger suppression); reduced-motion via utilities.
- API: `isDisabled`, `isPending`, `isIconOnly`, `fullWidth`, `onPress` — preserved as-is.
- Exclude: NextUI-era, v2, Native, Pro.
- Nordcraft naming: `hero-<slug>`, tokens `--hui-*` (documented prefix map from generic `--accent` etc.).

## Example profile — Arc / UIArc (no dedicated adapter skill yet)

- Access: MCP (`search_components`, `list_components`, `get_component`, `get_install_command`, `get_skill`), registry `uiarc.dev/r/<slug>.json`, per-component `/markdown` pages, `llms.txt`.
- Licence/tier: verify per item (free core vs Pro) at extraction time; Pro excluded without authorisation.
- Style system: Tailwind utilities + semantic tokens (`--background`, `--surface`, `--foreground`, `--accent`, durations/easings: instant 80 / exit 120 / fast 140 / standard 180 / spring 240 / considered 280ms; easings standard cubic-bezier(.22,1,.36,1), enter (.16,1,.3,1), exit (.7,0,.84,0), in-out (.65,0,.35,1)) — map tokens into the project theme by role, preserve relationships.
- Behaviour base: Radix-based primitives → Spark Core mapping (Dialog/Dropdown/Select/Tabs/Switch/Toast/Tooltip…); motion-library springs → CSS transition approximations, documented.
- API: preserve Arc prop names per component from its docs; do not normalise to affectUI/HeroUI conventions.
- Nordcraft naming: `arc-<slug>`, tokens `--arc-*` (or project semantic names with a recorded mapping table).

## Adding a new source

1. Fill the template from the source's official docs/repo (pin + licence first).
2. Port ONE reference component through the generic pipeline; record every source-specific surprise as profile amendments here.
3. If the source will be used repeatedly, promote the profile + surprises into a dedicated adapter skill (`<source>-to-nordcraft`, same shape as `affectui-to-nordcraft`) and point this skill's adapter index at it.
