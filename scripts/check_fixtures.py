#!/usr/bin/env python3
"""Fixture structural integrity and inventory; not a runtime benchmark runner."""
import argparse
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check(root, require=False):
    base = root / 'fixtures'
    files = sorted(base.rglob('*.json'))
    errors, builds, exports = [], set(), []
    for path in files:
        try:
            data = json.loads(path.read_text(encoding='utf-8'))
        except ValueError as exc:
            errors.append(f'Invalid JSON {path.relative_to(root)}: {exc}')
            continue
        if path.name == 'manifest.json':
            build = (data.get('editorBuild') or data.get('editor_build')) if isinstance(data, dict) else None
            if not isinstance(build, (str, int)) or isinstance(build, bool) or not build or not str(build).strip():
                errors.append(f'Missing editorBuild in {path.relative_to(root)}')
            else:
                builds.add(path.parent)
        elif path.is_relative_to(base / 'clipboard'):
            exports.append(path)
    for path in exports:
        if path.parent not in builds:
            errors.append(f'Missing valid sibling manifest for {path.relative_to(root)}')
    if require and not exports:
        errors.append('Required clipboard exports missing')
    state = 'FAILED' if errors else 'PRESENT' if exports else 'NOT EVALUATED'
    report = (f'Clipboard fixtures (02): {state}; {len(exports)} export(s), {len(files)} JSON file(s). '
              'Benchmark execution: NOT RUN by this job. Inventory is not runtime evidence.')
    return report, errors


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--require-clipboard', action='store_true', help='Fail on empty clipboard inventory')
    report, errors = check(ROOT, parser.parse_args().require_clipboard)
    print(report)
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as summary:
            print(report, file=summary)
    for error in errors:
        print(error)
    raise SystemExit(int(bool(errors)))
