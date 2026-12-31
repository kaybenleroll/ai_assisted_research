"""Exercise evidence-heading exceptions through the prose reporter CLI."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class EvidenceHeadingReportTest(unittest.TestCase):
    def test_exact_labels_only_in_matching_evidence_kinds(self):
        Path('.scratch').mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir='.scratch') as directory:
            contents = ('## Core-concept depth matrix\n## Adversarial depth gate\n'
                        '## Route transition evidence\n## An ordinary bad heading\n')
            paths = [Path(directory) / f'test.{kind}.md' for kind in ('brief', 'audit', 'case')]
            for path in paths:
                path.write_text(contents, encoding='utf-8')
            findings = {}
            for path in paths:
                findings[str(path)] = [
                    {'Check': 'House.HeadingCase', 'Line': line, 'Message': f'heading {line}'}
                    for line in range(1, 5)
                ] + [{'Check': 'House.Filler', 'Line': 1, 'Message': 'other rule'}]
            result = subprocess.run(
                [sys.executable, 'maintenance/scripts/lint_prose_report.py', '--report',
                 *(str(path) for path in paths)], input=json.dumps(findings), text=True,
                capture_output=True, check=True,
            )
            lines = result.stdout.splitlines()
            for index, path in enumerate(paths):
                reported = [line for line in lines if line.startswith(f'ADVISORY {path}:')]
                expected = ([2, 3, 4] if index == 0 else [1, 4] if index == 1 else [1, 2, 3, 4])
                for number in range(1, 5):
                    self.assertEqual(any(f'heading {number}' in line for line in reported), number in expected)
                self.assertTrue(any('other rule' in line for line in reported))


if __name__ == '__main__':
    unittest.main()
