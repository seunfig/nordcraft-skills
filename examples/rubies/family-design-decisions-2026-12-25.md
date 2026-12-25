# Design decisions — Family-guided Rubies Prototype (rubiesherov30 base)

Decided 2026-12-25 by user (recommendations accepted as presented).
Applies to new product work built on the rubiesherov30 HeroUI-on-Spark
system, using Family app as visual guide and `specs/chat-module-r1.md`
(product behaviour) + RN architecture export (flows/data) as functional spec.

## D1 — Palette: Family feel via token remap (hybrid)

- Light `--hui-accent` → sampled Family blue `#00A8FF`.
- Light `--hui-accent-foreground` → Deep Ink (not snow): white on `#00A8FF`
  ≈2.6:1 fails; ink ≈7:1 passes. Recorded deviation from Family's own pairing.
- Dark accent `#70b5ff` + eclipse foreground: unchanged (already passes).
- New inverse surface token (true black) scoped to amount-entry screens only.
- Success/warning/danger HeroUI values unchanged. No wholesale Family palette import.

## D2 — Typography: Rubies Display + Inter, Family behaviour

Rubies Display headlines / Inter UI (existing project decision). Adopt Family
type behaviour: bold tight titles, grey secondary text, sentence case,
generous leading. Tabular figures for all money. No SF Pro import.

## D3 — Layout: adopt Family wholesale

20–24px margins, full-width ~54px pill CTAs, filled inputs (radius 12–16),
cards/sheets radius 20–24, segmented progress on step screens, white
surfaces, minimal tab bar. R1 spec anatomy overrides on conflict
(chat row/thread regions).

## D4 — Chat avatar: 56px (R1 spec wins over 54px Telegram geometry)

Tokenize `--chat-avatar-size: 56`; divider inset derived from
padding + avatar + gap at build time, never hard-coded.

## D5 — Auth/security: Family patterns yes, Family concepts no

Adopt: segmented OTP + autofill bar, password strength/match inline states,
terms-checkbox gating, permissions priming, progress segments, QR-scan row
in send flow. Skip: passkey setup, recovery codes, authenticator app, seed
phrase. Rubies auth remains phone → OTP → password → device check.

## First batch (next gate)

Tokens (D1 remap + inverse surface) → shell tab bar → ChatListItem pilot
(spec §3.3/3.4 anatomy+states with RN-arch seed data) → verification
(screenshots per theme, row-state matrix). Homepage assembly (12 states)
follows as the next batch after pilot acceptance.
