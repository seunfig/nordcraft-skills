#!/usr/bin/env python3
"""Verify manifests/provenance.json matches the working tree.

Every tracked file except the manifest itself must have an entry whose
sha256 and byte size match the current content. Run BEFORE committing
(after regenerating the manifest). Exits 1 on drift.

Regenerate: python3 scripts/regen_provenance.py
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def main():
    manifest_path = ROOT / "manifests/provenance.json"
    if not manifest_path.exists():
        print("MISSING manifests/provenance.json")
        return 1
    entries = {e["path"]: e for e in json.loads(manifest_path.read_text())["files"]}
    tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    failures = []
    for rel in tracked:
        if rel == "manifests/provenance.json":
            continue
        data = (ROOT / rel).read_bytes()
        entry = entries.get(rel)
        if entry is None:
            failures.append(f"UNRECORDED {rel}")
        elif entry["sha256"] != hashlib.sha256(data).hexdigest() or entry["bytes"] != len(data):
            failures.append(f"DRIFT {rel}")
    for rel in entries:
        if rel not in tracked:
            failures.append(f"STALE ENTRY {rel}")
    for f in failures:
        print(f)
    print(f"provenance: {len(tracked)} tracked files, {len(failures)} failures")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
