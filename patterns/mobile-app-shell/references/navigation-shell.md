# Navigation shell

- **App navigation ≠ component Tabs.** Spark Tabs switch panels within a view (with tab semantics); bottom-tab app navigation switches destinations. Never fake app nav with Tabs semantics or vice versa — screen readers and keyboard models differ.
- **Hierarchy depth:** primary destinations reachable in ≤1 level from the shell; labels use user vocabulary, specific over generic ("Progress", "Library" beat "Home"/"More" umbrellas).
- **Back behaviour:** system/back gesture returns to the previous place; overlays (sheets/dialogs) intercept back first, then the page. A swipeable sheet and a back-swipe gesture on the same screen need an explicit disambiguation rule — record it in the extraction sheet.
- **State preservation:** switching shell destinations preserves scroll/form state where the product promises it; recreation losing typed input is a defect.
- **Wayfinding:** every screen answers where am I, where can I go, what's here, how do I get out. Never trap the user in a modal flow without an exit.
- **Sticky positioning:** bottom nav/CTAs stick within their scroll container and clear safe areas (`viewport-safe-areas.md`); content scrolls underneath translucent chrome only when legibility is verified.
