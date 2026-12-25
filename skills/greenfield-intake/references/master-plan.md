# Master plan — top-level structure for a blank-project build

Produce this after intake, before the first gate. One document, decision-dense, no filler. Sections:

1. **Product frame** — one-sentence purpose, primary users, top journeys, non-goals.
2. **Conceptual model (summary)** — core objects, relationships, lifecycles/states incl. intermediate states, deletion/history semantics (from decision-framing inputs; flag open questions).
3. **Site/app structure** — sitemap/routes, navigation model (global/local/utility), content types. Depth and labelling decisions explicit.
4. **Data & platform needs** — APIs, auth, storage, external services; unknowns named (they gate later batches, not the pilot).
5. **Design-system profile (summary)** — source + pin, licence, adapter, token namespace, exact theme names, prefix, fonts/icons/motion, behaviour reference, wrapper policy, pattern opt-ins, approved deviations.
6. **Token plan** — foundation harvest → semantic tier → component-local; theme mapping; contrast pairs to verify.
7. **Component inventory** — every planned component: behaviour class (native/spark/spark-composite/custom/deferred), dependencies, source recipe reference. Deferred items carry the missing evidence named.
8. **Batch roadmap** — dependency-ordered batches (foundations → pilot → primitives → composites → blocks/pages → docs), each with: scope, workflow A/B, verification target + evidence needed, exit criteria. First batch is always bootstrap + one pilot component.
9. **Risks & open questions** — version mismatches (Spark reference vs installed), licence unknowns, unsupported behaviours, evidence the user must supply (recordings, exports, screenshots).
10. **Decisions needed from user** — numbered, each with options + recommendation. The plan is not approved until these are answered or explicitly deferred.

Quality rules: foundations before surface; no batch starts on an unstable lower layer; every later batch lists its dependencies as *released assets only*; estimates are ranges with assumptions, never point promises.
