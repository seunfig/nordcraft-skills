#!/usr/bin/env python3
"""Verify the tracked working tree against the recorded inventory without rewriting it."""
from provenance import ROOT, MANIFEST, load, snapshot


def check(root):
    rows = load(root).get('files')
    if not isinstance(rows, list):
        raise ValueError('Missing files list in ' + MANIFEST)
    errors, recorded = [], {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get('path'), str):
            errors.append('INVALID manifest entry')
            continue
        key = row['path']
        if key in recorded:
            errors.append(f'DUPLICATE {key!r}')
        recorded[key] = row
    current = snapshot(root)
    for row in current:
        key = row['path']
        old = recorded.pop(key, None)
        if old is None:
            errors.append(f'UNRECORDED {key!r}')
        elif type(old.get('bytes')) is not int or any(old.get(k) != v for k, v in row.items()):
            errors.append(f'DRIFT {key!r}')
    errors.extend(f'STALE ENTRY {key!r}' for key in sorted(recorded))
    return len(current), errors


if __name__ == '__main__':
    try:
        count, failures = check(ROOT)
    except (OSError, ValueError) as exc:
        raise SystemExit(str(exc))
    for failure in failures:
        print(failure)
    print(f'provenance: {count} tracked files excluding manifest, {len(failures)} failures')
    raise SystemExit(int(bool(failures)))
