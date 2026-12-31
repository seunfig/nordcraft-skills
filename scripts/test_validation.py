"""Run with python -m unittest discover -s scripts -v from the repository root."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

import check_fixtures
import check_paths
import check_provenance
import check_routing
import check_skills
from provenance import MANIFEST
from regen_provenance import regenerate
from skill_metadata import parse

HEADER = '''---
name: {name}
kind: governance
status: candidate
authority: structure
workflows: [A, B]
{extra}
---
'''


class Validation(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def put(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        return path

    def skill(self, name='a', extra=''):
        return self.put(f'skills/{name}/SKILL.md', HEADER.format(name=name, extra=extra))

    def git(self, *args):
        subprocess.run(['git', *args], cwd=self.root, check=True, capture_output=True)

    def test_bad_metadata(self):
        for extra in ('workflows: [B]', 'requires: bad', 'conditional_references: {intro: bad}',
                      'compatibility: []', 'version: broken'):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                parse(HEADER.format(name='a', extra=extra), 'skills')
        text = HEADER.format(name='a', extra='')
        for bad in ('[]', '[A, A]', '[C]', 'A'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                parse(text.replace('[A, B]', bad), 'skills')
        for bad in (text.rstrip()[:-3], text.replace('authority:', 'not_authority:')):
            with self.assertRaises(ValueError):
                parse(bad, 'skills')

    def test_legacy_adapter_and_planning(self):
        header = HEADER.format(name='item', extra='')
        parse(header.replace('governance', 'adapter'), 'adapters')
        parse(header.replace('governance', 'planning').replace('[A, B]', '[]'), 'planning')

    def test_word_budget(self):
        path = self.skill()
        self.assertFalse(check_skills.check(self.root))
        path.write_text(path.read_text() + 'word ' * 2201)
        self.assertTrue(check_skills.check(self.root))

    def test_edges(self):
        self.skill('a', 'requires: [skills/b/SKILL.md]')
        self.assertTrue(check_routing.check(self.root))
        self.skill('b', 'conditional_references: {other: [skills/a/SKILL.md]}')
        self.assertFalse(check_routing.check(self.root))
        self.skill('b', 'requires: [skills/a/SKILL.md]')
        self.assertTrue(any('cycle' in e for e in check_routing.check(self.root)))

    def test_local_references_and_families(self):
        self.skill(extra='conditional_references:\n  local: [references/detail.md]\n  parts: [references/parts/<part>.md]')
        self.assertEqual(len(check_routing.check(self.root)), 2)
        self.put('skills/a/references/detail.md', '')
        self.put('skills/a/references/parts/example.md', '')
        self.assertFalse(check_routing.check(self.root))
        self.skill(extra='requires: [../../../outside.md]')
        self.assertTrue(check_routing.check(self.root))

    def test_active_paths_and_archive(self):
        for name in check_paths.REQUIRED:
            self.put(name, '')
        self.put('benchmarks/results/history.md', 'templates/retired.md')
        self.put('templates/new.md', '[local](other.md) `planning/decision/SKILL.md`')
        self.assertEqual(len(check_paths.check(self.root)), 2)
        self.put('templates/other.md', '')
        self.put('planning/decision/SKILL.md', '')
        self.assertFalse(check_paths.check(self.root))
        (self.root / 'WORKFLOW.md').unlink()
        self.assertTrue(check_paths.check(self.root))

    def test_inventory(self):
        status, errors = check_fixtures.check(self.root)
        self.assertFalse(errors)
        self.assertIn('NOT EVALUATED', status)
        self.assertTrue(check_fixtures.check(self.root, True)[1])
        directory = 'fixtures/clipboard/build/'
        self.put(directory + 'manifest.json', '{}')
        self.assertTrue(check_fixtures.check(self.root)[1])
        self.put(directory + 'manifest.json', '{"editor_build":"v1"}')
        self.assertTrue(check_fixtures.check(self.root, True)[1])
        self.put(directory + 'badge.json', 'broken')
        self.assertTrue(check_fixtures.check(self.root)[1])
        self.put(directory + 'badge.json', '{}')
        self.assertFalse(check_fixtures.check(self.root, True)[1])
        (self.root / directory / 'manifest.json').unlink()
        self.assertTrue(check_fixtures.check(self.root)[1])

    def test_tracked_inventory_and_metadata(self):
        self.git('init', '-q')
        self.put('.gitignore', '*.tmp\n')
        self.put('scratch.tmp', 'ignored')
        self.put('draft.txt', 'not tracked')
        manifest = self.put(MANIFEST, '{"note":"preserve"}')
        name = 'new folder/é file.md'
        file = self.put(name, 'v1')
        self.git('add', '.gitignore', name, MANIFEST)
        self.assertEqual(regenerate(self.root), 2)
        before = manifest.read_bytes()
        regenerate(self.root)
        self.assertEqual(before, manifest.read_bytes())
        self.assertEqual(json.loads(before)['note'], 'preserve')
        self.assertFalse(check_provenance.check(self.root)[1])
        file.write_text('v2')
        self.assertIn('DRIFT', check_provenance.check(self.root)[1][0])
        self.git('rm', '-f', '--', name)
        self.assertIn('STALE', check_provenance.check(self.root)[1][0])
        regenerate(self.root)
        self.assertEqual(check_provenance.check(self.root), (1, []))


if __name__ == '__main__':
    unittest.main()
