> Worked example extracted from baseline native skill §9. Project-specific pattern — apply only via an approved profile/example opt-in.

## 9. The "Two-Chamber" Fintech Architecture (Ambient Stream vs. Institutional Vault)

### 1. Deep Ink (`#181F1F`) Standard
Never use pure black (`#000000` / `#111111`) for primary text or dark UI surfaces. Use **Deep Ink (`#181F1F`)** to eliminate visual harshness and establish high-end editorial warmth.

### 2. The Two-Chamber Engine
- **Ambient Chamber (The Stream)**: Paced for conversation velocity (Telegram + Monzo). Fast, approachable, soft speech bubbles, optimistic updates.
- **Vault Chamber (The Settlement Sheet)**: Activated during authorization (`SheetPINConfirm`, `SheetSendMoney`). Fortified aesthetic (Solflare + Emil Kowalski):
  - **Tactile Keypad**: Keypad targets must be circular `64×64px` buttons (exceeding WCAG AAA 48px). Tap response occurs in `<30ms` with `transform: scale(0.95); transition: transform 60ms ease;`.
  - **Doherty Threshold**: Sub-400ms state transitions. Immediate optimistic feedback on payment initiation.
  - **Error Physics**: On PIN mismatch, trigger a spring-damped horizontal shake animation (`±8px` across `320ms`) on the indicator dots rather than a blocking browser dialog.
  - **Color Independence**: Every transaction state pairs color with a MingCute icon and explicit text label (`[#00C770] + check-circle-fill + "Settled"`).


