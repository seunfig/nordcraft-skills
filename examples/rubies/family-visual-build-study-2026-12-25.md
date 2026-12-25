# Family visual guide → Rubies Prototype build study

Evidence: Family contact sheets sampled (overviews 01, 02, 07, 10, 13 —
screens 0–39 onboarding/wallet/send, 120–139 import/wallets/backup,
180–199 account/security/address book, 240–251 login/restore) from
`Rubies Design References/02-Family` (251 originals), reconciled against
`specs/chat-module-r1.md` (behaviour authority: where they conflict, R1 wins)
and the rubiesherov30 component inventory (72 components, HeroUI-on-Spark).
Static sampling limits: not every one of 251 screens individually inspected;
patterns repeat across the capture sequence.

## Family visual language (decoded)

- **Canvas/type:** white ground, near-black bold tight headlines, grey
  secondary text, sentence case; dark variant is true black (send flow).
- **Primary action:** full-width rounded-rectangle pill in sky blue
  (import flow uses green instead), pale tint when disabled, inline spinner
  when loading; destructive = red pill in confirmation sheets, black pill
  in neutral confirms.
- **Inputs:** light-grey filled rounded fields, placeholder-led; segmented
  OTP boxes (rounded squares, blue focus ring, autofill suggestion bar);
  password fields with eye toggle + live strength/match text
  (weak = red, strong/match = green with check).
- **Step scaffolding:** centred segmented progress (2–3 segments), back
  chevron / ✕ top-left, help `?` top-right — every onboarding/auth screen.
- **Cards/lists:** wallet cards are coloured gradients (address truncated
  mono, name, "Backed Up" pill, copy/customize affordances; orange card in
  settings view); token/collectible rows = icon + name + balance + % change
  (green/red with arrow); settings rows = icon + label + value + chevron;
  action-menu sheet rows with coloured icon tiles (Send/Swap/Receive/Purchase).
- **Sheets:** bottom sheets with drag handle, white, ~24px top radius;
  variants include icon-picker grid sheet, search-with-exact-match sheet,
  destructive confirm (warning icon, red CTA), skeleton "adding" state.
- **Send flow (dark):** black screen, recipient field with Paste, QR-scan
  row, Recents/Suggested/Address-book sections, then amount entry: huge
  numerals, fiat equivalent beneath, asset selector row with "Use Max",
  custom numeric keypad, disabled Continue until valid.
- **State/empty/success:** dashed-circle avatar placeholders, confetti-dot
  success illustrations, dot-grid "creating/restoring" progress, checkbox
  terms lists gating the CTA, recovery-code cards (gradient, copy → saved).
- **Chrome:** minimal bottom tab bar (3 icons), circular `+` FAB over
  wallet home, wallet switcher header (avatar-dot + name + …/search/scan).

## Mapping to Rubies components needed

Behaviour from R1 spec + RN-architecture study; visuals from Family.

| Rubies component/screen | Family pattern source | Base exists in rubiesherov30? |
|---|---|---|
| Shell tab bar (Chat/Money/Apps) | Minimal icon tab bar + FAB placement logic | Build (no hero tab bar; RN arch had GlassTabBar) |
| Money Inbox header (profile · balance · search · +) | Wallet home header (identity, …, search, scan) + balance total | Compose from hero-avatar/typography/icon-button |
| Account strip (expand→pill, masked balance) | Wallet card strip + eye-toggle patterns from wallet headers | Build (spec §3.5 states 10–12) |
| Filters All/Unread | Tokens/Collectibles segmented tabs | Reuse pattern on hero-chip/toggle-button |
| ChatListItem | Settings/token rows (icon+title+meta+value) adapted to spec anatomy §3.3 (avatar, 3-line max, derived variant, state rows §3.4) | **Build** (no hero chat row) |
| Thread bubbles + payment bubble | Wallet/transaction cards condensed inline; status pill + icon+text per spec §4.3–4.4 (delivery ticks ≠ settlement badge; 5 states + Status unavailable) | **Build** (core differentiator) |
| Composer + Request/Send pair | Send-flow recipient field + keypad language | Build (hero-input base exists) |
| Send/Request sheet (Amount→Review→Authority) | Family dark send: amount keypad screen, asset selector, Use Max | Build flow; reuse hero-input/select |
| Auth steps (phone/OTP/password/terms) | Family onboarding screens map ~1:1 (segmented OTP, strength/match, terms checkboxes, permissions cards) | Mostly compose: hero-input + OTP field **to build** |
| Wallet balance card + transactions | Family wallet card + token rows → balance card + transaction rows (whole/kobo split per RN arch) | Build composites on hero-card/avatar |
| Settings/account lists | Family settings rows, security rows, recovery-code card, authenticator setup, logout confirm sheet | Compose from hero-* rows/switch/checkbox |
| Address/contact picker | Family send-flow Recents/Suggested/Address Book + Add Contact sheet (exact-match search) | Build (search + list pattern) |
| Skeleton/empty/loading states | Family dashed placeholders, skeleton adding sheet, dot-grid progress | Reuse hero-skeleton/spinner; build chat skeletons |

## Decisions flagged (need user call before P0 token work)

1. **Palette authority:** Family sky-blue primary vs current `--hui-*` accent
   (#075ec4 Light) vs Deep Ink brand from R1-era docs. Recommendation: adopt
   Family *shapes/spacing/patterns*; remap only the accent token value if you
   want the Family blue — do not import Family palette wholesale.
2. **Avatar size conflict:** R1 spec §3.3 says 56px; the component-workflow
   plan says 54px (Telegram geometry from the older skill). R1 wins by its own
   rule — confirm 56px before ChatListItem build.
3. **Security screens scope:** Family passkey/recovery-code/authenticator
   screens vs Rubies R1 auth (phone/OTP/device-check): adapt patterns
   (segmented OTP, strength, terms) — do not import Family's wallet-recovery
   product concepts into Rubies auth without a product decision.

## Build order (aligned to R1 stages)

1. **Tokens & shell** — Family spacing/radius/type patterns onto `--hui-*`
   (decision 1 first), tab bar, header/account-strip with masked balance.
2. **Homepage assembly** — ChatListItem + filters + all 12 required states
   (spec §3.5) with mock fixtures from the RN architecture data sample.
3. **Thread build** — text/media/payment bubbles, delivery-vs-settlement
   states, composer + Request/Send pair.
4. **Send & Request flow** — six places (spec §5) with Family dark amount
   screen as the Amount-step visual guide; Review unconditional.
5. **Wallet/Apps/settings** — balance card, transactions, settings lists
   from Family patterns; API verification stage replaces fixtures last.
