#!/usr/bin/env python3
"""Check shared metadata schema and enforce existing word budgets."""
from skill_metadata import ROOT, PACKS, catalog


def check(root):
    records, problems = catalog(root)
    refs = [p for family in PACKS for p in (root / family).glob('*/references/**/*.md')]
    for path in [*(root / key for key in records), *refs]:
        limit = 2200 if path.relative_to(root).as_posix() in records else 1500
        n = len(path.read_text(encoding='utf-8').split())
        if n > limit:
            problems.append(f'OVERSIZE {path.relative_to(root)}: {n} > {limit} words')
    print(f'checked {len(records)} skills, {len(refs)} references, {len(problems)} failures')
    return problems


if __name__ == '__main__':
    errors = check(ROOT)
    for error in errors:
        print(error)
    raise SystemExit(int(bool(errors)))
