#!/usr/bin/env python3
"""Run browser checks against selected outputs and record their provenance."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[3]
IMAGE = os.environ.get('BROWSER_QA_IMAGE', 'localhost/primers-browser-qa:1.61.1')
OCI = os.environ.get('OCI', 'podman')


def command(*args):
    return subprocess.check_output(args, cwd=ROOT, text=True).strip()


def describe_file(file):
    name = file.relative_to(ROOT).as_posix()
    digest = hashlib.sha256(file.read_bytes()).hexdigest()
    tracked = subprocess.run(['git', 'ls-files', '--error-unmatch', '--', name],
                             cwd=ROOT, capture_output=True).returncode == 0
    if tracked:
        current = command('git', 'hash-object', '--', name)
        baseline = subprocess.run(['git', 'rev-parse', f'HEAD:{name}'], cwd=ROOT,
                                  text=True, capture_output=True)
        binding = 'matches HEAD' if baseline.returncode == 0 and baseline.stdout.strip() == current else 'differs from HEAD'
    else:
        binding = 'untracked or ignored; not bound to HEAD'
    print('SHA256:', digest, name, f'({binding})', flush=True)


def main(paths):
    if not paths:
        raise ValueError('Select one or more repository-relative HTML output paths')
    selected = []
    groups = []
    captures = []
    for item in paths:
        if item.startswith('--capture='):
            captures.append(item.removeprefix('--capture='))
            continue
        if item.startswith('--group='):
            group = item.removeprefix('--group=').split(',')
            if len(group) < 2 or any(not name or any(c.isspace() for c in name) for name in group):
                raise ValueError('Expected --group=id1,id2[,id3...] with non-empty fragment IDs')
            groups.append(group)
            continue
        file = (ROOT / item).resolve()
        if not file.is_relative_to(ROOT) or not file.is_file() or file.suffix != '.html':
            raise ValueError(f'Invalid repository HTML output: {item}')
        selected.append(file.relative_to(ROOT).as_posix())
    if not selected or (groups and len(selected) != 1):
        raise ValueError('Expected groups apply to exactly one selected HTML output')
    if captures and (len(captures) != 1 or len(selected) != 1 or not captures[0] or
                     any(c.isspace() for c in captures[0])):
        raise ValueError('Capture requires one non-empty heading ID and exactly one HTML output')
    group_ids = [name for group in groups for name in group]
    if len(group_ids) != len(set(group_ids)):
        raise ValueError('Expected group fragment IDs must be unique')
    print('Revision:', command('git', 'rev-parse', 'HEAD'), flush=True)
    status = command('git', 'status', '--porcelain=v1', '--untracked-files=normal')
    print('Working tree:', 'clean' if not status else 'dirty\n' + status, flush=True)
    print('Image:', IMAGE, command(OCI, 'image', 'inspect', IMAGE, '--format', '{{.Id}}'), flush=True)
    for evidence_file in ('maintenance/scripts/browser-qa/run.py', 'maintenance/scripts/browser-qa/check.cjs'):
        describe_file(ROOT / evidence_file)
    if captures:
        describe_file(ROOT / 'maintenance/scripts/browser-qa/capture.cjs')
    for name in selected:
        describe_file(ROOT / name)
        filename = (ROOT / name).name
        target = filename.removesuffix('.mathml.html') + '.mathjax.html' if filename.endswith('.mathml.html') else filename.removesuffix('.html').removesuffix('.mathjax') + '.mathml.html'
        sibling = (ROOT / name).with_name(target)
        if sibling.is_file() and sibling != ROOT / name:
            describe_file(sibling)
    mount = f'{ROOT}:/repo:ro' + (',z' if OCI == 'podman' else '')
    args = [OCI, 'run', '--rm', '--network', 'none', '-v', mount, IMAGE, *selected,
            *('--group=' + ','.join(group) for group in groups)]
    print('Command:', subprocess.list2cmdline(args), flush=True)
    status = subprocess.run(args, cwd=ROOT, check=False).returncode
    if captures:
        scratch = ROOT / '.scratch'
        scratch.mkdir(exist_ok=True)
        output = Path(tempfile.mkdtemp(prefix='browser-section-', dir=scratch))
        out_mount = f'{output}:/evidence:rw' + (',z' if OCI == 'podman' else '')
        capture_args = [OCI, 'run', '--rm', '--network', 'none', '-v', mount, '-v', out_mount,
                        '--entrypoint', 'node', IMAGE, '/repo/maintenance/scripts/browser-qa/capture.cjs',
                        selected[0], captures[0]]
        print('Capture evidence:', output, flush=True)
        print('Capture command:', subprocess.list2cmdline(capture_args), flush=True)
        capture_status = subprocess.run(capture_args, cwd=ROOT, check=False, timeout=180).returncode
        if capture_status:
            print('Capture failed:', capture_status, flush=True)
        return status or capture_status
    return status


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        sys.exit(2)
