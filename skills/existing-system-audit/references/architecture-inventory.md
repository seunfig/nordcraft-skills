# Architecture inventory — what to map before judging anything

Record from the live project (exports corroborate; editor state decides):

- **Component census:** every component → behaviour class (native / spark / spark-composite / custom / deferred), public attrs/events/slots, consumers (instance search), internal state/workflows.
- **Wrapper anatomy:** thin 1:1 part wrappers vs thick composites vs raw primitives in pages. Note button strategy per family (embedded `sc-button` / native+context-consumption / plain native) — see `spark-alignment.md`.
- **Context surface:** every exposed formula/workflow (provider key + formula key), every subscriber. Flag: random-ID keys duplicated by named copies, subscribers pointing at keys that no longer resolve, exposed-but-unused definitions, orphaned label/helper nodes.
- **ID generation forms:** search variable initializers for ID calls. Known forms: built-in `Id` direct (spike-verified), package-qualified `uuid` with `"package":"sparkcore"` (official-docs production pattern), bare unqualified `uuid` (**invalid** — documented failure), explicit consumer-supplied `id` attributes (Medusa pattern — no generation at all).
- **Tokens/themes:** container structure as observed (e.g. single `Default` with internal variants vs separate themes), property-definition census, hardcodes where tokens exist, contrast pairs per variant.
- **Packages:** manifest commits, `sc-version` display, part/formula inventory vs the v1.5.0 reference. No semver in manifests — record commits.
- **Provider:** `sc-provider` present and correctly wrapping? custom modal registrations leaking?
- **Docs/showcase:** catalogue pages built from live components or divergent copies?

Output feeds the profile draft and the alignment matrix. Counts matter: exposed-formula totals, duplicate pairs, subscriber lists — evidence, not impressions.
