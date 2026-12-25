# Virtual keyboard & mobile inputs

- **Viewport shrinkage:** when the virtual keyboard opens, the visible viewport shrinks — footers/CTAs anchored to the visual bottom must not be covered. Decide per surface: resize layout, scroll the focused field into view, or lift the action bar above the keyboard. Test with the keyboard open, not just closed.
- **Focus scroll:** focusing an input scrolls it above the keyboard with the label and error affordance visible; page position must restore sensibly on blur.
- **No zoom-on-focus:** input font sizes below ~16px trigger auto-zoom on some mobile browsers; treat as a defect unless the profile explicitly accepts it.
- **Input modes:** numeric/decimal/tel/email inputs declare the right input mode so the correct keyboard appears; amounts follow `patterns/fintech/references/money-input.md` where applicable.
- **Sheets with inputs:** a bottom sheet containing a form must remain usable with the keyboard open (scroll-area inside the sheet, submit reachable); verify, don't assume.
- **Undo over confirmation:** mobile slips are frequent — prefer undo for reversible actions; reserve modal confirmation for genuinely destructive/irreversible ones.
