# Rubies x HeroUI RN Architecture — analysis and clean-room recreation

Source export: `nordcraft-export-rubiesheroui-rn-architecture (2).json` — "Rubies x Hero UI app": **96 project components, 1 page, sparkcore package (217 components), 1 theme with 550 tokens, 1 font (`sans`), 3 project actions, 2 project formulas.** Recipes extracted node-by-node live in `skills/nordcraft-component-composition/references/rubies-recipes.md`.

## How it's built (observed architecture)

### 1. Page shell = provider + stage machine (not an app-provider component)
`HomePage` root is `sc-provider` directly. A single `stage` variable drives three mutually exclusive branches by `condition`: `SplashScreen` (in a labelled `<main>`), `Welcome` (event `onEnterApp`), `AppShell`. Workflows `enterApp` / `finishSplash` advance the stage. Lesson: for a single-page app, provider-at-page-root is simpler than a provider wrapper component — but every additional page must repeat it (or share via a layout/page component).

### 2. SPA navigation inside one page (`nx-spa-step`)
`AppShell` owns `activeTab` (+ `setActiveTab` workflow) and `isChatThreadOpen`. Each view (`ChatView`, `MoneyView`, `AppsView`) is wrapped in an `nx-spa-step` instance with `step` matching and `current-step` bound to `activeTab`, slotting the view into its `spa` slot. `AppNavigation` is deliberately **native** `<button>` elements (not `sc-button`): fill/line icon pairs swapped by active state, `aria-current`, backdrop fade edge. `SnackbarHost` wraps status header + feature content + navigation, so toasts overlay the whole shell regardless of active view. `NewChatFAB` floats above.

### 3. Button = Spark root + formula-computed styling
`Button` roots on `sc-button` (package sparkcore), slots `left` / default / `right`, spinner `<span>`, label wrapper carrying `aria-busy`/`aria-live`. Seventeen formulas (`btnBg`, `btnFg`, `btnHeight`, `btnPaddingX`, `btnFontSize`, `btnBorder`, `btnActiveScale`, `btnDisabledOpacity`, `displayLabel`, `isBtnDisabled`…) compute appearance from variant/size/state attributes, fed into the root via style/customProperties. Dual `disabled` + `isDisabled` attributes coexist (alias sprawl — see anti-patterns).

### 4. Bottom sheet exists in three generations (consolidate!)
- `so-bottom-sheet` — demo thin wrapper (root + trigger slot + portal/backdrop + content slot).
- `RubiesBottomSheet` — clean controlled wrapper: `localOpen` + `isControlled` formulas, top bar (handle + close), scroll-area body, fallback trigger rendering the project's own `Button`.
- `BottomSheet` — full custom implementation (40 nodes): drag handle with pointer events, `dragStart/Move/End` + `trackScroll` workflows, snap formulas (`sheetHeight`, `isFull`, `dragUp/Down`), header actions (back/add/more native buttons with inline SVG), many public attrs (`default-snap`, `expandable`, `dismissible`, header toggles).
Clean recreation picks ONE: RubiesBottomSheet's controlled shell as the public API, with the full BottomSheet's drag/snap internals merged behind it. Shipping three generations invites drift.

### 5. Flows and molecules
Auth flow as stepped sheets (`AuthSheet`/`AuthSheetContent`, `AuthContactStep`, `AuthMethodStep`, `AuthPasswordStep`, `AuthDeviceCheckStep`, `AuthRecoveryStep`, `AuthCodeStep`, `RegistrationSheetContent`) — again `nx-spa-step` stepping. Tactile keypad (`TactileKeypad` + `KeypadKey`) for PIN entry; `PhoneInput` + `PhoneSelectorContent` + `CountryFlagRow`; `VerificationCodeField`; `Calendar` + `DateSegmentField`; `Popup`/`PopupCard`; `SlidePager`; `Snackbar` + `SnackbarHost/Triggers/Examples`; `ProgressRing`/`ProgressIndicator`; `WalletOverview`/`wallet-balance-card`; chat (`ChatView`, `ConversationScreen`, `MessageBubble`, `MessageComposer`, `ChatListItem`, `ChatActivityCard`, `ThreadDateSeparator`).

### 6. Project logic layer
Actions: `syncVerificationCode`, `watchSystemColorScheme` (theme scheme watching belongs with the token layer — recreate as a small watcher action, don't scatter), `loadCountryFlags`. Formulas: `avatarColorFromName` (deterministic colour from string), `calendarGrid` (date grid generation). Keep these as named project formulas/actions — they are the reusable logic tier.

## Clean-room recreation order

1. **Theme first:** 550-property **Default** theme as foundation (primitives → semantic `--color--*`/`--ios--*`/`--rubies--*` aliases → component tokens). Tokens before components; alias tokens stay aliases.
2. **Page shell:** `sc-provider` root on HomePage; `stage` variable + splash/welcome/app conditional branches; `enterApp`/`finishSplash` workflows.
3. **Navigation primitive:** `nx-spa-step` (step/current-step + `spa` slot) — or replace with real routes if multi-page is acceptable; don't mix both navigation models.
4. **AppShell:** `SnackbarHost` (status header + feature content + navigation) > views by step; `AppNavigation` native buttons with fill/line icon pairs + `aria-current`.
5. **Atoms:** Button (Spark root + formula styling + left/right slots + spinner span), IconButton, Avatar/AvatarGroup, icons as paired line/fill components.
6. **Sheet system (one architecture):** controlled wrapper (RubiesBottomSheet pattern) + drag/snap internals from the full BottomSheet behind the same public API (`open/title/onOpenChange` plus snap/dismissible options).
7. **Fields & flows:** TextField/PhoneInput → VerificationCodeField + TactileKeypad → AuthSheet stepped flow → Chat/Money/Apps views → Popup/Snackbar systems.

## Anti-patterns in this export — do not copy

- Three bottom-sheet generations coexisting (`so-`, `Rubies`, full custom).
- Button attribute aliases duplicated (`disabled` + `isDisabled`, `label` + slot children) — pick the source library's names once (HeroUI: `isDisabled`/`isPending`…; affectUI: `disabled`/`loading`).
- Native `<button>` elements scattered in navigation/headers while atoms use `sc-button` — acceptable only as a recorded decision (app-nav owns its semantics), not by drift.
- SPA-step navigation recreating routing inside one page — powerful for app feel, but every view/screen state lives in variables; document the trade-off vs real routes.
- Placeholder page meta (`"My new Nordcraft project"`) left in a shipped export.
- Demo `so-*` wrappers (`so-heading-*`, `so-paragraph`) mixed with app components without a boundary — in clean recreation, demo scaffolding stays out of the app component set.
