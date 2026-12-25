# Worst-case data checks

Distilled from adversarial UI testing practice, translated to Nordcraft fixtures. Demo data is chosen to look good; verification must try the values production will actually contain.

## 1. Inventory every rendered value

| Field | Source | Type | Limit (schema/API/form) or `unbounded` | Optional? |
|---|---|---|---|---|

Include the forgotten values: counts, timestamps, badges/status text, data-driven button labels, avatars/images, and list length itself. A missing backend limit is itself a finding.

## 2. Plausible worst cases only

Real naming patterns, real email shapes, or the actual schema maximum — never random character soup. One mixed dataset spread across the first rows (row 1 long name, row 2 long email, row 3 one-letter name), plus separate empty / one-item / realistic-maximum states. Enter worst-case data through the same boundary as demo data (fixture variables, mock API, component attributes) — never by hand-editing markup to look broken.

## 3. Environments

Real container width, then the narrowest profile viewport and widest layout; 200% zoom / raised root size; every profile theme; RTL wrapper if the product supports it.

## 4. Failure signatures → likely cause → fix direction

Squished avatar/icon (flex shrink → freeze fixed boxes) · text overflow instead of wrap/truncate (`min-width: 0` missing) · unbreakable email/URL (`overflow-wrap: anywhere`) · trailing action pushed off-screen (middle column must yield) · badge wrapping (freeze badge, decide what yields) · wrong initials from emoji/hyphenated names (grapheme-aware initials + fallback icon) · orphan `—` for missing optionals (omit the line) · `1 members` (plural rules) · jittering figures (`tabular-nums`) · raw/`NaN` numbers (locale formatting + null guards) · broken-image icon (initials fallback) · ellipsis with no full-value access (tooltip/detail) · raw markup rendered (escape once at render).

## 5. Truncate / wrap / clamp — per field

Wrap what users must read in full (names, titles in detail views); truncate the end for secondary metadata (paired with full-value access); truncate the middle where items differ at the end (emails, filenames, hashes); clamp multi-line previews in cards. **Never truncate numbers, amounts, or dates** — give them room.

## Report

What broke (severity: Broken/Ugly/Fragile, value, symptom, fix) → decisions needed (truncate vs wrap, empty-state behaviour, pagination vs virtualisation) → what held up. Report before fixing; fixes go through the normal gate. Keep the worst-case fixture as the regression test.
