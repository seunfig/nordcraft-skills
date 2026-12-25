# Provider setup

- **`sc-provider` is a required Spark Core wrapper** around the whole app (place the app in its default slot). It manages modal/overlay behaviour and scroll prevention and exposes: `registerModal`/`unregisterModal` workflows (unique id required; ≥1 registered modal prevents page scrolling), `openModals` formula, `scrollbarCorrection` (padding on `<body>` while scroll is locked, avoiding layout shift), and device formulas (`isIphone`/`isAndroid`/`isIpad`).
- Docs do not specify the exact scroll-lock CSS mechanism — do not assert one; verify behaviour live (open a modal dialog, confirm background scroll locked and released on close, no layout shift).
- **Wrapping the provider** in a project component (commonly `app-provider`) is a *project convention* from worked examples (`examples/spark-one/`), not a Spark requirement. Adopt it only if the profile's wrapper policy selects it; the requirement is that `sc-provider` wraps the app.
- **Toast** has its own provider (`sc-toast-provider` inside the portal/region structure) — set it up only when Toast enters an approved batch; trigger via the `showToast` context from anywhere.
- Custom modal registration without primitives: register with unique ids and unregister on teardown; leaked registrations leaving scroll locked are a known historical bug class — test remount/close paths.
