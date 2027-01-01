import importlib.util
import hashlib
import json
import ast
import shutil
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / 'scripts/check/primer_draft_check.py'
spec = importlib.util.spec_from_file_location('primer_draft_check', PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

BASE = '''## First-draft reader checkpoint
- Source revision: abcdef123
- Source SHA-256: 41cf6794ba4200b839c53531555f0f3998df4cbb01a4d5cb0b94e3ca5e23947d
- Brief SHA-256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

| category | status | evidence or rationale |
| --- | --- | --- |
| coverage-depth | checked | Source sections 1–3 reviewed |
| practical-data | checked | Synthetic records at section 2 |
| languages | checked | Python and R examples inspected |
| figures | checked | Figure 1 inspected in HTML |
| issues | checked | Issue 42 acceptance criteria reconciled |
'''

SUBCHECK_RECORDS = "- Checkpoint schema: 2\n" + "".join(
    f"- Subcheck {name}: checked | Reviewed relevant material\n"
    for names in module.SUBCHECKS.values() for name in names
)
BASE = BASE.replace("- Source revision:", SUBCHECK_RECORDS + "- Source revision:")


class CheckpointTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which('just'), 'just unavailable')
    def test_audit_entrypoint_blocks_missing_checkpoint(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            repository = PATH.parents[3]
            shutil.copy(repository / 'Justfile', root / 'Justfile')
            check = root / 'maintenance/scripts/check'
            check.mkdir(parents=True)
            shutil.copytree(repository / 'maintenance/build', root / 'maintenance/build')
            shutil.copy(PATH, check / PATH.name)
            shutil.copy(PATH.with_name("primer_markdown.py"), check)
            shutil.copy(PATH.with_name("primer_code_review.py"), check)
            for helper in ("primer_audit.py", "primer_numerical.py"):
                shutil.copy(PATH.with_name(helper), check)
            shutil.copy(repository / 'maintenance/scripts/check/primer_minor_waiver.py', check)
            docs = root / 'maintenance/docs'
            docs.mkdir(parents=True)
            shutil.copy(repository / 'maintenance/docs/primer-draft-check-legacy.json', docs)
            shutil.copy(repository / 'maintenance/docs/primer-minor-change-waivers.json', docs)
            project = root / 'primer_test'
            project.mkdir()
            (project / 'Justfile').write_text('SOURCE_MD := "primer_test.md"\n')
            (project / 'primer_test.md').write_text('source')
            (project / 'primer_test.brief.md').write_text('missing checkpoint')
            (project / 'primer_test.audit.md').write_text('- Source revision: `abcdef123`\n')
            subprocess.run(['git', 'init', '-q', directory], check=True)
            env = dict(os.environ, XDG_RUNTIME_DIR=directory, TMPDIR=directory)
            result = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'primer-audit', 'primer_test'], cwd=root, capture_output=True, text=True, env=env)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('recorded source path', result.stdout, result.stderr)
            subprocess.run(['git', '-C', directory, 'config', 'user.email', 'test@example.invalid'], check=True)
            subprocess.run(['git', '-C', directory, 'config', 'user.name', 'Test'], check=True)
            subprocess.run(['git', '-C', directory, 'add', 'primer_test/primer_test.md', 'primer_test/Justfile'], check=True)
            subprocess.run(['git', '-C', directory, 'commit', '-qm', 'source'], check=True)
            revision = subprocess.check_output(['git', '-C', directory, 'rev-parse', 'HEAD'], text=True).strip()
            (project / 'primer_test.brief.md').write_text(BASE.replace('abcdef123', revision).replace('- Source SHA-256:', '- Source path: primer_test/primer_test.md\n- Source SHA-256:'))
            audit = project / 'primer_test.audit.md'
            audit.write_text(f'```md\n- Source revision: deadbeef\n```\n- Source revision: `{revision}`\n')
            (check / 'primer_evidence.py').write_text('import sys\nprint("REACHED EVIDENCE")\nsys.exit(7)\n')
            accepted = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'primer-audit', 'primer_test'], cwd=root, capture_output=True, text=True, env=env)
            self.assertIn('REACHED EVIDENCE', accepted.stdout, accepted.stderr)
            changed_env = dict(env, BASE_REF=revision)
            subprocess.run(['git', '-C', directory, 'add', str(project / 'primer_test.brief.md'), str(audit)], check=True)
            changed = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'],
                                     cwd=root, capture_output=True, text=True, env=changed_env)
            self.assertIn('REACHED EVIDENCE', changed.stdout, changed.stderr)
            (project / 'primer_test.brief.md').write_text('# Changed scope\n\n' + (project / 'primer_test.brief.md').read_text())
            subprocess.run(['git', '-C', directory, 'add', str(project / 'primer_test.brief.md'), str(project / 'primer_test.audit.md')], check=True)
            changed = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=changed_env)
            self.assertNotEqual(changed.returncode, 0)
            self.assertIn('Brief SHA-256 does not match', changed.stdout, changed.stderr)
            subprocess.run(['git', '-C', directory, 'reset', '-q', '--', str(project / 'primer_test.brief.md'), str(project / 'primer_test.audit.md')], check=True)
            (project / 'primer_test.brief.md').unlink()
            (project / 'primer_test.audit.md').unlink()
            new_project = root / 'primer_new'
            new_project.mkdir()
            (new_project / 'primer_new.md').write_text('new source')
            missing = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=changed_env)
            self.assertNotEqual(missing.returncode, 0)
            self.assertIn('requires both tracked brief and audit', missing.stderr)
            for suffix in ('brief', 'audit'):
                (new_project / f'primer_new.{suffix}.md').write_text('evidence')
            untracked = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=changed_env)
            self.assertIn('requires both tracked brief and audit', untracked.stderr)
            subprocess.run(['git', '-C', directory, 'add', '-N', str(new_project / 'primer_new.brief.md'), str(new_project / 'primer_new.audit.md')], check=True)
            intent = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=changed_env)
            self.assertIn('requires both tracked brief and audit', intent.stderr)
            subprocess.run(['git', '-C', directory, 'reset', '-q', '--', str(new_project)], check=True)
            shutil.rmtree(new_project)
            # Evidence committed on the branch but deleted from the proposed index.
            new_project.mkdir()
            (new_project / 'Justfile').write_text('SOURCE_MD := "primer_new.md"\n')
            (new_project / 'primer_new.md').write_text('source')
            for suffix in ('brief', 'audit'):
                (new_project / f'primer_new.{suffix}.md').write_text('evidence')
            subprocess.run(['git', '-C', directory, 'add', str(new_project)], check=True)
            subprocess.run(['git', '-C', directory, 'commit', '-qm', 'new primer'], check=True)
            subprocess.run(['git', '-C', directory, 'rm', '--cached', '-q', str(new_project / 'primer_new.brief.md')], check=True)
            deleted = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=changed_env)
            self.assertNotEqual(deleted.returncode, 0)
            self.assertIn('requires both tracked brief and audit', deleted.stderr)
            subprocess.run(['git', '-C', directory, 'reset', '-q', '--hard', revision], check=True)
            shutil.rmtree(new_project, ignore_errors=True)
            # A fully rebound checkpoint cannot silently drop the original numerical promise.
            name = 'primer_actuarial_general_insurance'
            insurance = root / name
            insurance.mkdir()
            (insurance / 'Justfile').write_text(f'SOURCE_MD := "{name}.md"\n')
            (insurance / f'{name}.md').write_text('source')
            subprocess.run(['git', 'add', name], cwd=root, check=True)
            subprocess.run(['git', 'commit', '-qm', 'insurance source'], cwd=root, check=True)
            source_revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip()
            brief = insurance / f'{name}.brief.md'
            brief.write_text(BASE.replace('abcdef123', source_revision).replace(
                '- Source SHA-256:', f'- Source path: {name}/{name}.md\n- Source SHA-256:'))
            (insurance / f'{name}.audit.md').write_text(f'- Source revision: {source_revision}\n')
            subprocess.run(['git', 'add', name], cwd=root, check=True)
            changed = subprocess.run(['just', 'check-primer-evidence-changed'], cwd=root, capture_output=True,
                                     text=True, env=dict(env, BASE_REF=source_revision))
            self.assertNotEqual(changed.returncode, 0)
            self.assertIn('Numerical coverage', changed.stdout, changed.stderr)
            subprocess.run(['git', 'reset', '-q', '--hard', revision], cwd=root, check=True)
            legacy_project = root / 'primer_legacy'
            legacy_project.mkdir()
            (legacy_project / 'Justfile').write_text('SOURCE_MD := "primer_legacy.md"\n')
            legacy_source = legacy_project / 'primer_legacy.md'
            legacy_source.write_text('legacy source')
            old_asset = legacy_project / 'old.png'
            old_asset.write_bytes(b'old figure')
            subprocess.run(['git', '-C', directory, 'add', '-A'], check=True)
            subprocess.run(['git', '-C', directory, 'commit', '-qm', 'legacy baseline'], check=True)
            legacy_base = subprocess.check_output(['git', '-C', directory, 'rev-parse', 'HEAD'], text=True).strip()
            legacy_source.write_text('staged change')
            subprocess.run(['git', '-C', directory, 'add', str(legacy_source)], check=True)
            legacy_source.write_text('legacy source')
            masked = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=dict(env, BASE_REF=legacy_base))
            self.assertIn('Staged primer path differs from working tree', masked.stderr)
            subprocess.run(['git', '-C', directory, 'reset', '-q', '--', str(legacy_source)], check=True)
            for suffix in ('brief', 'audit'):
                (legacy_project / f'primer_legacy.{suffix}.md').write_text('untracked evidence')
            untracked_legacy = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=dict(env, BASE_REF=legacy_base))
            self.assertIn('requires brief and audit matching the index', untracked_legacy.stderr)
            for suffix in ('brief', 'audit'):
                (legacy_project / f'primer_legacy.{suffix}.md').unlink()
            (legacy_project / '.DS_Store').write_text('unrelated')
            legacy_env = dict(env, BASE_REF=legacy_base)
            for name in ('script.r', 'SCRIPT.PY', 'figure.webp', 'figure.gif', 'formula.tex', 'header.latex', 'filter.lua', 'notes.txt'):
                candidate = legacy_project / name
                candidate.write_bytes(b'asset')
                self.assertNotEqual(subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env).returncode, 0, name)
                candidate.unlink()
            justfile = legacy_project / 'Justfile'
            justfile.write_text('SOURCE_MD := "primer_legacy.md"\n# altered build options\n')
            self.assertNotEqual(subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env).returncode, 0)
            justfile.write_text('SOURCE_MD := "primer_legacy.md"\n')
            subprocess.run(['git', '-C', directory, 'mv', str(old_asset), str(legacy_project / 'new.png')], check=True)
            self.assertNotEqual(subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env).returncode, 0)
            same = hashlib.sha256(b'legacy source').hexdigest()
            figure_hash = hashlib.sha256(b'old figure').hexdigest()
            rename_waiver = [{'path': 'primer_legacy/primer_legacy.md', 'before_sha256': same, 'after_sha256': same, 'rationale': 'Rename the unchanged figure for consistency.', 'assets': {'primer_legacy/old.png': {'before_sha256': figure_hash, 'after_sha256': None}, 'primer_legacy/new.png': {'before_sha256': None, 'after_sha256': figure_hash}}}]
            (docs / 'primer-minor-change-waivers.json').write_text(json.dumps(rename_waiver))
            self.assertNotEqual(subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env).returncode, 0)
            subprocess.run(['git', '-C', directory, 'add', str(docs / 'primer-minor-change-waivers.json')], check=True)
            self.assertEqual(subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env).returncode, 0)
            # A second publication can have the same source hashes as the first.
            registry = docs / 'primer-minor-change-waivers.json'
            previous = dict(rename_waiver[0], assets={
                'primer_legacy/old.png': {'before_sha256': same, 'after_sha256': figure_hash}
            })
            for records, expected in (([previous], False), ([previous, *rename_waiver], True),
                                      (rename_waiver * 2, False)):
                registry.write_text(json.dumps(records))
                subprocess.run(['git', '-C', directory, 'add', str(registry)], check=True)
                result = subprocess.run(['just', 'check-primer-evidence-changed'], cwd=root,
                                        capture_output=True, text=True, env=legacy_env)
                self.assertEqual(result.returncode == 0, expected, result.stderr)
            subprocess.run(['git', '-C', directory, 'reset', '-q', '--hard', legacy_base], check=True)
            legacy_source.write_text('staged change')
            subprocess.run(['git', '-C', directory, 'add', str(legacy_source)], check=True)
            legacy_source.write_text('legacy source')
            masked = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=dict(env, BASE_REF=legacy_base))
            self.assertIn('Staged primer path differs from working tree', masked.stderr)
            subprocess.run(['git', '-C', directory, 'reset', '-q', '--', str(legacy_source)], check=True)
            (legacy_project / '.DS_Store').write_text('unrelated')
            unrelated = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env)
            self.assertEqual(unrelated.returncode, 0, unrelated.stderr)
            asset = legacy_project / 'figure.svg'
            asset.write_text('<svg/>')
            asset_result = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env)
            self.assertNotEqual(asset_result.returncode, 0)
            self.assertIn('requires brief and audit', asset_result.stderr)
            asset.unlink()
            legacy_source.write_text('legacy source changed')
            source_change = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env)
            self.assertNotEqual(source_change.returncode, 0)
            self.assertIn('requires brief and audit', source_change.stderr)
            waiver = [{'path': 'primer_legacy/primer_legacy.md', 'before_sha256': hashlib.sha256(b'legacy source').hexdigest(), 'after_sha256': hashlib.sha256(b'legacy source changed').hexdigest(), 'rationale': 'Correct a single misspelt word in the source.'}]
            (docs / 'primer-minor-change-waivers.json').write_text(json.dumps(waiver))
            subprocess.run(['git', '-C', directory, 'add', str(legacy_source)], check=True)
            unstaged_waiver = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env)
            self.assertNotEqual(unstaged_waiver.returncode, 0)
            subprocess.run(['git', '-C', directory, 'reset', '-q', '--', str(legacy_source)], check=True)
            subprocess.run(['git', '-C', directory, 'add', str(docs / 'primer-minor-change-waivers.json')], check=True)
            waived = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env)
            self.assertEqual(waived.returncode, 0, waived.stderr)
            asset.write_text('<svg/>')
            self.assertNotEqual(subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env).returncode, 0)
            waiver[0]['assets'] = {'primer_legacy/figure.svg': {'before_sha256': None, 'after_sha256': hashlib.sha256(b'<svg/>').hexdigest()}}
            (docs / 'primer-minor-change-waivers.json').write_text(json.dumps(waiver))
            subprocess.run(['git', '-C', directory, 'add', str(docs / 'primer-minor-change-waivers.json')], check=True)
            self.assertNotEqual(subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env).returncode, 0)
            subprocess.run(['git', '-C', directory, 'add', str(asset)], check=True)
            self.assertEqual(subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env).returncode, 0)
            asset.write_text('<svg>changed</svg>')
            self.assertNotEqual(subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env).returncode, 0)
            subprocess.run(['git', '-C', directory, 'reset', '-q', '--', str(asset)], check=True)
            asset.unlink()
            waiver[0].pop('assets')
            (docs / 'primer-minor-change-waivers.json').write_text(json.dumps(waiver))
            subprocess.run(['git', '-C', directory, 'add', str(docs / 'primer-minor-change-waivers.json')], check=True)
            outputs = [legacy_project / 'primer_legacy.html', legacy_project / 'primer_legacy.pdf']
            for output in outputs:
                output.write_bytes(b'regenerated')
            subprocess.run(['git', '-C', directory, 'add', '-f', *map(str, outputs)], check=True)
            waiver[0]['assets'] = {f'primer_legacy/{output.name}': {'before_sha256': None, 'after_sha256': hashlib.sha256(b'regenerated').hexdigest()} for output in outputs}
            (docs / 'primer-minor-change-waivers.json').write_text(json.dumps(waiver))
            subprocess.run(['git', '-C', directory, 'add', str(docs / 'primer-minor-change-waivers.json')], check=True)
            self.assertEqual(subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env).returncode, 0)
            outputs[0].write_bytes(b'changed')
            self.assertNotEqual(subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env).returncode, 0)
            subprocess.run(['git', '-C', directory, 'reset', '-q', '--', *map(str, outputs)], check=True)
            for output in outputs:
                output.unlink()
            waiver[0].pop('assets')
            (docs / 'primer-minor-change-waivers.json').write_text(json.dumps(waiver))
            subprocess.run(['git', '-C', directory, 'add', str(docs / 'primer-minor-change-waivers.json')], check=True)
            legacy_source.write_text('another change')
            self.assertNotEqual(subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=legacy_env).returncode, 0)
            legacy_source.write_text('legacy source')
            branch = subprocess.check_output(['git', '-C', directory, 'branch', '--show-current'], text=True).strip()
            subprocess.run(['git', '-C', directory, 'checkout', '-qb', 'divergent-base', legacy_base], check=True)
            legacy_source.write_text('different base tip')
            subprocess.run(['git', '-C', directory, 'add', str(legacy_source)], check=True)
            subprocess.run(['git', '-C', directory, 'commit', '-qm', 'base tip'], check=True)
            subprocess.run(['git', '-C', directory, 'checkout', '-q', branch], check=True)
            divergent = subprocess.run(['just', '--justfile', str(root / 'Justfile'), 'check-primer-evidence-changed'], cwd=root, capture_output=True, text=True, env=dict(env, BASE_REF='divergent-base'))
            self.assertEqual(divergent.returncode, 0, divergent.stderr)

    def test_complete_and_revision(self):
        self.assertEqual(module.validate(BASE, 'abcdef123', b'source'), [])
        self.assertTrue(module.validate('# Changed brief\n\n' + BASE, 'abcdef123', b'source'))
        self.assertTrue(module.validate(BASE, 'abcdef123', b'dirty source'))
        self.assertTrue(module.validate(BASE.replace('- Source SHA-256:', '- Missing SHA-256:'), 'abcdef123', b'source'))

    def test_fence_examples_cannot_supply_checkpoint_or_subchecks(self):
        for marker in ('```', '~~~'):
            with self.subTest(marker=marker):
                opening = marker + 'markdown\n'
                closing = marker + '\n'
                fenced = opening + BASE.replace(hashlib.sha256(b'').hexdigest(),
                                                hashlib.sha256(opening.encode()).hexdigest()) + closing
                self.assertIn('expected exactly one First-draft reader checkpoint section',
                              module.validate(fenced, 'abcdef123', b'source'))
                subchecks = SUBCHECK_RECORDS.split('\n', 1)[1]
                hidden = BASE.replace(subchecks, opening + subchecks + closing)
                self.assertTrue(any('missing subcheck' in error for error in module.validate(hidden)))
                example = opening + '## First-draft reader checkpoint\n- Source revision: deadbeef\n' + closing
                genuine = BASE.replace(hashlib.sha256(b'').hexdigest(), hashlib.sha256(example.encode()).hexdigest())
                self.assertEqual(module.validate(example + genuine, 'abcdef123', b'source'), [])

    def test_v1_baselines_are_exact_and_still_validated(self):
        root = PATH.parents[3]
        for path in module.V1_BASELINE:
            brief = (root / path).read_bytes()
            source_path = path.removesuffix('.brief.md') + '.md'
            source = (root / source_path).read_bytes()
            self.assertTrue(module.approved_v1(path, brief, source))
            self.assertFalse(module.approved_v1(path, brief + b' ', source))
            self.assertFalse(module.approved_v1(path, brief, source + b' '))
            self.assertFalse(module.approved_v1('other/' + path, brief, source))
            self.assertEqual(module.validate(brief.decode(), source_bytes=source, allow_v1=True), [])
            self.assertTrue(module.validate(brief.decode(), source_bytes=source))
            self.assertTrue(module.validate(brief.decode().replace('| figures | checked |', '| figures | gap |'), source_bytes=source, allow_v1=True))

    def test_exact_pre_m2_pair_also_binds_scripts(self):
        repository = PATH.parents[3]
        project = "primer_accounting"
        baseline = module.code.BASELINE
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "clone", "-q", "--shared", "--no-checkout", str(repository), directory],
                           check=True)
            subprocess.run(["git", "-C", directory, "checkout", baseline, "--", project], check=True)
            brief = root / project / (project + ".brief.md")
            source = root / project / (project + ".md")
            audit = root / project / (project + ".audit.md")
            revision = subprocess.check_output(["python3", "-I", str(PATH.with_name("primer_audit.py")),
                                                 "--print-source-revision", str(audit)], text=True).strip()
            command = ["python3", "-I", str(PATH), str(brief), "--source", str(source),
                       "--source-revision", revision]
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("M2 not assessed", result.stdout)
            script = source.parent / "examples/bridge.R"
            original = script.read_bytes()
            script.write_bytes(original + b"# changed standalone script\n")
            self.assertIn("differs from Script revision", subprocess.run(command, capture_output=True, text=True).stdout)
            script.write_bytes(original)
            audit.write_text(audit.read_text() + "\n")
            self.assertIn("require a Script revision", subprocess.run(command, capture_output=True, text=True).stdout)

    def test_m2_listing_only_and_non_code_exemption(self):
        def check(data, row=""):
            text = BASE.replace(hashlib.sha256(b"source").hexdigest(), hashlib.sha256(data).hexdigest())
            text = text.replace("standalone: checked | Reviewed relevant material",
                                "standalone: not-applicable | Illustrative SQL only")
            return module.validate(text + row, "abcdef123", data)
        source = b"~~~~{#lookup .numberLines .sql}\nselect amount from orders\n~~~~\n"
        row = "- M2 sql | #lookup | - | retain | One illustrative query | Select `amount` by name\n"
        self.assertEqual(check(source, row), [])
        self.assertIn("missing M2", str(check(source)))
        self.assertIn("ambiguous listing", str(check(source * 2, row)))
        self.assertIn("unclosed fence", str(check(source[:-5], row)))
        self.assertEqual(check(b"````text\n```r\n````\n~~~{=latex}\nraw\n~~~\n"), [])

    def test_subchecks_fail_closed(self):
        self.assertEqual(module.validate(BASE, 'abcdef123', b'source'), [])
        for name in (name for names in module.SUBCHECKS.values() for name in names):
            row = f"- Subcheck {name}: checked | Reviewed relevant material\n"
            self.assertTrue(module.validate(BASE.replace(row, '')))
            for status in ('gap', 'not-checked'):
                self.assertTrue(module.validate(BASE.replace(row, row.replace('checked |', status + ' |'))))
            self.assertTrue(module.validate(BASE.replace(row, row.replace('Reviewed relevant material', 'TBD'))))
        row = '- Subcheck figure-presentation: checked | Reviewed relevant material\n'
        self.assertEqual(module.validate(BASE.replace(row, '- Subcheck figure-presentation: not-applicable | No figures are present\n'), 'abcdef123', b'source'), [])
        self.assertTrue(module.validate(BASE.replace(row, '- Subcheck figure-presentation: not-applicable | TBD\n')))
        self.assertTrue(module.validate(BASE + row))
        self.assertTrue(module.validate(BASE.replace('| figures | checked |', '| figures | not-applicable |')))
        self.assertTrue(module.validate(BASE + '- Subcheck figure-presentation: gap\n'))
        self.assertTrue(module.validate(BASE + '- Subcheck figure-presentation checked | malformed\n'))
        for bad in ('  - Subcheck figure-presentation: gap | uninspected',
                    '* Subcheck figure-presentation: gap | uninspected',
                    '1. Subcheck figure-presentation: gap | uninspected',
                    '- subcheck figure-presentation: gap | uninspected'):
            self.assertTrue(module.validate(BASE + bad + '\n'))
        # Free-form prose is not semantically interpreted by this structural checker.
        self.assertEqual(module.validate(BASE.replace('figure-presentation: checked | Reviewed relevant material', 'figure-presentation: checked | Diagram render remains uninspected'), 'abcdef123', b'source'), [])
        self.assertTrue(module.validate(BASE + '- Subcheck figures: checked | reviewed\n'))
        self.assertTrue(module.validate(BASE.replace('- Checkpoint schema: 2\n', '')))

    def test_missing_and_duplicate(self):
        row = '| issues | checked | Issue 42 acceptance criteria reconciled |\n'
        self.assertTrue(module.validate(BASE.replace(row, '')))
        self.assertTrue(module.validate(BASE + row))

    def test_statuses_and_placeholder(self):
        for status in ('gap', 'not-checked', ''):
            self.assertTrue(module.validate(BASE.replace('coverage-depth | checked', 'coverage-depth | ' + status)))
        for value in ('', 'TBD', '<evidence>', 'none'):
            self.assertTrue(module.validate(BASE.replace('Python and R examples inspected', value)))

    def test_malformed_and_revision(self):
        self.assertTrue(module.validate(BASE.replace('| issues | checked |', '| issues |')))
        self.assertTrue(module.validate(BASE.replace('abcdef123', '<revision>')))
        self.assertTrue(module.validate(BASE, '123456789'))
        self.assertTrue(module.validate(BASE.replace('## First-draft reader checkpoint', '## Other')))
        self.assertTrue(module.validate(BASE + '\n' + BASE))

    def test_unfilled_repository_template_is_not_ready(self):
        template = PATH.parents[2] / 'docs/templates/primer-brief.md'
        self.assertTrue(module.validate(template.read_text(encoding='utf-8'), 'abcdef123'))

    def test_cli_git_source_binding(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            def git(*args):
                return subprocess.run(['git', '-C', directory, *args], check=True, capture_output=True, text=True).stdout.strip()
            git('init', '-q')
            git('config', 'user.email', 'test@example.invalid')
            git('config', 'user.name', 'Test')
            source = root / 'primer.md'
            (root / 'Justfile').write_text('SOURCE_MD := "primer.md"\n')
            source.write_bytes(b'source')
            git('add', 'primer.md')
            git('commit', '-qm', 'source')
            revision = git('rev-parse', 'HEAD')
            tree = git('rev-parse', 'HEAD^{tree}')
            brief = root / 'primer.brief.md'
            content = BASE.replace('abcdef123', revision).replace('- Source SHA-256:', '- Source path: primer.md\n- Source SHA-256:')
            brief.write_text(content)
            def run():
                return subprocess.run(['python3', '-I', str(PATH), str(brief), '--source-revision', revision, '--source', str(source)], capture_output=True)
            self.assertEqual(run().returncode, 0)
            # Representative honest classification: category pass cannot mask a structured incomplete figure check.
            for incomplete in ('gap', 'not-checked'):
                incomplete_content = content.replace(
                    '- Subcheck figure-presentation: checked |',
                    '- Subcheck figure-presentation: ' + incomplete + ' |')
                brief.write_text(incomplete_content)
                self.assertNotEqual(run().returncode, 0)
            brief.write_text(content)

            brief.write_text(content.replace(revision, tree))
            tree_result = subprocess.run(['python3', '-I', str(PATH), str(brief), '--source-revision', tree, '--source', str(source)], capture_output=True)
            self.assertNotEqual(tree_result.returncode, 0)
            brief.write_text(content)
            source.write_bytes(b'dirty')
            self.assertNotEqual(run().returncode, 0)
            source.write_bytes(b'source')
            brief.write_text(content.replace('primer.md', 'other.md'))
            self.assertNotEqual(run().returncode, 0)
            brief.write_text(content.replace(revision, 'abcdef123'))
            self.assertNotEqual(run().returncode, 0)
            missing = subprocess.run(['python3', '-I', str(PATH), str(brief), '--source-revision', 'abcdef123', '--source', str(source)], capture_output=True)
            self.assertNotEqual(missing.returncode, 0)
            other = root / 'other.md'
            other.write_bytes(b'source')
            brief.write_text(content)
            unrelated = subprocess.run(['python3', '-I', str(PATH), str(brief), '--source-revision', revision, '--source', str(other)], capture_output=True)
            self.assertNotEqual(unrelated.returncode, 0)
            brief.write_text('legacy brief without checkpoint')
            self.assertNotEqual(run().returncode, 0)
            registry = root / 'legacy.json'
            registry.write_text(json.dumps({'primer.brief.md': {'brief_sha256': hashlib.sha256(brief.read_bytes()).hexdigest(), 'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest()}}))
            script_text = PATH.read_text()
            module_ast = ast.parse(script_text)
            baseline = next(n for n in module_ast.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'LEGACY_BASELINE' for t in n.targets))
            lines = script_text.splitlines(keepends=True)
            lines[baseline.lineno - 1:baseline.end_lineno] = ['LEGACY_BASELINE = ' + registry.read_text() + '\n']
            script = root / 'checker.py'
            script.write_text(''.join(lines))
            shutil.copy(PATH.with_name("primer_markdown.py"), root)
            shutil.copy(PATH.with_name("primer_numerical.py"), root)
            code = PATH.with_name("primer_code_review.py")
            (root / code.name).write_text(code.read_text().replace(module.code.BASELINE, revision))
            legacy = ['python3', '-I', str(script), str(brief), '--source-revision', revision, '--source', str(source), '--audit-legacy-registry', str(registry)]
            self.assertEqual(subprocess.run(legacy, capture_output=True).returncode, 0)
            registry.write_text('{}')
            self.assertNotEqual(subprocess.run(legacy, capture_output=True).returncode, 0)
            registry.write_text(json.dumps({'primer.brief.md': {'brief_sha256': hashlib.sha256(brief.read_bytes()).hexdigest(), 'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest()}}))
            brief.write_text('legacy modified')
            self.assertNotEqual(subprocess.run(legacy, capture_output=True).returncode, 0)
            brief.write_text(content)
            self.assertEqual(subprocess.run(legacy, capture_output=True).returncode, 0)
            brief.write_text('# Changed scope\n\n' + content)
            self.assertNotEqual(subprocess.run(legacy, capture_output=True).returncode, 0)
            brief.write_text(content)
            source.write_bytes(b'dirty')
            self.assertNotEqual(subprocess.run(legacy, capture_output=True).returncode, 0)
            source.write_bytes(b'source')
            hyphen = root / 'primer-name.md'
            hyphen.write_bytes(b'source')
            (root / 'Justfile').write_text('SOURCE_MD := "primer-name.md"\n')
            git('add', 'primer-name.md')
            git('commit', '-qm', 'hyphenated source')
            newer = git('rev-parse', 'HEAD')
            brief.write_text(content.replace(revision, newer).replace('Source path: primer.md', 'Source path: primer-name.md'))
            hyphen_check = ['python3', '-I', str(PATH), str(brief), '--source-revision', newer, '--source', str(hyphen)]
            self.assertEqual(subprocess.run(hyphen_check, capture_output=True).returncode, 0)


if __name__ == '__main__':
    unittest.main()
