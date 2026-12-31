#!/usr/bin/env python3
"""Check both reference types; only unconditional requirements constrain load order."""
from graphlib import CycleError, TopologicalSorter
import re
from skill_metadata import ROOT, catalog, resolve


def check(root):
    records, errors = catalog(root)
    graph = {key: set() for key in records}
    for key, meta in records.items():
        groups = meta.get('conditional_references', [])
        optional = [v for values in groups.values() for v in values] if isinstance(groups, dict) else groups
        for required, refs in [(True, meta.get('requires', [])), (False, optional)]:
            for ref in refs:
                try:
                    path = resolve(root, root / key, ref)
                    if not required and re.fullmatch(r'<[\w-]+>\.md', path.name):
                        if not any(p.is_file() for p in path.parent.glob('*.md')):
                            raise ValueError(f'Empty reference family {ref}')
                        continue
                    if not path.is_file():
                        raise ValueError(f'Missing reference {ref}')
                    if path.name == 'SKILL.md':
                        dest = path.relative_to(root).as_posix()
                        if dest not in records:
                            raise ValueError(f'Unknown skill {dest}')
                        if required:
                            graph[key].add(dest)
                except ValueError as exc:
                    errors.append(f'{key}: {exc}')
    try:
        TopologicalSorter(graph).prepare()
    except CycleError as exc:
        errors.append('Required dependency cycle: ' + ' -> '.join(exc.args[1]))
    print(f'routing: {len(records)} skills, {sum(map(len, graph.values()))} required edges, {len(errors)} failures')
    return errors


if __name__ == '__main__':
    errors = check(ROOT)
    for error in errors:
        print(error)
    raise SystemExit(int(bool(errors)))
