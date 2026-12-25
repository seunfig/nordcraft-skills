#!/usr/bin/env python3
"""Check that repo-relative paths cited in router-facing files exist.

Scans Markdown for tokens starting with skills/, adapters/, templates/,
examples/, benchmarks/, manifests/, scripts/, patterns/, planning/ and
reports any that do not resolve. Run from the repo root:

    python3 scripts/check_paths.py

Exits 1 on any missing path. MIGRATION.md is excluded: it intentionally
cites future target paths that do not exist yet.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCAN = [
    "WORKFLOW.md",
    "README.md",
    # CHANGELOG.md excluded: historical entries legitimately cite retired paths.
    "templates/design-system-profile.md",
    "templates/confirmation-gate.md",
    "benchmarks/01-routing.md",
]
PREFIXES = ("skills/", "adapters/", "templates/", "examples/", "benchmarks/",
            "manifests/", "scripts/", "patterns/", "planning/")
PATTERN = re.compile(r"(?:skills|adapters|templates|examples|benchmarks|manifests|scripts|patterns|planning)/[A-Za-z0-9_./<>\-]+")

def main() -> int:
    missing = []
    for rel in SCAN:
        path = ROOT / rel
        if not path.exists():
            continue
        for hit in PATTERN.findall(path.read_text(encoding="utf-8")):
            hit = hit.rstrip(".,;:)>`")
            if "<" in hit:  # templated path such as fixtures/<build>/ — skip
                continue
            if not (ROOT / hit).exists():
                missing.append((rel, hit))
    for rel, hit in missing:
        print(f"MISSING  {rel}  ->  {hit}")
    print(f"checked {len(SCAN)} files, {len(missing)} missing")
    return 1 if missing else 0

if __name__ == "__main__":
    sys.exit(main())
