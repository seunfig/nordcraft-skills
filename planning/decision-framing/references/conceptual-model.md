# Conceptual model — the load-bearing layer

Define the product's objects, relationships, states, and vocabulary **independently of any interface**. This is the most neglected layer and the one whose weakness propagates everywhere (mismatched system/user language almost always roots here, not on the surface).

Decisions to surface and capture:

- **Objects:** what exists, its identity, lifecycle, and who acts on it.
- **Relationships & temporality:** belonging now vs at a point in time; what a group means as membership changes.
- **States incl. intermediate ones:** saving/processing/pending-approval are *model* states — name the full lifecycle per object, including terminal states and reversals.
- **Deletion semantics:** archive vs trash vs hard vs regulatory delete — state which, implemented consequences follow.
- **History:** what must remain knowable later, and for how long.
- **Failure modes to check (OOUX):** *shapeshifter* (one object, many forms), *masked* (different objects look identical), *broken* (data/actions scattered, unlinked), *isolated* (objects without visible relationships). Each has a model-level fix; surface styling only treats symptoms.

**Output:** object/state/relationship list in domain vocabulary (`domain-vocabulary.md`) — becomes extraction-sheet fields and component/page boundaries in the build workflow.
