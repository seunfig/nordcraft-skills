#!/usr/bin/env python3
"""Regenerate manifests/provenance.json from tracked + untracked files.

Hashes every file under the repo root except .git/ and the manifest
itself. Preserves the manifest's baseline/note metadata fields.
Run: python3 scripts/regen_provenance.py
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "manifests/provenance.json"

def main():
    meta = {}
    if MANIFEST.exists():
        meta = json.loads(MANIFEST.read_text())
    entries = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(".git/") or rel == "manifests/provenance.json":
            continue
        data = path.read_bytes()
        entries.append({"path": rel, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)})
    meta["files"] = entries
    MANIFEST.write_text(json.dumps(meta, indent=2) + "\n")
    print(f"{len(entries)} files hashed")

if __name__ == "__main__":
    main()
