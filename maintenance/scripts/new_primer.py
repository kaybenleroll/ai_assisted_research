#!/usr/bin/env python3
"""Create a primer scaffold without overwriting planning documents."""
import argparse
import datetime
import os
from pathlib import Path
import re
import stat
import sys


def create(root, short, title):
    if not re.fullmatch(r'[a-z0-9_]+', short):
        raise ValueError('Invalid short name: use lowercase letters, digits and underscores.')
    if not title or '\n' in title:
        raise ValueError('Title must be non-empty and contain no newline.')

    project = f'primer_{short}'
    target = root / project
    templates = root / 'maintenance/build/templates/primer'
    date = datetime.date.today().strftime('%-d %B %Y')
    just_title = title.replace('\\', '\\\\').replace('"', '\\"')
    replacements = {
        'PROJECT_DIR': project,
        'JUST_TITLE': just_title,
        'DATE': date,
        'TITLE': title,
    }
    def render(template):
        return re.sub(r'@@(PROJECT_DIR|JUST_TITLE|DATE|TITLE)@@',
                      lambda match: replacements[match.group(1)], template)

    files = {
        'Justfile': render((templates / 'Justfile.tmpl').read_text()),
        f'{project}.md': render((templates / 'primer.md.tmpl').read_text()),
    }
    created_dir = False
    try:
        target.mkdir()
        created_dir = True
    except FileExistsError:
        if target.is_symlink() or not target.is_dir():
            raise ValueError(f'{project} is not a real directory')

    created = []
    try:
        # Open the directory itself without following a symlink, then use relative
        # descriptors for all writes. Exclusive creation refuses races/collisions.
        directory = os.open(target, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            allowed = {f'{project}.brief.md', 'case-contract.md', f'{project}.case.md'}
            for name in os.listdir(directory):
                info = os.stat(name, dir_fd=directory, follow_symlinks=False)
                if name not in allowed or not stat.S_ISREG(info.st_mode):
                    raise ValueError(f'{project} contains an unexpected entry: {name}')
            for name, contents in files.items():
                fd = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o666, dir_fd=directory)
                info = os.fstat(fd)
                created.append((name, info.st_dev, info.st_ino))
                try:
                    output = os.fdopen(fd, 'w', encoding='utf-8')
                except BaseException:
                    os.close(fd)
                    raise
                with output:
                    output.write(contents)
        except BaseException:
            # The identity check avoids removing a replacement already visible here.
            # It is not atomic with unlink: concurrent writers must be excluded.
            for name, dev, ino in reversed(created):
                try:
                    info = os.stat(name, dir_fd=directory, follow_symlinks=False)
                    if (info.st_dev, info.st_ino) == (dev, ino):
                        os.unlink(name, dir_fd=directory)
                except FileNotFoundError:
                    pass
            raise
        finally:
            os.close(directory)
    except BaseException:
        if created_dir:
            try:
                target.rmdir()
            except OSError:
                pass
        raise
    print(f'Created {project}. Next:')
    for step in (
        'Set AUTHOR; update DATE after the substantive review.',
        'Draft and verify the primer against STYLE_GUIDE.md.',
        'Add top-level Justfile targets.',
        'Register source and outputs in maintenance/scripts/update_readme_recent.py; run just readme.',
        'Add and synchronise an area label in .github/labels.json if this is a new class.',
        'Add the directory to the maintenance/docs/project-contract.md document-class list.',
        'Render in containers and commit the source, Justfile, HTML and PDF together.',
    ):
        print(f'  - {step}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('short')
    parser.add_argument('title')
    args = parser.parse_args()
    try:
        create(Path.cwd(), args.short, args.title)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
