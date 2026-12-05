"""Exercise freshness against real loose and packed Git repositories."""
import contextlib
import io
import os
from pathlib import Path
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/check"))
import check
from git_history import GitHistory


class GitHistoryTests(unittest.TestCase):
    def setUp(self):
        self.fixtures = Path(os.environ["FRESH_FIXTURE_ROOT"])
        self.doc = SimpleNamespace(source=Path("source.md"), html=Path("source.html"))

    def fresh(self, root):
        with patch.object(check, "ROOT", root), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return check.check_fresh([self.doc])

    def test_loose_and_packed_history_and_stale_output(self):
        for mode in ("loose", "packed"):
            for name in ("repo", "linked", "stale"):
                root = self.fixtures / mode / name
                with self.subTest(mode=mode, root=name):
                    self.assertEqual(self.fresh(root), name == "stale")
                    self.assertIsNotNone(GitHistory(root).last_touch("source.md"))

    def test_explicit_mounted_git_directories(self):
        for mode in ("loose", "packed"):
            root = self.fixtures / mode / "linked"
            git_dir = (root / ".git").read_text().strip().removeprefix("gitdir: ")
            common = self.fixtures / mode / "repo/.git"
            with self.subTest(mode=mode), patch.dict(os.environ, FRESH_GIT_DIR=git_dir, FRESH_GIT_COMMON_DIR=str(common)):
                self.assertFalse(self.fresh(root))


if __name__ == "__main__":
    unittest.main()
