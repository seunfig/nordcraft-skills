---
name: design-source-to-nordcraft
description: >-
  Source-agnostic methodology for porting ANY design system (affectUI, HeroUI, Arc/UIArc,
  shadcn/Radix libraries, MUI, custom CSS/token systems, Figma-derived tokens) into Nordcraft:
  detect the source, build a version-pinned source profile (licence, tokens, API conventions,
  style system, behaviour base), then run the invariant extract→map→generate→validate pipeline
  using the `nordcraft` and `spark-core-nordcraft` skills. Use whenever the source is new,
  unnamed, or not affectUI/HeroUI — or when asked to support a new design source. Dedicated
  adapter skills, when they exist, outrank this skill for their library: affectUI →
  `affectui-to-nordcraft`, HeroUI → `heroui-to-nordcraft`.
status: candidate
workflows: [A, B]
---

# Design Source → Nordcraft (source-agnostic methodology)

One invariant pipeline for every design source; per-library quirks live in that source's **profile** (and, when a library is used repeatedly, promoted into a dedicated adapter skill). Never hardcode one library's token names, prop names, spacing scale, motion values, licence, or slug/style conventions into another library's port.

## Step 0 — Identify and profile the source (before any component)

Complete `references/source-profile.md` for the source. Minimum profile:

| Field | Why it matters |
|---|---|
| Name, homepage, repo, docs URL | Intake paths |
| Distribution access | MCP server? shadcn-style registry JSON? npm/GitHub source? docs MDX/markdown? llms.txt? CSS/token files? |
| Licence + tier policy | What may be adapted/redistributed (MIT / Apache-2.0 / per-item free vs Pro) — verify at the pinned revision, preserve notices |
| Version pin | Release tag/commit + date. No pin, no generation |
| Style system | Plain injected CSS · component CSS files · Tailwind utilities · CSS variables · CSS-in-JS — determines the resolution work in Step 3 |
| Token system | Global token names + namespace, theme mechanism (light/dark values, class/ancestor switch, theme files), aliasing |
| Variant system | `tv()` recipes, cva, data-attributes, class modifiers, prop enums — and unknown-value fallback behaviour |
| Behaviour base | Radix / React Aria / native HTML / custom — determines the Spark/native mapping work in Step 4 |
| Motion system | CSS transitions/keyframes, WAAPI, spring libraries, motion tokens — and whether/how reduced motion is handled |
| API naming conventions | e.g. `disabled` (affectUI) vs `isDisabled`/`isPending`/`onPress` (HeroUI) — preserved per source, never normalised across sources |
| Style variants of the library itself | e.g. affectUI classic vs clean, HeroUI v3 vs v2/NextUI — pick ONE per project, record it, exclude the rest |

**Adapter rule:** if a dedicated skill exists for this source (`affectui-to-nordcraft`, `heroui-to-nordcraft`), load it — it outranks this generic skill for that library's facts. If none exists and the source will be used repeatedly, draft the profile first, port one reference component through the pipeline below, then propose extracting the profile into a dedicated adapter skill (same shape as the existing two).

## The invariant pipeline (every source, every component)

1. **Discover** — find the item via the source's index (MCP `search`/`list`, registry index, llms.txt, docs sidebar). Record slug/id exactly as the source spells it.
2. **Verify** — tier/licence at the pinned revision (free/open-source only unless separately authorised); style variant in scope; version pin recorded.
3. **Extract the full recipe** — never from one file alone when the source splits concerns. Recipe = public API (props/variants/sizes/events/defaults) + DOM/composition + **resolved styling** (every utility/class/variable resolved to concrete values: px, colors, fonts, using the source's own config/theme files as evidence) + state selectors + motion numbers + keyboard/ARIA contract + responsive + reduced-motion. Template: `templates/extraction-sheet.md` in the skills repo, or the source skill's reference copy.
4. **Resolve utilities and tokens** — Tailwind utilities → px via the source's actual spacing/breakpoint config (verify, don't assume quarter-rem); CSS variables → token map (source name → project namespace, documented); shared utilities (`status-*`, mixins) → expanded definitions. Relationships (hover = X-hover, pressed = hover-bg) are the contract — preserve them even when names are re-namespaced.
5. **Map behaviour** — decide native vs Spark Core per component from *observable behaviour* (overlay/focus/keyboard/selection/form/collection), using the `spark-core-nordcraft` decision procedure. Record gaps honestly (no Spark equivalent → custom composition; behaviour approximated → documented).
6. **Map the public API** — source prop names preserved as Nordcraft attributes; source callbacks → Nordcraft events with the *source's payload shape* emitted at the wrapper boundary; unknown enum values fall back exactly as the source does.
7. **Assign tokens** — three tiers per `nordcraft-governance`: foundations from source values, semantics under the source's namespace (adapted only by documented prefix mapping, e.g. generic `--accent` → `--hui-accent` to avoid collisions), component internals scoped to the component. Contrast-check every role pair in every profile theme (text 4.5:1, large/non-text/focus/thumb-track 3:1); deliberate deviations recorded with ratios.
8. **Generate** — via `nordcraft` (paste grammar) + `spark-core-nordcraft` (anatomy): tokens first, dependencies in order, correct paste mode per asset (css-variables / files / nodes / sections), shape-table discipline, golden loop after paste.
9. **Validate** — L1–L5 per `nordcraft-registry`; live payload/focus/keyboard checks flagged as checks, never asserted statically; copy editor-saved version back and diff.

## Anti-hardcoding rules (the point of this skill)

- Token names, prop names, sizes, durations, easings, breakpoints, and slug/style conventions are **per-source facts** — read them from the pinned source every time.
- A missing value in docs/MCP summaries means "go read the source", never "use the usual value".
- Two libraries' components may legitimately differ in API (`disabled` vs `isDisabled`), sizing, and motion for the same purpose. Fidelity to each source beats cross-library consistency; shared infrastructure (governance, registry, QA) is where consistency lives.
- Independent design languages stay independent: separate component prefixes, token namespaces, and registries per source. Never build one universal component with a language-switch attribute.
- If a source can't be pinned, licenced, or read as a recipe, stop and report the gap instead of generating from resemblance.

## References

- `references/source-profile.md` — profile template plus filled example profiles (affectUI Classic, HeroUI v3, Arc) showing how adapters plug into the pipeline.
