# Release checklist — <asset> v<x.y.z>

## Before tagging
- [ ] Manifest complete and accurate (dependencies, tokens, install order, verification level is honest — example/demo manifests must not claim L5)
- [ ] Payload is the **editor-saved export** (golden loop done), not a hand-edited generation
- [ ] Verification report at claimed level (L5 for production-verified label)
- [ ] CHANGELOG entry (BREAKING: prefix + migration notes if major)
- [ ] Token changes listed (added/renamed/removed; theme-name assumptions stated)
- [ ] Licence/source notices preserved (upstream MIT attribution where applicable)
- [ ] Compatibility noted: editor build(s) tested, Spark package version tested
- [ ] Upgrade behaviour tested (re-paste over customised install) or explicitly marked untested

## Tag & publish
- [ ] Version bump correct (patch/minor/major per governance semver table)
- [ ] Git tag `asset@x.y.z` (or registry release tag) created
- [ ] Registry index/manifests updated; superseded versions marked
- [ ] Deprecations announced with replacement + removal timeline (if any)

## After release
- [ ] Install smoke-test in a clean project (tokens → dependencies → asset order)
- [ ] Docs/example pages updated and rendering the production component
