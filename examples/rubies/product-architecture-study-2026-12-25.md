# Product architecture study — Rubies x Hero UI (RN architecture prototype)

Static analysis of `nordcraft-export-rubiesheroui-rn-architecture (4).json`
(127 components), 2026-12-25. Scope: **product architecture only** — modules,
flows, states, data, scenarios. Design-system assessment is a separate study
(`study-herov30-2026-12-25.md` covers the rubiesherov30 HeroUI system).

## Product thesis (as evidenced)

Rubies is **money inside conversations** for a Nigerian market (₦ amounts,
+234 phone default, MTN airtime purchase, local names). Chat is the home
surface; money is a first-class tab, not a separate bank app; financial
events (transfers received/sent, payment requests, bill/airtime payments)
appear **inside threads as activity cards**, and the same people exist in
both planes — a chat counterpart is a payment counterparty. One-page app:
top-level stage machine + in-shell tabs + bottom-sheet flows, no routed
pages (routes exist only for PWA manifest/worker/assets rewrites).

## Module map

| Module | Components (evidence) | Role |
|---|---|---|
| Shell | `HomePage` (stage, night), `AppShell` (activeTab, isChatThreadOpen), `AppNavigation`, `nx-spa-step`, `SplashScreen`, `GlassTabBar`/`LiquidGlass` | Stage machine splash→welcome→app; tabs chat/money/apps; thread opens over inbox |
| Auth / onboarding | `Welcome`, `AuthSheet(Content)`, `AuthPrototypeFlow`, steps `AuthContact/Method/DeviceCheck/Password/Code/RecoveryStep`, `PhoneInput`, `PhoneSelectorContent`, `AuthCountryPicker`, `VerificationCodeField`, `TactileKeypad`, `RegistrationSheetContent`, `SignInSheet`, `SignIn/SignUpWelcome` | Sheet-based auth state machines (below) |
| Inbox | `ChatView`, `InboxHeader`, `SearchBar`, `ChatListItem`, `NewChatFAB`, `FilterStrip/Pill` | 30 seeded rows; search/filter/pin/mute/mention/unread; swipe actions (dragging/progress) |
| Thread | `ConversationScreen/Header`, `MessageBubble`, `MessageComposer`, `MessageActions`, `Tapback(Group)`, `DayGroup`, `ThreadDateSeparator`, `ArcThread*` variants | 1:1 + group + official threads; replies, reactions, composer with width observation |
| Money in chat | `ChatActivityCard`, `ThreadReview` | Payment/request/transfer cards inline: `payment-id`, `request-status`, `transfer-outcome`, direction, counterparty |
| Wallet | `MoneyView`, `MoneyHeader/TopBar`, `WalletOverview`, `wallet-balance-card`, `AccountCard/DetailView/Stack`, `RecentTransactionsSection`, `TransactionRow`, `ActivityCard/Row/StatusGlyph` | Balance (whole + kobo split), privacy visibility toggle, transaction history |
| Apps | `AppsView`, `ProductBadge` | Third tab: product/service catalogue |
| Shared product UI | `BottomSheet`/`RubiesBottomSheet`/`so-bottom-sheet` (3 generations), `Popup(Card)`, `Snackbar(Host)`, `Calendar`, `DatePickerSheet`, `Carousel`/`SlidePager`, `ProgressRing`, `StateBlock`, `TipBanner` | Sheet/popup/snackbar systems; date-of-birth picker for sign-up |

## State machines & flows

- **Top level:** `stage: splash → welcome → app` (+ `night` theme flag).
- **Shell:** `activeTab: chat|money|apps` (default chat), `isChatThreadOpen`
  overlay state.
- **Welcome:** `authFlow: sign-in|sign-up`, `authStep`, sheet open flag,
  `backRequest` counter (sheet back navigation), exit-confirm.
- **AuthPrototypeFlow** (18 state vars: step, activeFlow, otp, email,
  password/newPassword/confirmPassword, first/lastName, dateOfBirth,
  referralCode, countryCode `+234`, customerPhone, error/feedback messages,
  showDeviceCheck). Step vocabularies:
  - Sign-in: `sign-in-phone → sign-in-password → sign-in-device → sign-in-done`
  - Sign-up: `sign-up-phone → sign-up-code → sign-up-password → sign-up-email
    → sign-up-first-name → sign-up-last-name → sign-up-date → sign-up-referral
    → sign-up-confirm → sign-up-done` (exact order inferred from tokens; verify)
  - Recovery: `recovery-phone → recovery-code → recovery-password →
    recovery-confirm → recovery-done`
  - Sequencing primitive: `nx-spa-step` (`step`/`current-step` attrs + animate
    flag); OTP sync via `syncVerificationCode` action; country flags via
    `loadCountryFlags`.
- **Thread:** `mode`, `replyTo`, `notice`, `requestStatus`, `transferOutcome`;
  thread items mix message kinds with sender/direction/timestamp/reactions;
  day-grouped with date separators.
- **Chat inbox:** `selectedFilter` (default `all`), `selectedChat`,
  per-chat `drafts`, `readChats`, search `results`, per-chat `histories`.

## Data (seeded prototype data — no backend)

- **Inbox rows (30):** `{id, kind: person|group, name, preview, time,
  unreadCount, isOnline, avatarSrc, isPinned, isMuted, isMentioned}` —
  e.g. Aisha Bello "I sent the transfer receipt." (pinned), Emeka Nwosu
  "Payment confirmed—thank you." (unread 3, mentioned), Project North (group),
  Product Studio ("@you can review the new flow?", unread 5, pinned+mentioned).
- **Thread histories:** per-chat arrays of
  `{id, kind, text, senderName, direction, timestamp, reactionLabel}`.
- **Wallet:** balance ₦320,037.64 (whole + kobo split attrs);
  transactions `{id, title, amount (formatted ₦ string), status, variant:
  bill|debit|credit, reference}` — demo: MTN Virtual Top Up ₦7,150.00 (bill,
  ref phone), Tolu Adebayo ₦15,000 (debit), Chioma Okeke ₦24,500 (credit).

## Scenarios the prototype encodes

Sign-in with device check · multi-step sign-up incl. OTP, DOB calendar,
referral · password recovery · inbox triage (filter/search/pin/mute/mention/
unread, swipe actions) · group + 1:1 threads with reactions/replies ·
send/request money inside a thread (activity card lifecycle:
request-status → transfer-outcome) · wallet overview + transaction history ·
airtime/bill purchase · PWA install shell (manifest/service-worker rewrites).

## Architectural observations (product level)

- **Single-page stage/step architecture:** flows are state machines in
  sheets/steps, not routes — coherent for a mobile-app prototype, and the
  `nx-spa-step` primitive is the reusable sequencer.
- **Money-in-chat is the differentiator:** `ChatActivityCard` + thread
  `requestStatus`/`transferOutcome` state is the product's core innovation
  surface; everything else (auth, inbox, wallet) supports it.
- **Prototype debt visible:** three bottom-sheet generations coexist;
  `ArcThread*` variants look like parallel thread-rendering explorations;
  all data is embedded variables (no API layer yet) — correct for a living
  spec, must be replaced by real data contracts when building for real.
