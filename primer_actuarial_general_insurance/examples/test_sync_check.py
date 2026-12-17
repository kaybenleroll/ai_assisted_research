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

    def test_authored_pair_adjacency_and_labels(self):
        document = ('**Python:**\n\n```{.python #sample-python}\nx = 1\n```\n'
                    '\n**R:**\n\n```{.r #sample-r}\nx <- 1\n```\n')
        def verify(text):
            spans = {}
            sync.fences(text, spans)
            sync.check_pairs(text.splitlines(), spans)
        with patch.object(sync, 'PAIRED_EXAMPLES', ('sample',)):
            verify(document)
            verify(document.replace('**R:**', '```{=latex}\n\\clearpage\n```\n\n**R:**'))
            verify(document.replace('**R:**', '```{=latex}\n'
                                    r'\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi'
                                    '\n```\n\n**R:**'))
            for bad in (document.replace('**R:**', 'Explanation.\n\n**R:**'),
                        document.replace('**R:**', ''),
                        document.replace('**Python:**', ''),
                        document.replace('#sample-r', '#other-r')):
                with self.subTest(bad=bad), self.assertRaises(ValueError):
                    verify(bad)

    def test_mapping_and_drift(self):
        with tempfile.TemporaryDirectory() as directory:
            primer = Path(directory)
            (primer / 'examples').mkdir()
            script = primer / 'examples/x.py'
            script.write_text('x = 1\n')
            (primer / 'primer_actuarial_general_insurance.md').write_text('```python {#a}\nx = 1\n```\n')
            config = primer / 'examples/code-map.toml'
            config.write_text('illustrative = []\n[[mapped]]\nfence = "a"\nexample = "x"\n')
            entry = {'id': 'x', 'source': script, 'language': 'python', 'code': None}
            with patch.object(sync.runner, 'load_manifest', return_value=[entry]), \
                    patch.object(sync, 'PAIRED_EXAMPLES', ()):
                sync.check(primer)
                script.write_text('x = 2\n')
                with self.assertRaisesRegex(ValueError, 'differs'):
                    sync.check(primer)
                config.write_text('mapped = []\nillustrative = []\n')
                with self.assertRaisesRegex(ValueError, 'unclassified'):
                    sync.check(primer)


if __name__ == '__main__':
    unittest.main()
