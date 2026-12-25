# Showcase & documentation seed (governance layer 7)

Documentation is built from the first release and grown per family — from **live production components**, never duplicate demo implementations.

Seed contents at bootstrap:
- **Foundations gallery:** colour tiers with contrast pairs, type scale specimens (each weight rendered), spacing/radius/elevation tokens, motion tokens.
- **Component catalogue:** one live instance per released component with its states/variants exercised (size×variant matrix where applicable), props listed as built.
- **Accessibility notes** per component: keyboard behaviour, focus handling, known limits (honest labelling — e.g. screenshot-only evidence).

Growth rule: a component is "documented" only when its catalogue entry renders the real component; placeholder/dummy implementations in docs are defects. Keep docs namespaced per the profile (`docs-*` convention from governance naming, if the profile adopts it) so they never collide with product components.
