# Affect UI Nordcraft — Build Plan v1

**Goal:** a production-grade, accessible, token-driven design system in Nordcraft, sourced from **affectUI Classic (free/MIT)** first, with **HeroUI v3** established as a second independent design language. Built by a three-agent loop with mistake-elimination gates at every step.

**Architecture source priority:** the SPARK CORE DEMO (Spark One) export is the canonical architecture — `sparkcore` package engines + `so-*` wrapper patterns + `app-provider` composition. The Rubies HeroUI RN export is a *prototype*: mine it for features, flows, and product requirements, then recreate them cleanly on the Spark One architecture (one sheet generation, one Button root pattern, no alias sprawl). See `docs/rubies-heroui-architecture.md` §Anti-patterns.

## 0. Roles and the generation loop

| Role | Owns | Never does |
|---|---|---|
| **Planner/QA (this side)** | Source study (MCP/registry), extraction sheets, paste JSON generation, pre-paste checklists, audit prompts, skill/template fixes | Claim runtime behaviour without live evidence |
| **DeepSeek (generator)** | Generates JSON pastes from the approved extraction sheet + skills, one batch at a time | Invent props/payloads/tokens not in the extraction sheet; use `.nc` syntax; touch superseded drafts |
| **Nordcraft AI (in-editor)** | Native implementation/fixes, editor validation, Issues panel, live state/payload checks, screenshots, editor-saved exports | Skipping gates because a paste "looks right" statically |
| **User** | Pastes, confirms application, supplies screenshots/exports, approves batches | — |

Loop per batch: **Extract → Approve → Generate (DeepSeek) → Paste → Audit (Nordcraft AI) → Copy saved back → Diff → Golden-save → Fix skills/templates → next batch.** A batch is not done at "generated"; statuses are tracked in the master register (Discovered → Free-verified → Source-extracted → Architecture-approved → Tokens-mapped → Implemented → Validated → Visually-verified → Documented → Released). "Applied" requires user confirmation or export proof — silence is not confirmation.

## 1. Pins and decisions gate (complete before any generation)

| Decision | Pin / rule |
|---|---|
| Spark Core | **v1.5.0** (docs 02.08.2025). Target project currently has **1.4.4** installed (per in-editor study) — update the package to 1.5.0 before H04, or formally pin the build baseline to 1.4.4 and avoid 1.5.0-only behaviour (e.g. `sc-dropdown-scroll-area`, dialog pointerdown fix). Verify installed version via `sc-version` after any update |
| HeroUI | **v3.2.9** release tag (2026-12-08); branch HEAD `a087f97` was the inspected revision. Record tag+SHA per extraction. v3 web only — never NextUI/v2/Native/Pro |
| affectUI | Classic slugs only; registry snapshot date recorded per extraction; free/MIT verified per item via MCP |
| Themes | Create **`Light` / `Dark`** variants in the target project before token paste (currently only `Default`); token `values` keys must match exactly. `Default` key inside values optional |
| Licence policy | affectUI: verified free MIT · HeroUI: Apache-2.0 core at pinned revision (notices preserved, modifications marked) · Arc: per-item · Pro: excluded |
| Typography | **Rubies Display primary, Inter fallback** (project decision). Font files: `seunfig/rubies-display-font` (OFL-1.1), loaded via `@font-face` from jsDelivr static weights (300/400/500/600/700); Inter already configured via Google provider in the project as fallback. Font stack token: `'Rubies Display', Inter, sans-serif`. Verify actual rendering in editor during Phase 0 — a declared family that fails to load falls back silently |

## 2. Phase 0 — Inventory and foundations (no components yet)

1. **Master register:** enumerate free classic affectUI items via MCP (`list_components` per section + `free_only` search); classify A/B/C/D, dependencies, complexity, batch order. Use `templates/source-inventory.md`. (HeroUI inventory is a parallel later track, same template.)
2. **Token harvest:** from several free affectUI sources, collect every `--aui-*` global actually used (button alone uses ink/surface/border/muted/danger/focus/radius/font + internal `--ui-btn-*`). Build the three tiers: Tier-1 foundations (palette/type/spacing/radius/elevation/durations/easings from source values), Tier-2 semantic `--aui-*`, Tier-3 component-scoped (stays in components).
3. **Token paste #1** (`css-variables` mode): Light+Dark values, aliases kept as `var(--…)` aliases, `initialValue` = Light or `null` for theme-variant-only tokens. Verify in editor: tokens exist, dark switch works, Geist actually renders.
4. **Provider:** `app-provider` wrapping `sc-provider` (+ toast provider slot ready) — via editor (Nordcraft AI) or files paste. Verify scroll-lock behaviour with a test dialog later in Phase 2.

**Exit criteria:** register complete · tokens pasted and visible in theme panel · Light/Dark switch verified · font renders · provider in place.

## 3. Phase 1 — Button reference implementation (architecture proof)

Button first, because it settles the conventions everything else inherits. Two candidate roots, tested in-editor before any generation is trusted:

- **Spark-root:** `sc-button` instance root (proven pattern in SPARK CORE DEMO `so-button-*`; spinner overlay for loading) — check host styling reaches the inner button, trigger-slot compatibility, `aria-busy` handling.
- **Native root:** raw `<button>` (affectUI-exact styling control; Kimi's `arc-button` chose this) — check trigger-slot incompatibility cost.

Record the outcome as an **ADR** (`templates/architecture-decision.md`): chosen root, styling surface, loading pattern (stay focusable + `aria-busy`/`aria-disabled`, never native `disabled` for loading), variant fallback for unknown values, press scale + expanded-trigger suppression, reduced-motion branch.

Generation (DeepSeek, only after ADR): files paste for `affect-button` with attributes `variant/size/loading/icon/iconRight/disabled/type/ariaLabel` (affectUI names), events `onClick`, token delta first. Verify L1→L5, copy saved Button back = **golden example #1**.

## 4. Batch sequence (v0.1 → v1.0)

| Batch | Components | Paste order | Exit gate |
|---|---|---|---|
| B1 Core actions/display | Badge, Avatar, Spinner, Skeleton, Card, Empty State | tokens (done) → atoms → docs examples | L4 runtime, L5 visual on light/dark |
| B2 Forms foundation | Text Field, Text Area, Form Field, Checkbox, Switch, Radio Group (native options model per source) | form-field provider+input context pair together | typing/payload live checks, label/id wiring |
| B3 Selection | Select, Segmented Control, Toggle Group, Rating | Spark compounds after B2 patterns proven | controlled loops live-verified |
| B4 Overlays | Dialog (+Alert), Popover, Tooltip, Dropdown, Context Menu, Bottom Sheet | provider already in place; dialog family together | focus trap/Esc/portal checks live |
| B5 Navigation/feedback | Tabs, Accordion, Breadcrumb, Pagination, Toast stack, Meter | — | keyboard/roving checks |
| B6 AI surfaces | Approval Card, Tool Call Card, Chat Composer, Agent Task Card, Thinking State, Message Actions | composites over B1–B5 only | streaming states via variables/workflows; approximations logged |
| B7 Original blocks | Profile Settings (first, in v0.1), Sign-in, Settings, Dashboard shell | `block-*`/`pattern-*` compositions, no new primitives | composed only from released components |

HeroUI track (independent, after affectUI B2 proves the method): H00 pin/inventory at v3.2.9 → H01 theme audit (`--hui-*` map) → H02 Button/ButtonGroup reference (responsive sizes, press scales, expanded-trigger rule) → selection/overlays per mapping table. Never merge `affect-*` and `hero-*` assets into universal components.

## 5. DeepSeek generation protocol (every prompt, no exceptions)

Each generation prompt must contain, in this order:
1. **Scope:** exact component(s), paste mode, file paths, batch id. Nothing else.
2. **Extraction sheet** (filled, from `templates/extraction-sheet.md`) — props, states, motion numbers, token delta, deviations. No sheet, no generation.
3. **Skills to follow:** repo paths — `skills/nordcraft/SKILL.md` (+ shape table), `skills/spark-core-nordcraft/SKILL.md` §§ relevant, `skills/affectui-to-nordcraft/SKILL.md`; governance/registry for naming/levels.
4. **Hard constraints:** apply-only formula refs · bare vs `{formula}` per shape table · workflow `parameters: []` · event `trigger` fields · context subscription both sides by key · Nordcraft truthiness (`""`/`0` truthy — `size()` guards) · tokens before components · enum fallbacks · reduced-motion branch · classic slugs only · free/MIT only · never `.nc`.
5. **Output contract:** one complete parseable JSON paste (never truncated), preceded by token delta if any, followed by: manual UI actions (if any), unverified-live items flagged as checks (not facts), and the audit prompt for the in-editor agent (pre-filled: component list, expected fingerprints, documented keeps, manual checks).

## 6. Mistake-elimination gates (consolidated, run in order)

**Pre-generation:** pin recorded · tier verified free · classic slug · licence evidence · Spark package version verified in target project · token names exist or are in this batch's delta · native-vs-Spark decision recorded (ADR for Button-class choices).

**Generation:** envelope correct for mode · `root` present, no orphans · `condition`/`repeat` bare formulas · classes/parameters wrapped · `apply` keys exact · contexts: expose + subscribe + provider-keyed read · controlled pair matches primitive (no double-control) · portal `position` chosen · transition classes correct per part (backdrop has no `closing`) · scroll-area iff scrolls · uuid aria ids generated once into variables · unknown enums fall back · `testValue` ≠ runtime value (omitted attrs arrive `null` — guard both `!= ""` and size).

**Post-paste (in editor):** paste accepted without repair → copy saved back → diff vs generated (envelope first, then wrapping, then references) → live checks: keyboard, focus ring placement, Esc/Tab-trap, payload extraction (e.g. `Event.isChecked` non-null before declaring settled), controlled typing, light/dark + narrow screenshots, Issues panel → update register status + golden store → any surprise becomes a skill/template fix pushed to the skills repo *before* the next batch.

## 7. Iteration rule

Skills and templates are living documents: every paste failure, audit finding, or editor surprise is classified (envelope / shape / reference / primitive-drift / source-misread) and fixed in the owning skill or template the same round. The Nordcraft agent re-scans the repo per batch; no batch starts on stale skills.

## 8. Open questions to resolve in Phase 0/1 (evidence, not debate)

1. Spark-root vs native Button root (ADR from live test).
2. Re-paste overwrite semantics over customised installs (upgrade safety test).
3. Geist loading mechanism in the target project (renders or falls back?).
4. HeroUI spacing scale/breakpoint px conversions (verify config before canonical use).
5. Spark `default-checked` on Switch (docs gap — Issues-panel verdict).
6. HeroUI `--ease-out` is **undefined upstream** (only `--ease-out-quiet/cubic/quart/quint/expo/circ/fluid` variants exist in `themes/shared/theme.css` at v3.2.9) — define `--hui-ease-out: cubic-bezier(.22,1,.36,1)` in our token map as a documented deviation rather than reproducing an invalid-at-computed-time transition.

## H01 audit outcomes (recorded Dec 2026)

- **Spark baseline discrepancy:** target project `sc-version` displays 1.4.4, yet the package contains `sc-dropdown-scroll-area` (a 1.5.0 addition). Treat baseline as *1.5.0 content / 1.4.4 label* — verify 1.5.0 behaviours live in H04; do not block H02/H03 on the label. Package update to a clean 1.5.0 remains preferred if the editor offers it.
- **`--ease-out` deviation APPROVED:** upstream defines only suffixed `--ease-out-*` variants; Button references bare `--ease-out`. Define `--hui-ease-out: cubic-bezier(.22,1,.36,1)` as a documented extension.
- **Spacing/breakpoint:** `--spacing: 0.25rem` confirms quarter-rem conversions (Button sm 36→32, md 40→36, lg 44→40px). `md` = Tailwind default 48rem/768px (no HeroUI override found in inspected files) — provisional, recorded.
- **Contrast measured from pinned OKLCH values** (computed, to be re-verified in editor): fg/bg 16.3:1 L / 19.8:1 D ✓ · muted/bg 4.43:1 L ⚠ (just under 4.5; 4.83:1 on white surface) · muted/bg dark 7.7:1 ✓ · accent fill + snow fg 3.59:1 ⚠ (passes 3:1 non-text/large, fails AA normal text — button labels need documented deviation or darker text token) · danger fill + snow fg 3.48:1 L / 4.35:1 D ⚠ · accent as text on Light bg 3.38:1 ⚠ (use `--hui-accent-soft-foreground` for link text) · border/bg 1.24:1 L / 1.39:1 D (decorative hairlines exempt; interactive boundaries must use stronger border tokens).
- **Font delivery:** custom fonts in Nordcraft are page Head assets (page-scoped) per editor docs — Rubies Display `@font-face` (jsDelivr @93c6ab7, weights 300–700) must be added per page (or via a global style in the app provider, verified live), with a rendered specimen proving actual glyph rendering. Inter (Google provider) remains fallback.

## H02 completion record (Dec 2026)

- Light/Dark `--hui-*` token foundation implemented inside `themes/Default` (Default retained as fallback); typography + contrast specimen added to HomePage; editor validation clean (informational notices only for tokens not yet consumed by components — expected pre-component).
- Font: specimen screenshot shows Rubies Display glyphs in all five weights distinguished from Inter fallback in both theme panels → font *rendering* visually verified. Per-file CDN network check was rate-limited in that pass — re-verify if any weight shows fallback in later screenshots.
- Contrast: ratios in specimen are externally computed from pinned OKLCH values (fg/bg 16.3/19.8, muted/bg 4.43 L ⚠, accent-fill/snow 3.59 ⚠, danger-fill/snow 3.48 L ⚠, borders decorative-grade) — **not** re-measured from computed styles in the editor (screenshot exposes no computed values). Label stays "externally calculated" until an in-editor measurement exists.
- Status: tokens Implemented → Validated (L3 editor save). Golden copy-back of `themes/Default` + HomePage still required before H04 components consume tokens.

## H04 comparison audit outcomes (Dec 2026, in-editor)

- **P0 Popover fixture defective:** content placed directly in popover root instead of `sc-popover-portal` (visible at rest). Native prototype also lacks Spark trigger-button context registration (button-id/expanded/aria-controls binding that `sc-button` + trigger context provide). Comparison invalid as decision gate until rebuilt with full Spark composition.
- **Button host styling via customProperties on Spark instances: VIABLE** (visual parity largely achieved) — resolves the earlier "host styling unreliable" concern for the Spark-root approach.
- **Pending asymmetry (architectural, not cosmetic):** native supports `aria-busy` directly; Spark `sc-button` prop schema exposes no busy attribute (visually-hidden loading text is a workaround, not equivalent; icon-only + explicit aria-label can override it). Spark pending click suppression happens at component-event level — form-submit blocking unverified.
- **Prototype fidelity defects (fixable):** hover via brightness filter instead of per-variant hover tokens; disabled opacity hardcoded 0.55 instead of consuming `--hui-disabled-opacity` (0.5); hardcoded radius/padding/gap/spinner-duration/focus-offset where tokens exist; prototypes hardcode Inter instead of the Rubies Display stack.
- **Font loading is page-scoped:** comparison page lacks the foundations page @font-face declarations — establish one reusable strategy (app-provider global style is the candidate; verify it applies on all pages).
- **Spark baseline:** `sc-version` displays 1.4.4 while package contains 1.5.0-era content (`sc-dropdown-scroll-area`). Treat baseline as unverified-label/content-present; verify relied behaviours live before claiming 1.5.0.
- **Preliminary ADR direction (not approved):** hybrid — native where arbitrary HTML/a11y attributes essential, Spark where trigger/close context required, one shared visual recipe. Decision only after P0 remediation + full 21-combination matrix in both themes with instrumented events.
