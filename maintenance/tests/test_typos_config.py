"""Exercise the real spelling configuration with the pinned typos binary."""

import json
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which("typos"), "typos binary unavailable")
class TyposConfigTest(unittest.TestCase):
    def test_exact_source_title_exception_is_line_scoped(self):
        fixture = Path("maintenance/tests/fixtures/spelling-exceptions.md")
        result = subprocess.run(
            ["typos", "--config", "_typos.toml", "--format", "json", str(fixture)],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 2, result.stderr)
        findings = [json.loads(line) for line in result.stdout.splitlines()]
        self.assertEqual({(item["line_num"], item["typo"]) for item in findings},
                         {(1, "optimization"), (2, "optimization")})


if __name__ == "__main__":
    unittest.main()
