import importlib.util
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('new_primer', ROOT / 'maintenance/scripts/new_primer.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ScaffoldTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        destination = self.root / 'maintenance/build/templates/primer'
        destination.parent.mkdir(parents=True)
        shutil.copytree(ROOT / 'maintenance/build/templates/primer', destination)
        self.target = self.root / 'primer_demo'

    def test_fresh_and_escaping(self):
        module.create(self.root, 'demo', 'A "title" & path\\test')
        self.assertIn('A \\"title\\" & path\\\\test', (self.target / 'Justfile').read_text())
        self.assertIn('# A "title" & path\\test', (self.target / 'primer_demo.md').read_text())

    def test_title_placeholder_text_is_literal(self):
        title = 'Literal @@DATE@@ @@PROJECT_DIR@@ @@TITLE@@'
        module.create(self.root, 'demo', title)
        self.assertIn(f'TITLE       := "{title}"', (self.target / 'Justfile').read_text())
        self.assertIn(f'# {title}', (self.target / 'primer_demo.md').read_text())

    def test_existing_planning_is_preserved(self):
        self.target.mkdir()
        for name in ('primer_demo.brief.md', 'case-contract.md', 'primer_demo.case.md'):
            (self.target / name).write_bytes(b'original\x00bytes\n')
        module.create(self.root, 'demo', 'Title')
        for name in ('primer_demo.brief.md', 'case-contract.md', 'primer_demo.case.md'):
            self.assertEqual((self.target / name).read_bytes(), b'original\x00bytes\n')
        self.assertTrue((self.target / 'Justfile').is_file())
        self.assertTrue((self.target / 'primer_demo.md').is_file())

    def test_rejects_unexpected_and_symlinks(self):
        for name in ('Justfile', 'primer_demo.md', 'primer_demo.html', 'other'):
            with self.subTest(name=name):
                self.target.mkdir()
                (self.target / name).write_bytes(b'keep')
                with self.assertRaises(ValueError):
                    module.create(self.root, 'demo', 'Title')
                self.assertEqual((self.target / name).read_bytes(), b'keep')
                shutil.rmtree(self.target)
        self.target.mkdir()
        (self.target / 'case-contract.md').symlink_to('missing')
        with self.assertRaises(ValueError):
            module.create(self.root, 'demo', 'Title')
        self.assertTrue((self.target / 'case-contract.md').is_symlink())
        shutil.rmtree(self.target)
        self.target.symlink_to(self.root, target_is_directory=True)
        with self.assertRaises(ValueError):
            module.create(self.root, 'demo', 'Title')

    def test_rollback_preserves_planning_on_second_write_failure(self):
        self.target.mkdir()
        plan = self.target / 'case-contract.md'
        plan.write_bytes(b'keep')
        real_open = os.open
        def fail_second(path, flags, *args, **kwargs):
            if path == 'primer_demo.md':
                raise OSError('injected failure')
            return real_open(path, flags, *args, **kwargs)
        with patch.object(module.os, 'open', side_effect=fail_second):
            with self.assertRaises(OSError):
                module.create(self.root, 'demo', 'Title')
        self.assertEqual(plan.read_bytes(), b'keep')
        self.assertEqual(sorted(p.name for p in self.target.iterdir()), ['case-contract.md'])

    def test_collision_after_scan_does_not_overwrite(self):
        self.target.mkdir()
        plan = self.target / 'case-contract.md'
        plan.write_bytes(b'keep')
        real_open = os.open
        def collide(path, flags, *args, **kwargs):
            if path == 'primer_demo.md':
                (self.target / path).write_bytes(b'racing writer')
            return real_open(path, flags, *args, **kwargs)
        with patch.object(module.os, 'open', side_effect=collide):
            with self.assertRaises(FileExistsError):
                module.create(self.root, 'demo', 'Title')
        self.assertEqual(plan.read_bytes(), b'keep')
        self.assertEqual((self.target / 'primer_demo.md').read_bytes(), b'racing writer')
        self.assertFalse((self.target / 'Justfile').exists())

    def test_rollback_removes_fresh_directory(self):
        with patch.object(module.os, 'fdopen', side_effect=OSError('injected failure')):
            with self.assertRaises(OSError):
                module.create(self.root, 'demo', 'Title')
        self.assertFalse(self.target.exists())


if __name__ == '__main__':
    unittest.main()
