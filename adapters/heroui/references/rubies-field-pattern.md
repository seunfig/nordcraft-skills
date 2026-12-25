# HeroUI adapter — Rubies field pattern (from rubiesherov30 study)

Evidence: static analysis of a production HeroUI-on-Spark project
(`examples/rubies/study-herov30-2026-12-25.md`). Reference pattern for
HeroUI field compositions in Nordcraft; verify in target pin before reuse.

## Composition

- `rubies-field-root` — wrapper element with a `parts` slot; takes explicit
  **`field-id`** attribute; exposes exactly one context formula, `controlId`
  (path → `Attributes.field-id`).
- Slot parts consume it: `rubies-field-label` (htmlFor from controlId),
  `rubies-field-input`, `rubies-field-description` (aria-describedby),
  `rubies-field-error`. Identity is deterministic and caller-owned — no
  generation, no duplicate-ID lottery, single subscription surface.
- Standalone `hero-input` / `hero-textarea` / `hero-select` compose the same
  root internally, so public API stays HeroUI-shaped while the field shell
  is shared. Their generated fallback IDs (when no explicit id is supplied)
  use `concatenate("rubies-", @toddle/Id)` into a `uid` variable — the
  prefixed form of the library's verified built-in `Id` pattern.

## Guidance for ports

1. Prefer this shape for new HeroUI field ports: explicit identity at the
   root, one exposed contract formula, HeroUI control inside.
2. Keep the generated-`uid` fallback only for standalone controls used
   outside a field root; never both mechanisms for the same association.
3. Public component = the composite (`hero-input`); `rubies-field-*` parts
   are internal structure — classify accordingly in manifests.
