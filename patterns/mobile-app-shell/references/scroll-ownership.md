# Scroll ownership

Exactly one scroller per region; ambiguity is the bug.

- **Overlay content scrolls in its scroll-area part** (`sc-dialog-scroll-area`, `sc-bottom-sheet-scroll-area`, etc. per the Spark reference), never by scrolling the Content root. Modal mode prevents outside scrolling — verify the provider is present and modals register/unregister correctly.
- **Nested scroll:** a list inside a sheet inside a page needs an explicit owner per region; inner scrollers must not chain-scroll the page unexpectedly, and page scroll must not hijack sheet drags (gesture conflicts — see `navigation-shell.md`).
- **Sticky chrome:** sticky headers/footers reserve layout space; prefer scroll-edge fade/mask only where floating chrome actually overlaps content — no decorative 1px dividers under sticky bars.
- **Pull-to-refresh / overscroll:** decide per surface whether refresh-on-pull exists; the browser's native pull behaviour must never conflict with sheet drag-to-dismiss on the same gesture path.
- **Focus restoration:** after an overlay closes, focus returns to the trigger (runtime check, not a screenshot claim).
