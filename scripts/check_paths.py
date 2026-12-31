#!/usr/bin/env python3
"""Check active engineering documents, not historical or generated output records."""
import re
from urllib.parse import unquote
from skill_metadata import ROOT, PACKS, FOLDERS, resolve

REQUIRED = ('WORKFLOW.md', 'README.md', 'templates/design-system-profile.md',
            'templates/confirmation-gate.md', 'benchmarks/01-routing.md',
            'benchmarks/02-clipboard.md', 'benchmarks/03-native-spark.md',
            'benchmarks/04-gauge.md', 'benchmarks/05-panel-slider.md')
TOKEN = re.compile(r'(?<![\w/.-])(?:' + '|'.join(FOLDERS) + r')/[\w./<>-]+')
LINK = re.compile(r'\]\(([^\s)]+)(?:\s+"[^"]*")?\)')
LOCAL = re.compile(r'`(references/[\w./-]+\.md)`')


def check(root):
    docs = {root / name for name in REQUIRED}
    for folder in (*PACKS, 'templates', 'benchmarks', 'lessons', 'fixtures'):
        docs.update((root / folder).rglob('*.md'))
    errors = []
    for doc in sorted(docs):
        rel = doc.relative_to(root).as_posix()
        if rel.startswith('benchmarks/results/'):
            continue
        if not doc.is_file():
            errors.append(f'Missing mandatory input {rel}')
            continue
        for line_no, line in enumerate(doc.read_text(encoding='utf-8').splitlines(), 1):
            paths = {m.rstrip('.,') for m in TOKEN.findall(line)}
            if doc.name == 'SKILL.md':
                paths.update(LOCAL.findall(line))
            for link in LINK.findall(line):
                if not re.match(r'^(?:[\w+.-]+:|/|#)', link):
                    paths.add(unquote(link.split('?', 1)[0]))
            for ref in sorted(paths):
                if '<' in ref or ref.endswith(('/', '-')) and ref + '*' in line:
                    continue
                try:
                    path = resolve(root, doc, ref)
                    if not path.exists():
                        raise ValueError(f'Missing {ref}')
                except ValueError as exc:
                    errors.append(f'{rel}:{line_no}: {exc}')
    print(f'active documentation: {len(errors)} failures')
    return errors


if __name__ == '__main__':
    errors = check(ROOT)
    for error in errors:
        print(error)
    raise SystemExit(int(bool(errors)))
