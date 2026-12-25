---
name: nordcraft-registry
description: >-
  Package, version, verify and distribute Nordcraft design-system assets: dependency manifests,
  editor-saved clipboard exports as installable artifacts, compatibility fixtures, validation
  levels L1-L5, release/upgrade rules, and the two-repository model (skills knowledge repo vs.
  asset registry repo). Use when releasing a component/block/token set, writing a manifest,
  deciding whether an asset is production-verified, planning upgrades, or structuring a
  reusable Nordcraft component library. Governance/layers/tokens live in
  `nordcraft-governance`; paste grammar in `nordcraft`; behaviour in
  `spark-core-nordcraft`.
status: candidate
workflows: [A, B]
---

# Nordcraft Registry — packaging, verification, distribution

Paste JSON is this ecosystem's distribution format (the shadcn-like layer): portable, reviewable, editable after install. It is **not** the authoring format of choice inside the editor — author natively, verify in the editor, then distribute the *editor-saved* export. This skill governs everything between a verified component and a reusable library.

## Two-repository model

- **Skills/knowledge repo** (e.g. `seunfig/nordcraft-skills`): methodology and references — `nordcraft`, `spark-core-nordcraft`, `affectui-to-nordcraft`, governance/registry skills, docs, golden examples, validators. No component assets.
- **Asset registry repo** (e.g. `affectui-nordcraft`): the distributable library — foundations, components, patterns, blocks, examples, manifests, verification records, migrations, releases. This is what other projects install from.

Never mix the two: skills tell agents *how*; the registry holds *what was verified*.

## Asset directory layout

One directory per asset, identical shape:

```
button/
├── README.md            # purpose, when to use / not, quick start
├── source-reference.md  # upstream source (affectUI classic slug, registry URL, licence)
├── extraction-sheet.md  # decisions + deviations (see affectui-to-nordcraft)
├── manifest.json        # dependency/version contract (below)
├── component.json       # the editor-saved clipboard export (installable artifact)
├── examples.json        # node-tree exports composing the component (or [] )
├── verification.md      # validation level reached, checks run, dates, editor build
└── CHANGELOG.md
```

Registry root: `foundations/ components/ patterns/ blocks/ examples/ manifests/ verification/ migrations/ releases/` plus `LICENSE` and `THIRD-PARTY-NOTICES` (preserve upstream MIT notices for adapted free source).

## Dependency manifest (`manifest.json`)

Every released asset ships a manifest **separate from the payload** (payloads stay clean editor JSON). The example below is **illustrative only — not a verified release** (note its L1 level):

```json
{
  "name": "affect-button",
  "version": "1.0.0",
  "category": "action",
  "source": {"library": "affectUI", "style": "classic", "slug": "button", "licence": "MIT (verify per item)"},
  "behaviour": "native | spark-core",
  "requires": {
    "packages": [{"name": "sparkcore", "testedVersion": "1.5.0"}],
    "provider": "sc-provider (via app-provider)",
    "components": ["affect-internal-spinner"],
    "tokens": ["--aui-surface", "--aui-ink", "--aui-border", "--aui-danger", "..."],
    "formulas": [], "actions": []
  },
  "install": {"order": "after foundations/tokens", "mode": "files", "destination": "components/affect-button"},
  "verification": {"level": "L1", "editorBuild": "not yet verified", "date": "2026-12-23"},
  "deviations": ["width-morph approximated with CSS transition (see extraction sheet)"],
  "supersedes": null
}
```

An individually valid paste whose dependencies are missing is a broken install — the manifest is what makes installation order and prerequisites explicit. Drafts/unverified assets live outside release directories and are labelled as such. **Native vs Spark manifests differ**: a native asset sets `"behaviour": "native"` and drops the `packages`/`provider` requirements (its dependencies are tokens/formulas/actions only); a Spark-backed asset keeps them. Never ship a blended manifest that lists Spark requirements for a native component (or omits them for a Spark one).

## Validation levels

Moved to the `nordcraft-verification` skill (`skills/nordcraft-verification/references/levels.md`) in Phase 2 — levels, evidence paths per workflow, and claim discipline live there. Releases still record the level reached per asset in its manifest.

## Compatibility fixtures (editor-drift early warning)

Clipboard envelopes are editor-observed, not a guaranteed public standard. Keep a small golden fixture set, re-verified per editor build: simple component · component with attributes · with events · with slots · repeating component · conditional variant · context provider · context consumer · Spark-backed component · component with motion · theme variables · node composition. When the editor changes, diff fixtures first — that localises envelope drift instead of debugging the whole library. Fixtures live with the skills/knowledge repo or the registry's `verification/` folder, versioned by editor build.

## Releases and upgrades

- Follow the semver policy in `nordcraft-governance` (patch/minor/major per change class; `BREAKING:` changelog entries; migration guides for majors).
- Each release: assets + manifests + changelog + token-change list + compatibility notes (editor builds tested, Spark package version tested).
- **Upgrade semantics are empirical, not assumed:** before promising in-place upgrades, test what re-pasting over a customised installed component does (preserve consumer customisations vs overwrite). Until tested, instruct: review diff, paste into a copy, re-apply customisations. Deprecated items remain functional for at least one minor cycle.
- Theme compatibility: token pastes must match the approved profile's exact theme names and namespace. For projects whose themes differ from the source's, ship a mapping guide (theme-name + token-alias mapping) rather than assuming structural identity.

## Authoring workflow selection

There is no standing preference. The implementation workflow (A clipboard JSON or B native `.nc`) is chosen explicitly per batch at the confirmation gate in `WORKFLOW.md`; this skill governs only how verified results are packaged. The released artifact is always the editor-saved export, verified at the claimed level.

## The golden loop (quality backbone)

Generate/author via the approved workflow (A paste or B native build) → test live → **copy editor-saved export back** → diff against the generated payload → fix envelope/shape at the source (skill or generator) → store the verified export as the release artifact + fixture. Skills improve from this evidence; assumptions that survive two failed pastes are drift — log them, don't work around them silently.

## Never ship

- An asset without a manifest, or a manifest claiming dependencies/levels that weren't checked.
- A "production-verified" label below L5.
- Pro/commercial-licensed source (or reconstructions of it) in an open registry — only items whose licence is verified approved-open-source **for that source** (affectUI free MIT; HeroUI Apache-2.0 core at the pinned revision; Arc per-item), with licence text/notices preserved and modifications marked.
- Truncated or hand-edited clipboard payloads presented as editor-verified exports.
- Silent breaking changes (renamed attributes, changed payloads, removed slots) without a major bump + migration note.
