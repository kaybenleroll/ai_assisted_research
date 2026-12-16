import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('sync_check', Path(__file__).with_name('sync_check.py'))
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)


class SyncTests(unittest.TestCase):
    def test_scaffold(self):
        sync.check(sync.PRIMER)

    def test_fence_classification(self):
        self.assertEqual(sync.fences('~~~~python {#a}\nx\n```\n~~~~\n')['a'][1], 'x\n```\n')
        for source in ('```python\nx\n```\n', '```r {#a}\nx\n', '```r {#a}\nx\n```\n```r {#a}\nx\n```\n'):
            with self.subTest(source=source), self.assertRaises(ValueError):
                sync.fences(source)

    def test_regions(self):
        self.assertEqual(sync.regions('# sync:begin a\nx\n# sync:end a\n'), {'a': 'x\n'})
        for text in ('# sync:end a\n', '# sync:begin a\n', '# sync:begin a\n# sync:begin b\n'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                sync.regions(text)

    def test_pandoc_attributes(self):
        for info in ('{.python #a}', '{#a .python}', 'python {#a}'):
            with self.subTest(info=info):
                self.assertEqual(sync.fences(f'```{info}\nx\n```\n'), {'a': ('python', 'x\n')})
        with self.assertRaises(ValueError):
            sync.fences('```{.r .python #a}\nx\n```\n')
        self.assertEqual(sync.fences('```bash python\necho ok\n```\n'), {})

    def test_nested_fences_are_rejected(self):
        for prefix in ('> ', '> > ', '- ', '  - ', '1. ', '    ', '> - '):
            with self.subTest(prefix=prefix), self.assertRaisesRegex(ValueError, 'unsupported'):
                sync.fences(prefix + '```{.python #a}\n')

    def test_malformed_markers_are_rejected(self):
        self.assertEqual(sync.regions('# sync data\n'), {})
        for line in ('# sync:begin\n', '# sync:end a extra\n', '# sync:bogus a\n'):
            with self.subTest(line=line), self.assertRaisesRegex(ValueError, 'malformed'):
                sync.regions(line)

    def test_mapping_and_drift(self):
        with tempfile.TemporaryDirectory() as directory:
            primer = Path(directory)
            (primer / 'examples').mkdir()
            script = primer / 'examples/x.py'
            script.write_text('x = 1\n')
            (primer / 'primer_general_insurance.md').write_text('```python {#a}\nx = 1\n```\n')
            config = primer / 'examples/code-map.toml'
            config.write_text('illustrative = []\n[[mapped]]\nfence = "a"\nexample = "x"\n')
            entry = {'id': 'x', 'source': script, 'language': 'python', 'code': None}
            with patch.object(sync.runner, 'load_manifest', return_value=[entry]):
                sync.check(primer)
                script.write_text('x = 2\n')
                with self.assertRaisesRegex(ValueError, 'differs'):
                    sync.check(primer)
                config.write_text('mapped = []\nillustrative = []\n')
                with self.assertRaisesRegex(ValueError, 'unclassified'):
                    sync.check(primer)


if __name__ == '__main__':
    unittest.main()
