# Repository validation (Python 3.11+)

From a clean checkout, preferably inside a virtual environment:

```sh
python -m pip install -r scripts/requirements.txt
python -m unittest discover -s scripts -v
python scripts/check_paths.py
python scripts/check_skills.py
python scripts/check_routing.py
python scripts/check_neutrality.py
python scripts/check_fixtures.py
python scripts/check_provenance.py
```

The tests include intentionally invalid temporary repositories. Judge the suite by its final result, not individual negative-case diagnostics. These are repository checks, not Nordcraft runtime tests. Install the requirements before the checks in CI and include the unittest command as a separate step.

## Metadata and references

The first delimited YAML block in each pack's SKILL.md must have unique keys, nonempty name, kind, status and authority, plus a distinct subset of workflows A and B (only planning may have none). Adapter, pattern and planning directories have corresponding kinds. Legacy entries can omit version; supplied versions use major.minor.patch with an optional suffix. Optional use, exclusion, evidence, conflict and requirement lists contain nonempty strings. Compatibility is a mapping. Conditional references may be a list or named lists. Required and conditional files must exist, but only required skill edges participate in cycle detection. Relative paths resolve beside the declaring skill. A conditional placeholder like `references/parts/<part>.md` needs at least one matching document. Word ceilings remain 2200/1500 for skills/references.

Active docs include the router, README, pack documents, templates, benchmark specs, lessons and fixture documentation. Historical changelog, migration notes, result archives and worked examples are not scan roots. Concrete links into them are checked. Parameterized output paths are not concrete links.

## Provenance and fixtures

Stage additions, changes and deletions first. Run `python scripts/regen_provenance.py`, stage `manifests/provenance.json`, then run `python scripts/check_provenance.py`. Both commands select NUL-separated Git index paths except the manifest and hash the current working bytes. Avoid partially staged files. Ignored or untracked artifacts are not included. The checker never regenerates the manifest.

`python scripts/check_fixtures.py` checks JSON and manifest build identifiers and reports clipboard inventory separately. An empty collection is NOT EVALUATED, never a benchmark pass. Use `python scripts/check_fixtures.py --require-clipboard` to require at least one export with its build manifest. This checks inventory only, not round-trip validity or completeness. Benchmark pass/fail still requires the evidence specified in each benchmark.
