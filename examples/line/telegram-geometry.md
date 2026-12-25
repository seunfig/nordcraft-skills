> Worked example extracted from baseline native skill §8. Project-specific geometry — apply only via an approved profile/example opt-in.

## 8. Telegram iOS Conversational Stream Geometry & Spec

When building conversational inboxes, feed streams, and chat threads:

### 1. The 78px / 76px Row Formula (Figma 6806:19022 & 6801:17401)
- **Row Height**: Exact `78px` with `display: flex; align-items: center; padding: 0 16px;`.
- **Avatar Geometry**: `54×54px` circle (`border-radius: 50%`) with `10×10px` online status dot (`#34C759`) placed at `bottom: 1px; right: 1px; border: 2px solid var(--color--surface);`.
- **Divider Inset Rule**: Every separator divider must use `margin-left: 76px; height: 0.5px; background: var(--color--border-subtle);`. The separator line **never cuts beneath the avatar**, preserving vertical rhythm.
- **Stories / Quick-Payee Carousel**: Height `96px`, horizontal scroll with `12px` snap gaps. Payee avatars are wrapped in a `2.5px` linear gradient ring (`linear-gradient(135deg, #00C770, #00A6FA)`).
- **Search Capsule**: Height `36px`, `border-radius: 10px`, `background: rgba(118, 118, 128, 0.12)`, padding `0 10px`, with `components/Icon` (`search-2-fill`).
- **Asymmetric Speech Bubbles**:
  - Incoming: `border-radius: 18px 18px 18px 4px; background: var(--color--surface); border: 0.5px solid rgba(0,0,0,0.06);`.
  - Outgoing: `border-radius: 18px 18px 4px 18px; background: #E1F7CB;` (or brand tint `#EBF5FF`).

---

