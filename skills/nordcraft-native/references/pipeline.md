> Extracted verbatim from `skills/nordcraft-design-system/SKILL.md (baseline)` at baseline `v0.0.0-baseline` during the Phase 2 split. Edit here going forward.

## 7. The Product Design → Nordcraft Pipeline (Layers Framework & OOUX)

When translating product architecture (from `layers-skills` or design sessions) into Nordcraft:

### 1. State-Driven Slot Morphology (Eliminating OOUX UI Bugs)
Never allow stateful financial objects (such as `PaymentRequest` or `SettledReceipt`) to shapeshift. Bind their Layer 5 state machine directly to Nordcraft component slots:
- **`Pending` State**: `components/FlexMessage` mounts `bodyBlock` (tabular amount in **Inter Display with 'tnum'** + memo) and `footerBlock` with dual horizontal `components/BoxButton` (`Decline` vs `Pay ₦{amount}`).
- **`Authorizing` State**: All action buttons freeze/disable; `components/ProgressIndicator` (`linear 4px`) displays an amber clearing track to prevent double-debiting.
- **`Settled` State**: The card permanently transforms into an immutable `SettledReceipt`. Action buttons are destroyed and replaced with transaction reference metadata and the emoji reaction tray.

### 2. The 3-Layer Spatial Stack in Nordcraft Compositions
- **Layer 1: Base Shell (`components/AppShell`)**: Houses `components/BottomNav` (height `83px`: `49px` bar + `34px` safe area), `AccountStrip`, and universal context providers.
- **Layer 2: Full-Flex Viewports (`components/ViewChatHome`, `components/ViewChatThread`)**: 100% fluid view surfaces mounted inside `AppShell.contentSlot`. Uses native back (`‹`) and preserves conversation context.
- **Layer 3: Sub Window Task Sheets (`components/Sheet`)**: Detached 85% modal sheets (`SheetSendMoney`, `SheetAuthFlow`) floating over dimmed overlays. Driven by `actions/sheetControl` (scroll lock) and `actions/sheetDrag` (threshold > 96px). **Strict rule: Never stack Modal-on-Modal**—multi-step tasks transition horizontally within the same Sheet body.

---

