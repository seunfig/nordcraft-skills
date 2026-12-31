"""One file policy for both provenance commands: index names, current bytes."""
import hashlib
import json
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = 'manifests/provenance.json'


def snapshot(root):
    names = subprocess.check_output(['git', 'ls-files', '--cached', '-z'], cwd=root)
    entries = []
    for name in sorted(set(filter(None, names.split(b'\0')))):
        rel = os.fsdecode(name)
        if rel == MANIFEST:
            continue
        path = root / rel
        if path.is_symlink():
            data = os.fsencode(os.readlink(path))
        elif path.resolve().is_relative_to(root) and path.is_file():
            data = path.read_bytes()
        else:
            raise ValueError(f'Missing tracked file {rel!r}; stage deletions before regenerating')
        entries.append(dict(path=rel, sha256=hashlib.sha256(data).hexdigest(), bytes=len(data)))
    return entries


def load(root):
    data = json.loads((root / MANIFEST).read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        raise ValueError('Expected an object in ' + MANIFEST)
    return data
