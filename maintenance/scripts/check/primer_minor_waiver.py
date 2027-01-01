#!/usr/bin/env python3
"""Match a reviewed minor-change waiver to exact legacy source bytes."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path


def material(name, source):
    # The source has its own mandatory hash pair; every other file in the
    # primer directory is material except explicitly non-content notes.
    return name != source and Path(name).name != '.DS_Store'


def main():
    if len(sys.argv) == 4 and sys.argv[1] == '--classify':
        return 0 if material(sys.argv[2], sys.argv[3]) else 1
    root, base, path = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    registry = 'maintenance/docs/primer-minor-change-waivers.json'
    try:
        subprocess.run(['git', '-C', str(root), 'ls-files', '--error-unmatch', '--', registry], check=True, capture_output=True)
        subprocess.run(['git', '-C', str(root), 'diff', '--quiet', '--', registry], check=True)
        subprocess.run(['git', '-C', str(root), 'cat-file', '-e', f':{registry}'], check=True, capture_output=True)
        records = json.loads((root / registry).read_text(encoding='utf-8'))
        if not isinstance(records, list):
            return 1
        before = subprocess.check_output(['git', '-C', str(root), 'show', f'{base}:{path}'], stderr=subprocess.PIPE)
        after = (root / path).read_bytes()
        old_hash, new_hash = (hashlib.sha256(data).hexdigest() for data in (before, after))
        candidates = [
            record for record in records
            if isinstance(record, dict)
            and record.get('path') == path
            and record.get('before_sha256') == old_hash
            and record.get('after_sha256') == new_hash
            and isinstance(record.get('rationale'), str)
            and len(record['rationale'].strip()) >= 20
            and not re.search(r'(?i)\b(todo|tbd)\b|[<>]', record['rationale'])
        ]
        if not candidates:
            return 1
        project = path.split('/')[0]
        changed = Path(sys.argv[4]).read_bytes().split(b'\0')
        assets = set()
        for raw in changed:
            name = raw.decode('utf-8')
            if not name.startswith(project + '/'):
                continue
            if material(name, path):
                assets.add(name)
        expected = {}
        for name in assets:
            old = subprocess.run(['git', '-C', str(root), 'show', f'{base}:{name}'], capture_output=True)
            old_value = hashlib.sha256(old.stdout).hexdigest() if old.returncode == 0 else None
            file = root / name
            indexed = subprocess.run(['git', '-C', str(root), 'show', f':{name}'], capture_output=True)
            if file.is_file():
                content = file.read_bytes()
                if indexed.returncode != 0 or indexed.stdout != content:
                    return 1
                in_head = subprocess.run(['git', '-C', str(root), 'cat-file', '-e', f'HEAD:{name}'], capture_output=True)
                staged_addition = subprocess.run(['git', '-C', str(root), 'diff', '--cached', '--quiet', '--diff-filter=A', 'HEAD', '--', name])
                if in_head.returncode != 0 and staged_addition.returncode != 1:
                    return 1
                new_value = hashlib.sha256(content).hexdigest()
            else:
                if indexed.returncode == 0:
                    return 1
                new_value = None
            expected[name] = {'before_sha256': old_value, 'after_sha256': new_value}
        # Successive HTML rebuilds can share source hashes. Only the complete
        # asset transition identifies the reviewed publication.
        matches = [record for record in candidates if record.get('assets', {}) == expected]
        return 0 if len(matches) == 1 else 1
    except (OSError, ValueError, subprocess.CalledProcessError):
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
