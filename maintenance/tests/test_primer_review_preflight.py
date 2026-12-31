import hashlib
import json
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "maintenance/scripts/check/primer_review_preflight.py"
FIXTURE = ROOT / "maintenance/tests/fixtures/primer_evidence/valid/brief.md"
FIRST_DRAFT = runpy.run_path(str(Path(__file__).with_name("test_primer_draft_check.py")))["BASE"]
POST_DRAFT = """## Post-draft teaching-depth checkpoint

- Draft source revision: `REVISION`
- Brief revision reviewed: earlier-plan

| route_id | brief trace or teaching device | draft locators and transition findings | decision and rationale | scope reduction and effect on reader promise |
|---|---|---|---|---|
| route-one | Case | Lines 1–3 explain the outcome | Retain the example | None |
| route-two | Trace | Lines 4–5 explain the alternative | Retain the comparison | None |
"""


class PrimerReviewPreflightTests(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / ".scratch"
        scratch.mkdir(exist_ok=True)
        temp = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.brief = self.root / "primer.brief.md"
        self.source = self.root / "primer.md"
        self.record = self.root / "assignment.json"
        self.source.write_bytes(b"source\n" * 5)
        (self.root / "Justfile").write_text('SOURCE_MD := "primer.md"\n')
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        self.git("add", "primer.md")
        self.git("commit", "-qm", "source")
        self.revision = self.git("rev-parse", "HEAD")
        self.assignment = {
            "purpose": "formal", "reviewer": "Alex", "scope": ["route-one"],
            "authors": {"Alex": ["route-two"], "Sam": ["route-one", "lookup"]},
            "requested": {"model": "general", "effort": "medium"},
            "observed": {"model": "unknown", "effort": "unknown"},
        }
        self.write_brief()

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], text=True).strip()

    def write_brief(self, post=POST_DRAFT, first=FIRST_DRAFT):
        brief = FIXTURE.read_text().replace("abcdef1234567", self.revision)
        row = brief.splitlines()[-1]
        brief += row.replace("primary", "alternative").replace("route-one", "route-two").replace(
            "concept-one", "concept-two") + "\n"
        brief += row.replace("primary", "reference-only").replace("route-one", "lookup").replace(
            "concept-one", "reference") + "\n\n"
        brief += post.replace("REVISION", self.revision)
        digest = hashlib.sha256(brief.encode()).hexdigest()
        checkpoint = first.replace("abcdef123", self.revision).replace(
            "- Source SHA-256:", "- Source path: primer.md\n- Source SHA-256:")
        checkpoint = checkpoint.replace(hashlib.sha256(b"").hexdigest(), digest)
        checkpoint = checkpoint.replace(hashlib.sha256(b"source").hexdigest(),
                                        hashlib.sha256(self.source.read_bytes()).hexdigest())
        self.brief.write_text(brief + checkpoint)

    def check(self, *expected, **assignment):
        self.record.write_text(json.dumps(self.assignment | assignment))
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(self.brief), self.revision,
                                 str(self.source), str(self.record)], capture_output=True, text=True)
        output = result.stdout + result.stderr
        self.assertNotIn("Traceback", output)
        self.assertEqual(result.returncode, int(bool(expected)), output)
        for error in expected:
            self.assertIn(error.casefold(), output.casefold())
        return output

    def test_scoped_cross_review_with_unknown_runtime_and_historical_plan(self):
        output = self.check()
        self.assertIn("formal, no declared overlap", output)
        receipt = json.loads(output.splitlines()[-1])
        self.assertEqual(receipt["declaration"], self.assignment)
        self.assertEqual(receipt["source_revision"], self.revision)
        self.assertEqual(receipt["brief_sha256"], hashlib.sha256(self.brief.read_bytes()).hexdigest())

    def test_overlap_includes_whole_primer_and_contained_concepts(self):
        for scope, authored in ((["*"], ["route-two"]), (["route-one", "route-two"], ["route-two"]),
                                (["route-one"], ["route-one/concept-one"]),
                                (["route-one/concept-one"], ["route-one"]), (["route-two"], ["*"])):
            with self.subTest(scope=scope, authored=authored):
                self.check("authorship overlap", scope=scope, authors={"alex": authored})
        self.check("unknown route or concept", scope=["route-one/concept-two"])
        self.check("declare authors", authors={})
        self.check("declare observed effort", observed={"model": "unknown"})

    def test_preliminary_and_self_review_do_not_claim_independence(self):
        self.write_brief(post="", first="")
        for purpose in ("preliminary", "self-review"):
            output = self.check(purpose=purpose, scope=["route-two"])
            self.assertIn(purpose, output)
            self.assertIn("self-review overlap", output)
        self.check("First-draft", purpose="formal")

    def test_formal_identity_requires_real_names_and_normalises_whitespace(self):
        self.check("authorship overlap", reviewer="Alex Smith", authors={"aLEX  SMITH": ["*"]})
        self.check("authorship overlap", reviewer=" Alex\tSmith ", authors={"alex smith": ["route-one"]})
        for name in ("N/A", "-", "unknown", "pending", "none"):
            with self.subTest(name=name):
                self.check("named reviewer", reviewer=name)
                self.check("named reviewer", authors={name: ["*"]})
        self.check(reviewer="Alex Smith", authors={"Alex  Smith": ["route-two"], "Sam": ["route-one"]})

    def test_fenced_checkpoints_cannot_supply_formal_evidence(self):
        self.write_brief(post="~~~markdown\n" + POST_DRAFT + "~~~\n")
        self.check("Post-draft teaching-depth checkpoint")
        self.write_brief(first="```markdown\n" + FIRST_DRAFT + "```\n")
        self.check("First-draft reader checkpoint")
        self.write_brief(post=POST_DRAFT.replace("| route_id", "```\n| route_id") + "```\n")
        self.check("expected one route table")

    def test_blocked_decisions_and_non_source_numbers_are_not_evidence(self):
        for decision in ("Blocked. Unsupported transition remains.", "Unverified.", "Retain. Still blocked.",
                         "Not ready. Review outstanding.", "Block audit handoff pending evidence."):
            with self.subTest(decision=decision):
                self.write_brief(post=POST_DRAFT.replace("Retain the example", decision))
                self.check("decision and rationale")
        self.write_brief(post=POST_DRAFT.replace("None |", "None. Blocked. |"))
        self.check("scope reduction")
        for locator in ("Trace 9–12", "Trace lines 1–3.", "Worked-case trace at lines 1–3.",
                        "Trace: lines 1–3.", "Trace on line 2.", "Unverified. See 2025–2026.", "Lines 6–7", "Lines 4–1",
                        "another.md:3", "Lines 0–1"):
            with self.subTest(locator=locator):
                self.write_brief(post=POST_DRAFT.replace("Lines 1–3 explain the outcome", locator))
                self.check("needs a draft source locator")
        self.write_brief(post=POST_DRAFT.replace("Lines 1–3 explain the outcome", "primer.md:1 explains the result"))
        self.check()

    def test_mixed_source_and_trace_evidence_and_resolved_decisions(self):
        for locator in ("Worked-case trace at lines 1–3. Lines 4–5 show the outcome.",
                        "Lines 1–3 show the outcome. The trace at lines 4–5 supplies inputs.",
                        "Lines 1–3 show the code block reproduces the calculation."):
            with self.subTest(locator=locator):
                post = POST_DRAFT.replace("Lines 1–3 explain the outcome", locator)
                self.write_brief(post=post.replace("Retain the example", "Retain. No blocking issue remains."))
                self.check()

    def test_formal_rejects_stale_or_incomplete_first_draft_and_brief(self):
        self.write_brief(first="")
        self.check("First-draft reader checkpoint")
        self.write_brief(first=FIRST_DRAFT.replace("abcdef123", "deadbeef"))
        self.check("Source revision does not match")
        self.write_brief()
        self.brief.write_text(self.brief.read_text().replace("Proposed dependency-led route", "Outline"))
        self.check("Proposed dependency-led route")
        self.write_brief()
        self.brief.write_text(self.brief.read_text().replace("earlier-plan", "later-plan"))
        self.check("Brief SHA-256")
        self.write_brief()
        self.source.write_bytes(b"changed\n" * 5)
        self.check("source bytes differ from declared commit")

    def test_post_draft_requires_all_taught_routes_and_current_evidence(self):
        primary, alternative = POST_DRAFT.splitlines()[-2:]
        for post, message in (
            ("", "Post-draft teaching-depth checkpoint"),
            (POST_DRAFT.replace("REVISION", "deadbeef"), "Draft source revision does not match"),
            (POST_DRAFT.replace("earlier-plan", "TBD"), "Brief revision reviewed"),
            (POST_DRAFT.replace(primary, ""), "missing primary route 'route-one'"),
            (POST_DRAFT.replace(alternative, ""), "missing alternative route 'route-two'"),
            (POST_DRAFT.replace(alternative, "\n" + alternative), "detached post-draft row"),
            (POST_DRAFT + primary + "\n", "duplicate post-draft route"),
            (POST_DRAFT.replace("Lines 4–5 explain the alternative", "Reviewed"), "needs a draft source locator"),
            (POST_DRAFT.replace("Retain the comparison", "not-checked"), "decision and rationale"),
            (POST_DRAFT.replace("Trace | Lines", "Lines"), "malformed post-draft row"),
            (POST_DRAFT.replace(" | None |", " | |"), "scope reduction"),
        ):
            with self.subTest(message=message):
                self.write_brief(post=post)
                self.check(message)

    def test_three_column_life_format(self):
        post = POST_DRAFT.split("| route_id")[0] + """| Route | Case and source evidence | Decision |
|---|---|---|
| route-one | 1–3 show the calculation | Retain |
| route-two | 4–5 compare alternatives | Retain |
"""
        self.write_brief(post=post)
        self.check()
        self.write_brief(post=post.replace("4–5 compare alternatives", "pending"))
        self.check("Case and source evidence")
        # Make the year numbers reachable in the source so this exercises
        # ambiguity rather than the out-of-bounds check.
        self.source.write_bytes(b"source\n" * 2026)
        self.git("add", "primer.md")
        self.git("commit", "-qm", "longer source")
        self.revision = self.git("rev-parse", "HEAD")
        self.write_brief(post=post.replace("4–5 compare alternatives", "2025–2026 renewal dates."))
        self.check("needs a draft source locator")
        self.write_brief(post=post.replace("4–5 compare alternatives", "Lines 2025–2026 compare alternatives."))
        self.check()


if __name__ == "__main__":
    unittest.main()
