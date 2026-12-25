# Preservation rules

Default posture for an existing system: **freeze what consumers depend on.**

- **Public APIs frozen** — attribute/event/slot names, defaults, and payloads change only with a consumer inventory (instance search across the project), a migration note, and explicit approval.
- **Tokens frozen** — names, values, and theme structures stay unless a batch proves a defect (e.g. contrast failure) and inventories downstream impact. A single component's finding never silently rewrites a shared token (the 01A-01 Badge precedent: register, don't recolour).
- **Theme structure as observed** — internal variants inside one container, separate themes, or mixed: record exactly; "normalise to Light/Dark" is a migration batch, never an audit assumption.
- **Wrapper conventions respected during migration** — new work in untouched families follows existing conventions; touched families move to the aligned pattern behind their gate. Mixed states are expected mid-optimisation and documented in the profile.
- **Package pins frozen** — no upgrades inside optimisation batches (recorded as separate decisions with compatibility checks; installed label vs content mismatches are findings, not upgrade prompts).
- **Examples opt-in only** — recipes from other projects (Spark One, Rubies, Medusa, official docs) inform alignment options; they never override this project's profile or proven behaviour.
- **Evidence over assertion** — a component that passes validation and renders correctly is "preserved" even if its pattern differs from the newest recommendation; optimisation batches must beat that baseline with regression evidence, not preference.
