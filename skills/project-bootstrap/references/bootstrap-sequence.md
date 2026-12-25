# Bootstrap sequence (ordered steps with verification)

0. **Preconditions** — execution agreement approved; project/branch confirmed; capability preflight current; blank-checks baseline recorded (screenshots where possible).
1. **Themes** — create/confirm the profile's exact theme names (never assume `Light`/`Dark` exist or should). Verify switching changes token values.
2. **Fonts** — add families/weights the profile specifies via the project's font mechanism; render a specimen with distinguishable glyphs per weight in each theme. Fallback rendering = step failure, fix delivery before tokens.
3. **Token foundations** — harvest raw values from the pinned source across several components (never impose a generic scale); create foundation tier, then semantic aliases under the profile namespace. Workflow A: `css-variables` payload, tokens before components. Workflow B: theme editing via built-in theme skill. Record contrast pairs as *estimated* until rendered measurement exists.
4. **Spark package** — if absent, install from the packages section (search "Spark Core"). Verify: `sc-version` displayed value, package manifest/version evidence, and actual part/formula inventory vs the v1.5.0 reference. Label mismatch = recorded unknown with a compatibility decision before overlays are built.
5. **Provider** — wrap app root in `sc-provider` (see `provider-setup.md`); validate; confirm no regressions on existing pages.
6. **Pilot component** — per `pilot-component.md`; exit via golden loop at the claimed level.
7. **Showcase seed** — per `showcase-docs.md`; foundations gallery live from real tokens.
8. **Checkpoint report** — diff vs blank baseline (files, themes, tokens, package), verification levels claimed with evidence links, open items. Next batch needs its own gate.
