# HeroUI Verified Patterns (v3 web, source-read)

Source-verified against `heroui-inc/heroui` (`v3` branch): `packages/styles/components/button.css`, Button React implementation/docs. Re-verify against the pinned revision for any new extraction — these patterns illustrate the method, they do not replace reading current source.

## Button — complete recipe

**Public API (source):** `variant` (`primary|secondary|tertiary|ghost|outline|danger|danger-soft`, default `primary`), `size` (`sm|md|lg`, default `md`), `fullWidth`, `isDisabled`, `isPending`, `isIconOnly`, `onPress`, `children` (node or render prop receiving `{isPending, isPressed, isHovered, isFocused, isFocusVisible, isDisabled}`), `render` prop. Inherited props come from the React Aria Button primitive — read them at the pinned revision, do not guess.

**Variants set only component variables** (`--button-bg`, `--button-bg-hover`, `--button-bg-pressed`, `--button-fg`):
- primary: `--accent` / `--accent-hover` / `--accent-hover` / `--accent-foreground`
- secondary: `--default` / `--default-hover` / `--default-hover` / `--accent-soft-foreground`
- tertiary: `--default` / `--default-hover` / … (confirm fg in source)
- danger: `--danger` family; danger-soft: `--danger-soft` family (confirm exact mapping in source before generating)
In Nordcraft these become `--hui-*` semantic tokens + component-scoped variables set by variant classes.

**Responsive sizing (source-established; px conversions provisional until spacing config is verified):**
Base button `h-10 md:h-9`; sm `h-9 md:h-8`; lg `h-11 md:h-10` (+ `text-base` on lg). Under Tailwind's default quarter-rem scale that is sm 36→32px, md 40→36px, lg 44→40px across the md breakpoint — **confirm upstream spacing/breakpoint definitions before treating as canonical**. Nordcraft: size classes + mediaQuery variants.

**Motion (source-verified):**
- Transitions: transform 250ms `var(--ease-smooth)`; background-color 100ms and box-shadow 100ms `var(--ease-out)`. `motion-reduce` override placed after transition (specificity trap — flatten to `transition-duration: 1ms`/none under reduced-motion in Nordcraft).
- Press scale: sm 0.98 / md 0.97 / lg 0.96 — **skipped on expanded overlay triggers**: `[data-pressed="true"]:not([aria-expanded="true"])` (React Aria keeps pressed on open Menu/Dialog/Popover triggers; a real `:active` press still scales). Replicate via the Spark trigger state (`trigger-open` class / aria-expanded) — verify live.
- Hover gated behind `@media (hover: hover)`; focus via `:focus-visible` or `[data-focus-visible="true"]` applying the shared `status-focused` utility; disabled via `:disabled`/`[aria-disabled="true"]` (`status-disabled`); pending via `[data-pending="true"]` (`status-pending`, no pointer events).

**Icons:** SVGs sized via utilities (`size-5` base, `sm:size-4`, per-size overrides), `pointer-events-none`, spinner/link-icon svgs excluded from the generic rule — resolve each in the extraction sheet rather than copying a blanket rule.

## General extraction lessons

- **Never port from React alone.** Dimensions, states, shared status utilities, responsive sizes, colour mixing, focus rings, and motion live in `packages/styles/**`. A recipe missing the CSS file is incomplete evidence.
- **Version confusion is the top failure mode.** NextUI-era and v2 APIs/styles still circulate; older Button variants/sizes will not match v3 source. Pin version + commit per extraction and record styling-package version alongside.
- **Token relationships over token values.** HeroUI's generic global names (`--accent`, `--default`) are adapted to `--hui-*` for portability — the *relationships* (hover = accent-hover, pressed = hover bg, fg pairing per variant) are the contract to preserve, documented in the token map.
- **Shared utilities are hidden dependencies.** `status-focused/disabled/pending` and friends must be resolved from the styles package and re-expressed as Nordcraft variants/styles — copying only the component file loses them.
- **Expanded-trigger press suppression** (above) is the kind of behavioural detail that only appears in CSS comments/source — always read comments in upstream CSS; they encode deliberate contracts.
