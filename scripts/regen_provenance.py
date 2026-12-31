#!/usr/bin/env python3
"""Stage additions/deletions before running. Retain all non-inventory metadata."""
import json
from provenance import ROOT, MANIFEST, load, snapshot


def regenerate(root):
    path = root / MANIFEST
    meta = load(root) if path.exists() else {}
    meta['files'] = snapshot(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(meta, indent=2) + '\n').encode('utf-8'))
    return len(meta['files'])


if __name__ == '__main__':
    print(f'{regenerate(ROOT)} tracked files hashed; stage {MANIFEST} before committing')
