"""Exercise freshness against real loose and packed Git repositories."""
import contextlib
import io
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/check"))
import check
from git_history import GitHistory


class GitHistoryTests(unittest.TestCase):
    def git(self, *args, cwd=None):
        return subprocess.run(["git", *args], cwd=cwd or self.repo, check=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True).stdout.strip()

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name) / "repo"
        self.repo.mkdir()
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        (self.repo / "source.md").write_text("source\n")
        (self.repo / "source.html").write_text("output\n")
        (self.repo / "source.pdf").write_text("output\n")
        self.git("add", "-f", "source.md", "source.html", "source.pdf")
        self.git("commit", "-qm", "initial")
        self.linked = Path(self.temp.name) / "linked"
        self.git("worktree", "add", "-qb", "linked", str(self.linked))
        self.doc = SimpleNamespace(source=Path("source.md"), html=Path("source.html"))

    def fresh(self, root):
        with patch.object(check, "ROOT", root), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return check.check_fresh([self.doc])

    def test_loose_and_packed_history_and_stale_output(self):
        for packed in (False, True):
            if packed:
                self.git("pack-refs", "--all", "--prune")
                self.git("gc", "--prune=now")
            for root in (self.repo, self.linked):
                with self.subTest(packed=packed, root=root.name):
                    self.assertFalse(self.fresh(root))
                    self.assertEqual(GitHistory(root).head, self.git("rev-parse", "HEAD", cwd=root))
        (self.linked / "source.md").write_text("changed\n")
        self.git("add", "source.md", cwd=self.linked)
        self.git("commit", "-qm", "stale source", cwd=self.linked)
        self.assertTrue(self.fresh(self.linked))
        self.assertFalse(self.fresh(self.repo))
        self.git("gc", "--prune=now")
        self.assertTrue(self.fresh(self.linked))

    def test_explicit_mounted_git_directories(self):
        git_dir = self.git("rev-parse", "--path-format=absolute", "--git-dir", cwd=self.linked)
        common = self.git("rev-parse", "--path-format=absolute", "--git-common-dir", cwd=self.linked)
        with patch.dict(os.environ, FRESH_GIT_DIR=git_dir, FRESH_GIT_COMMON_DIR=common):
            self.assertFalse(self.fresh(self.linked))


if __name__ == "__main__":
    unittest.main()
