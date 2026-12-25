#!/usr/bin/env python3
"""Validate clipboard fixtures: every fixtures/**/*.json must parse, and
each fixture directory carrying a manifest.json must declare an editor
build. Run: python3 scripts/check_fixtures.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "fixtures"

def main():
    failures = []
    files = sorted(FIXTURES.rglob("*.json")) if FIXTURES.exists() else []
    for f in files:
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except Exception as exc:
            failures.append(f"INVALID JSON {f.relative_to(ROOT)}: {exc}")
            continue
        if f.name == "manifest.json":
            meta = data if isinstance(data, dict) else {}
            if not (meta.get("editorBuild") or meta.get("editor_build")):
                failures.append(f"MISSING editorBuild in {f.relative_to(ROOT)}")
    for f in failures:
        print(f)
    print(f"fixtures: {len(files)} json file(s), {len(failures)} failures")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
