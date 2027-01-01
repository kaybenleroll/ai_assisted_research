"""Container integration tests for the browser QA recipe (run explicitly)."""
import hashlib
import json
import os
import shutil
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
RUNNER = ROOT / 'maintenance/scripts/browser-qa/run.py'
PAGE = '''<!doctype html><html><body>
<a href="#main-content">Skip to main content</a>
<button id="math-mode-toggle" {renderer_attr}>Switch math renderer</button>
<noscript><a href="sample.mathml.html" {fallback_attr}>Read the MathML version</a></noscript>
<nav id="TOC" class="collapsible-ready" aria-label="Table of contents">
<button aria-expanded="false" aria-controls="sub" {toggle_attr}>Toggle subsections</button>
<a href="#intro" {link_attr}>Introduction</a><ul id="sub" hidden><li>Child</li></ul></nav>
<main id="main-content" tabindex="-1" aria-label="Document"><h1 id="intro">Introduction</h1><math><mi>x</mi></math></main>
<script>
const button = document.querySelector('#TOC button');
button.addEventListener('click', () => {{ const list = document.querySelector('#sub');
list.hidden = !list.hidden; button.setAttribute('aria-expanded', {expanded}); }});
document.querySelector('#math-mode-toggle').addEventListener('click', () => {{
  location.href = location.pathname.endsWith('.mathml.html') ? {reverse} : 'sample.mathml.html';
}});
</script></body></html>'''


class BrowserIntegration(unittest.TestCase):
    def setUp(self):
        (ROOT / '.scratch').mkdir(exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=ROOT / '.scratch')
        self.folder = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)

    def make_pages(self, **changes):
        values = dict(renderer_attr='', fallback_attr='', toggle_attr='', link_attr='',
                      expanded="String(!list.hidden)", reverse="'sample.mathjax.html'")
        values.update(changes)
        html = PAGE.format(**values)
        for name in ('sample.html', 'sample.mathjax.html', 'sample.mathml.html'):
            (self.folder / name).write_text(html)

    def run_check(self, name, *groups):
        path = (self.folder / name).relative_to(ROOT).as_posix()
        return subprocess.run(['python3', '-I', str(RUNNER), path, *groups], cwd=ROOT,
                              capture_output=True, text=True, env=os.environ.copy(), timeout=60)

    def test_section_capture_and_failures(self):
        self.make_pages()
        page = self.folder / 'sample.mathml.html'
        text = page.read_text().replace('<main id=', '<style>html { scroll-behavior: smooth }</style><div style="height:2000px"></div><main id=').replace('</main>',
            '<h2 id="child">Child</h2><div style="height:1800px"></div>'
            '<p style="width:200px;overflow-x:auto"><math display="block" style="width:500px"><mi>x</mi></math></p>'
            '<pre id="wide-code" style="width:100px;overflow-x:auto"><code style="display:block;width:500px">wide code</code></pre>'
            '<h1 id="next">Next</h1></main>')
        page.write_text(text)
        result = self.run_check(page.name, '--capture=intro')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        evidence = Path(next(line.split('Capture evidence: ', 1)[1] for line in result.stdout.splitlines()
                             if line.startswith('Capture evidence: ')))
        self.addCleanup(lambda: shutil.rmtree(evidence, ignore_errors=True))
        manifest = json.loads((evidence / 'manifest.json').read_text())
        self.assertEqual(manifest['sha256'], hashlib.sha256(page.read_bytes()).hexdigest())
        self.assertEqual([run['viewport']['width'] for run in manifest['runs']], [390, 1440])
        for run in manifest['runs']:
            self.assertEqual(run['nextHeading'], 'Next')
            self.assertEqual(len(run['equations']), 1)
            self.assertTrue(run['equations'][0]['regions'])
            self.assertTrue(any(item['id'] == 'wide-code' for item in run['localOverflow']))
            self.assertLessEqual(run['tiles'][0]['top'], run['startY'])
            self.assertLessEqual(run['startY'] - run['tiles'][0]['top'], 101)
            self.assertGreaterEqual(run['tiles'][-1]['bottom'], run['endY'])
            for previous, following in zip(run['tiles'], run['tiles'][1:]):
                self.assertGreaterEqual(previous['bottom'] - following['top'], 100)
            self.assertTrue(all((evidence / tile['path']).is_file() for tile in run['tiles']))
        missing = self.run_check(page.name, '--capture=absent')
        self.assertNotEqual(missing.returncode, 0, missing.stdout + missing.stderr)
        self.assertIn('Heading not found: absent', missing.stdout + missing.stderr)
        failure_path = Path(next(line.split('Capture evidence: ', 1)[1] for line in missing.stdout.splitlines()
                                 if line.startswith('Capture evidence: ')))
        self.addCleanup(lambda: shutil.rmtree(failure_path, ignore_errors=True))
        self.assertIn('Heading not found', json.loads((failure_path / 'manifest.json').read_text())['error'])
        page.write_text(page.read_text().replace('</body>', '<script>window.MathJax={startup:{promise:Promise.reject(Error("startup failed"))}};</script></body>'))
        broken = self.run_check(page.name, '--capture=intro')
        self.assertNotEqual(broken.returncode, 0, broken.stdout + broken.stderr)
        self.assertIn('startup failed', broken.stdout + broken.stderr)
        broken_path = Path(next(line.split('Capture evidence: ', 1)[1] for line in broken.stdout.splitlines()
                                if line.startswith('Capture evidence: ')))
        self.addCleanup(lambda: shutil.rmtree(broken_path, ignore_errors=True))

    def test_expected_language_group_must_match_the_rendered_blocks(self):
        self.make_pages()
        page = self.folder / 'sample.html'
        pair = '''<p><strong>R:</strong></p><div class="sourceCode" id="r"><pre>1</pre></div>
<p><strong>Python:</strong></p><div class="sourceCode" id="py"><pre>1</pre></div>
<div class="sourceCode" id="other"><pre>2</pre></div>
<script>
const group = document.createElement('div');
group.className = 'code-tabs';
document.querySelector('main').append(group);
for (const [id, language] of [['r', 'R'], ['py', 'Python']]) {
  const button = document.createElement('button');
  button.setAttribute('role', 'tab');
  button.textContent = language;
  button.setAttribute('aria-controls', id + '-panel');
  const panel = document.createElement('div');
  panel.setAttribute('role', 'tabpanel');
  panel.id = id + '-panel';
  panel.hidden = true;
  panel.append(document.getElementById(id));
  button.onclick = () => { panel.hidden = false; };
  group.append(button, panel);
}
</script>'''
        page.write_text(page.read_text().replace('</body>', pair + '</body>'))
        result = self.run_check(page.name, '--group=r,py')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('PASS expected language group: r,py', result.stdout)
        result = self.run_check(page.name, '--group=r,py', '--group=other,missing')
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn('Expected language group missing: other,missing', result.stdout)
        result = self.run_check(page.name, '--group=py,r')
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn('Wrong language group membership: py,r', result.stdout)

    def test_invalid_group_arguments_fail_before_launch(self):
        self.make_pages()
        for groups in [('--group=one',), ('--group=one,',), ('--group=one,one',),
                       ('--group=one,two', '--group=two,three')]:
            with self.subTest(groups=groups):
                result = self.run_check('sample.html', *groups)
                self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
                self.assertNotIn('Command:', result.stdout)

    def test_both_renderer_directions_and_provenance(self):
        self.make_pages()
        for page, destination in [('sample.html', 'MathML'), ('sample.mathml.html', 'MathJax')]:
            result = self.run_check(page)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn(f'PASS renderer control: Tab and Enter to {destination}', result.stdout)
            for file in (RUNNER, ROOT / 'maintenance/scripts/browser-qa/check.cjs'):
                self.assertIn(hashlib.sha256(file.read_bytes()).hexdigest(), result.stdout)
            self.assertIn('not bound to HEAD', result.stdout)

    def test_keyboard_controls_must_be_reachable(self):
        for attr, message in [('renderer_attr', 'renderer control'), ('toggle_attr', 'contents toggle'),
                              ('link_attr', 'contents link'), ('fallback_attr', 'MathML fallback')]:
            with self.subTest(control=attr):
                self.make_pages(**{attr: 'tabindex="-1"'})
                result = self.run_check('sample.html')
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertIn(message, result.stdout)

    def test_long_document_link_before_toggle(self):
        self.make_pages()
        for name in ('sample.html', 'sample.mathjax.html', 'sample.mathml.html'):
            page = self.folder / name
            html = page.read_text()
            button = '<button aria-expanded="false" aria-controls="sub" >Toggle subsections</button>'
            link = '<a href="#intro" >Introduction</a>'
            self.assertIn(button + '\n' + link, html)
            html = html.replace(button + '\n' + link, link + '\n' + button)
            html = html.replace('</main>', ''.join(f'<a href="#intro">Extra {i}</a>' for i in range(350)) + '</main>')
            page.write_text(html)
        result = self.run_check('sample.html')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('PASS JavaScript on: skip focus, landmarks, first contents toggle and link', result.stdout)
        for name in ('sample.html', 'sample.mathjax.html', 'sample.mathml.html'):
            page = self.folder / name
            page.write_text(page.read_text().replace('<a href="#intro" >Introduction</a>', '<a href="#intro" tabindex="-1">Introduction</a>'))
        result = self.run_check('sample.html')
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn('contents link was not reached by Tab', result.stdout)

    def test_wrong_reverse_renderer_destination_fails(self):
        self.make_pages(reverse="'sample.html'")
        result = self.run_check('sample.mathml.html')
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn('FAIL', result.stdout)

    def test_wrong_forward_renderer_destination_fails(self):
        self.make_pages()
        page = self.folder / 'sample.html'
        page.write_text(page.read_text().replace(": 'sample.mathml.html'", ": 'sample.mathjax.html'"))
        result = self.run_check('sample.html')
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn('FAIL', result.stdout)

    def test_expanded_state_must_match_visibility(self):
        self.make_pages(expanded='String(list.hidden)')
        result = self.run_check('sample.html')
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn('aria-expanded disagrees with visibility', result.stdout)


if __name__ == '__main__':
    unittest.main()
