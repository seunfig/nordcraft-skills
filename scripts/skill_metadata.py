"""Shared frontmatter schema and repository-relative path rules."""
from pathlib import Path
import re
import yaml

ROOT = Path(__file__).resolve().parents[1]
PACKS = ('skills', 'adapters', 'patterns', 'planning')
FOLDERS = (*PACKS, 'templates', 'examples', 'scripts', 'manifests', 'benchmarks', 'fixtures', 'lessons')


class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep=deep)
        if len(result) != len(node.value):
            raise ValueError('Duplicate metadata key')
        return result


def strings(value):
    return isinstance(value, list) and all(isinstance(v, str) and v.strip() for v in value)


def parse(text, family):
    lines = text.splitlines()
    if not lines or lines[0] != '---' or '---' not in lines[1:]:
        raise ValueError('Missing or unclosed frontmatter')
    header = '\n'.join(lines[1:lines.index('---', 1)])
    meta = yaml.load(header, Loader=UniqueLoader)
    if not isinstance(meta, dict):
        raise ValueError('Expected metadata mapping')
    for field in ('name', 'kind', 'authority', 'status'):
        if not isinstance(meta.get(field), str) or not meta[field].strip():
            raise ValueError(f'Missing or invalid {field}')
    kind = {'patterns': 'pattern', 'adapters': 'adapter', 'planning': 'planning'}.get(family)
    if kind and meta['kind'] != kind:
        raise ValueError(f'Expected kind {kind}')
    if 'version' in meta and not re.fullmatch(r'\d+\.\d+\.\d+(?:[-+][\w.+-]+)?', str(meta['version'])):
        raise ValueError('Invalid version')
    flows = meta.get('workflows')
    if (not strings(flows) or len(set(flows)) != len(flows) or set(flows) - {'A', 'B'}
            or (not flows and meta['kind'] != 'planning')):
        raise ValueError('Bad workflows: expected A and/or B; only planning permits []')
    for key in ('requires', 'conflicts_with', 'use_when', 'do_not_use_when', 'requires_evidence'):
        if key in meta and not strings(meta[key]):
            raise ValueError(f'{key} must be a list of nonempty strings')
    if not isinstance(meta.get('compatibility', {}), dict):
        raise ValueError('compatibility must be a mapping')
    refs = meta.get('conditional_references', [])
    groups = refs.values() if isinstance(refs, dict) else [refs]
    if not all(strings(group) for group in groups):
        raise ValueError('Expected a list or named lists of conditional references')
    return meta


def catalog(root):
    records, problems, names = {}, [], {}
    for family in PACKS:
        for path in sorted((root / family).glob('*/SKILL.md')):
            key = path.relative_to(root).as_posix()
            try:
                meta = parse(path.read_text(encoding='utf-8'), family)
                name = meta['name']
                if name in names:
                    raise ValueError(f'Duplicate skill name {name}, also in {names[name]}')
                names[name] = key
                records[key] = meta
            except (ValueError, yaml.YAMLError) as exc:
                problems.append(f'{key}: {exc}')
    if not records:
        problems.append('No valid skills found')
    return records, problems


def resolve(root, source, ref):
    """Resolve repo paths or paths relative to an owning Markdown file. Never leave root."""
    ref = ref.split('#', 1)[0].strip()
    if not ref or Path(ref).is_absolute():
        raise ValueError(f'Invalid path {ref!r}')
    base = root if ref.split('/')[0] in FOLDERS else source.parent
    path = (base / ref).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f'Outside repository: {ref}')
    return path
