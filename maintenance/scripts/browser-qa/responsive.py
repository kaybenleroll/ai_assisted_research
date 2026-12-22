#!/usr/bin/env python3
"""Capture comparable responsive HTML evidence in the pinned browser image."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
IMAGE = os.environ.get('BROWSER_QA_IMAGE', 'localhost/primers-browser-qa:1.61.1')
OCI = os.environ.get('OCI', 'podman')
SCRIPT = ROOT / 'maintenance/scripts/browser-qa/responsive.cjs'


def describe(file):
    return {'path': str(file), 'sha256': hashlib.sha256(file.read_bytes()).hexdigest()}


def html_path(value):
    file = Path(value).resolve()
    if not file.is_file() or file.suffix != '.html':
        raise argparse.ArgumentTypeError(f'Expected an existing HTML file: {value}')
    return file


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--before', type=html_path, help='Optional baseline HTML (observations only)')
    parser.add_argument('--after', type=html_path, required=True, help='HTML to check')
    parser.add_argument('--output', type=Path, required=True, help='Fresh evidence directory under .scratch/')
    args = parser.parse_args()
    output = args.output.resolve()
    scratch = ROOT / '.scratch'
    if not output.is_relative_to(scratch) or output == scratch:
        parser.error('Output must be a directory under the current worktree .scratch/')
    output.mkdir(parents=True, exist_ok=True)
    if any(output.iterdir()):
        parser.error('Output directory must be empty')

    def command(*parts):
        return subprocess.check_output(parts, cwd=ROOT, text=True).strip()

    def mount(source, target, mode):
        suffix = ',z' if OCI == 'podman' else ''
        return ['-v', f'{source}:{target}:{mode}{suffix}']

    invocation = [OCI, 'run', '--rm', '--network', 'none', '--entrypoint', 'node']
    invocation += mount(ROOT, '/repo', 'ro') + mount(output, '/evidence', 'rw')
    inputs = {}
    browser_paths = []
    for label, file in [('before', args.before), ('after', args.after)]:
        if file is None:
            browser_paths.append('')
            continue
        inputs[label] = describe(file)
        invocation += mount(file.parent, f'/{label}', 'ro')
        browser_paths.append(f'/{label}/{file.name}')
    invocation += [IMAGE, '/repo/maintenance/scripts/browser-qa/responsive.cjs', *browser_paths, '/evidence']
    provenance = {
        'revision': command('git', 'rev-parse', 'HEAD'),
        'status': command('git', 'status', '--porcelain=v1', '--untracked-files=normal'),
        'image': IMAGE,
        'image_id': command(OCI, 'image', 'inspect', IMAGE, '--format', '{{.Id}}'),
        'scripts': [describe(Path(__file__)), describe(SCRIPT)],
        'inputs': inputs,
        'command': invocation,
    }
    (output / 'provenance.json').write_text(json.dumps(provenance, indent=2) + '\n')
    print('Evidence:', output, flush=True)
    return subprocess.run(invocation, cwd=ROOT, check=False).returncode


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, subprocess.CalledProcessError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        sys.exit(2)
