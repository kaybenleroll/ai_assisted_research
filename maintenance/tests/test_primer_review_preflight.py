import hashlib
import contextlib
import io
import json
import shutil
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


class ReviewFixture(unittest.TestCase):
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

    def write_brief(self, post=POST_DRAFT, first=FIRST_DRAFT, extra_rows=()):
        brief = FIXTURE.read_text().replace("abcdef1234567", self.revision)
        row = brief.splitlines()[-1]
        for concept in extra_rows:
            brief += row.replace("concept-one", concept) + "\n"
        brief += row.replace("primary", "alternative").replace("route-one", "route-two").replace(
            "concept-one", "concept-two") + "\n"
        brief += row.replace("primary", "reference-only").replace("route-one", "lookup").replace(
            "concept-one", "reference") + "\n\n"
        brief += post.replace("REVISION", self.revision)
        digest = hashlib.sha256(brief.encode()).hexdigest()
        checkpoint = first.replace("abcdef123", self.revision).replace(
            "- Source SHA-256:", f"- Source path: {self.source.relative_to(self.root)}\n- Source SHA-256:")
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


class PrimerReviewPreflightTests(ReviewFixture):
    def test_formal_review_requires_the_promised_inventory_even_after_rehashing(self):
        declaration = "- Numerical coverage: all | python,r | net,total\n"
        for project in ("primer_actuarial_life_insurance", "primer_actuarial_general_insurance",
                        "primer_actuarial_health_insurance"):
            with self.subTest(project=project):
                directory = self.root / project
                directory.mkdir()
                self.brief = directory / f"{project}.brief.md"
                self.source = directory / f"{project}.md"
                self.source.write_bytes(b"source\n" * 5)
                (directory / "Justfile").write_text(f'SOURCE_MD := "{project}.md"\n')
                self.git("add", project)
                self.git("commit", "-qm", "source for " + project)
                self.revision = self.git("rev-parse", "HEAD")
                self.write_brief()
                self.check("Numerical coverage")
                self.check(purpose="preliminary")
                self.write_brief(post=POST_DRAFT + "\n" + declaration)
                self.check()

        for invalid in ("~~~\n" + declaration + "~~~\n", declaration * 2,
                        declaration.replace("all", "sample"), declaration.replace("python,r", "python"),
                        declaration.replace("python,r", "r"), declaration.replace("python,r", "python,r,sql"),
                        declaration.replace("net,total", "net,net"), declaration.replace("net,total", "")):
            with self.subTest(declaration=invalid):
                self.write_brief(post=POST_DRAFT + "\n" + invalid)
                self.check("preflight failed")
        self.write_brief(first=FIRST_DRAFT + declaration)
        self.check("outside the first-draft checkpoint")

    def test_scoped_cross_review_with_unknown_runtime_and_historical_plan(self):
        output = self.check()
        self.assertIn("formal, no declared overlap", output)
        receipt = json.loads(output.splitlines()[-1])
        self.assertEqual(receipt["declaration"], self.assignment)
        self.assertEqual(receipt["source_revision"], self.revision)
        self.assertEqual(receipt["brief_sha256"], hashlib.sha256(self.brief.read_bytes()).hexdigest())

    def test_reviewer_verifies_the_actual_assignment_and_current_inputs(self):
        binding = self.check().splitlines()[-1]
        self.record.write_text(binding)
        command = [sys.executable, "-I", str(SCRIPT), str(self.brief), self.revision,
                   str(self.source), str(self.record), "--reviewer", "Alex", "--scope", "route-one"]
        for field, value, error in ((None, None, ""), (-3, "Sam", "actual reviewer"),
                                    (-1, "*", "actual scope"), (-1, "route-one/concept-one", "actual scope")):
            with self.subTest(value=value):
                args = command.copy()
                if field:
                    args[field] = value
                result = subprocess.run(args, capture_output=True, text=True)
                self.assertEqual(result.returncode, int(bool(error)), result.stderr)
                self.assertIn(error, result.stderr)
        self.brief.write_text(self.brief.read_text() + "\n")
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("stale or mismatched assignment", result.stderr)

    @unittest.skipUnless(shutil.which("just"), "just unavailable")
    def test_verifier_passes_literal_arguments_and_whole_primer_scope(self):
        reviewer = "Reviewer $literal"
        self.record.write_text(self.check(reviewer=reviewer, scope=["*"], authors={"Sam": ["*"]}).splitlines()[-1])
        result = subprocess.run(["just", "primer-review-verify", str(self.brief), self.revision,
                                 str(self.source), str(self.record), reviewer, "*"], cwd=ROOT,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("formal assignment verified", result.stdout)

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
        self.check("authorship overlap", authors={"`Alex`": ["*"]})
        self.check("authorship overlap", reviewer="`Alex`", authors={"Alex": ["*"]})
        self.check("authorship overlap", authors={"` Alex `": ["*"]})
        self.check("authorship overlap", reviewer="`` \t Alex \t ``", authors={"Alex": ["*"]})
        self.check("duplicate author", authors={"Sam": ["route-one"], "` sam `": ["route-two"]})
        self.check("declare author", authors={"` \t `": ["*"]})
        self.check("declare reviewer", reviewer=" ` ` ")
        self.check("authorship overlap", reviewer="Alex Smith", authors={"aLEX  SMITH": ["*"]})
        self.check("authorship overlap", reviewer=" Alex\tSmith ", authors={"alex smith": ["route-one"]})
        for name in ("N/A", "-", "unknown", "pending", "none"):
            with self.subTest(name=name):
                self.check("named reviewer", reviewer=name)
                self.check("named reviewer", authors={name: ["*"]})
        self.check(reviewer="Alex Smith", authors={"Alex  Smith": ["route-two"], "Sam": ["route-one"]})

    def test_code_span_normalisation_is_idempotent_and_preserves_literal_names(self):
        from primer_markdown import clean_field
        for value, expected in ((" ` Alex   Smith ` ", "Alex Smith"),
                                ("`` ` formal_reader_review ` ``", "formal_reader_review"),
                                ("`   `", ""), ("Review`2026", "Review`2026"),
                                ("` * `", "*"), ("__author__", "__author__")):
            with self.subTest(value=value):
                normalised = clean_field(value)
                self.assertEqual(normalised, expected)
                self.assertEqual(clean_field(normalised), expected)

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


class ReviewAcceptanceTests(ReviewFixture):
    def setUp(self):
        super().setUp()
        self.audit = self.root / "primer.audit.md"
        registry = self.root / "maintenance/docs/primer-audit-legacy.json"
        registry.parent.mkdir(parents=True)
        registry.write_text('{"version": 1, "legacy": []}')
        self.validate = runpy.run_path(str(SCRIPT.with_name("primer_audit.py")))["validate"]
        self.binding = json.loads(self.check(scope=["*"], authors={"Sam": ["*"]}).splitlines()[-1])
        self.audit_text = (
            f"# Audit\n- Audit schema: 2\n- Source revision: {self.revision}\n"
            f"- Reviewed revision: {self.revision}\n- Reviewer(s): Alex\n"
            "- Starting branch: feature/test\n- Audit revision: first\n- Date: 2026-12-31\n"
            "- Brief reviewed: primer.brief.md\n- Review boundary: whole document\n"
            "- Core-concept depth matrix: below\n- Readiness decision: not-ready\n"
            "## Outline and hierarchy review\n- Source read coverage: 1-5\n"
            "- Rendered contents: **not-checked**\n"
            "## Release readiness checklist\n- Content gate: **pass**\n"
            "- Structural gate: **not-checked**\n- Release readiness: **not-ready**\n"
            "## Adversarial depth gate\n"
            "| Route ID | Route tier | Concept ID | Reviewer | Evidence revision | Status | Finding | Scope decision | "
            "Explanation locator | Example/action locator | Interpretation locator | Limitation locator |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|---|\n"
            f"| route-one | primary | concept-one | Alex | {self.revision} | verified | Original finding | retain | "
            "primer.md:1 | primer.md:2 | primer.md:3 | primer.md:4 |\n"
            f"| route-two | alternative | concept-two | Alex | {self.revision} | verified | Second finding | retain | "
            "primer.md:1 | primer.md:2 | primer.md:3 | primer.md:4 |\n"
            f"| lookup | reference-only | reference | Alex | {self.revision} | verified | Reference finding | retain | "
            "primer.md:1 | primer.md:2 | primer.md:3 | primer.md:4 |\n"
        )

    def findings(self, text):
        self.audit.write_text(text)
        with contextlib.redirect_stdout(io.StringIO()):
            return "\n".join(self.validate(self.root, self.source, self.brief, self.audit))

    def bound(self, *bindings):
        lines = "".join(f"- Formal review assignment: {json.dumps(item)}\n" for item in bindings)
        return self.audit_text.replace("# Audit\n", "# Audit\n" + lines)

    def test_m2_covers_each_listing_and_full_script_at_its_own_revision(self):
        # The health primer splits one runnable script across several listings.
        self.source.write_text(
            "```{.r #ledger}\nclaims <- c(2, 4)\n```\n"
            "~~~{#paid .r}\npaid <- sum(claims)\n~~~\n"
            "```python\nnet = total - excess\n```\n"
            "```text\noutput only\n```\n")
        self.git("commit", "-qam", "publish listings")
        self.revision = self.git("rev-parse", "HEAD")
        examples = self.root / "examples"
        examples.mkdir()
        script = examples / "runoff.R"
        script.write_text("claims <- c(2, 4)\npaid <- sum(claims)\nstopifnot(paid == 6)\n")
        (examples / "net.py").write_text("total, excess = 10, 4\nnet = total - excess\n")
        (examples / "manifest.toml").write_text(
            'schema_version = 1\n[[examples]]\nid="ledger"\nscript="examples/runoff.R"\n'
            'language="r"\nprofile="r"\n')
        self.git("add", "examples")
        self.git("commit", "-qm", "publish scripts")
        scripts = self.git("rev-parse", "HEAD")
        header = f"- Script revision: {scripts}\n"
        r = "- M2 r | #ledger, #paid | examples/runoff.R | "
        py = "- M2 python | L7 | examples/net.py | "
        draft = (header + r + "revised | Split records from checks | Sum `claims` into `paid`\n"
                 + py + "exception | Grouped inputs | `net` names the payout | Scalar excess is fixed\n")
        for mutation, error in (
                ("", "Script revision"),
                (header, "missing M2"),
                (draft.split(py)[0], "L7"),
                (draft.replace("#ledger, #paid", "#ledger"), "#paid"),
                (draft.replace("#paid", "#ledger"), "duplicate"),
                (draft.replace("M2 r", "M2 python"), "mismatched"),
                (draft.replace("L7", "L9"), "unknown"),
                (draft.replace("examples/net.py", "-"), "examples/net.py"),
                (draft.replace("Split records from checks", "OK"), "record layout"),
                (draft.replace("`claims`", "`claim`"), "quote a code fragment from #ledger"),
                (draft.replace(" | Scalar excess is fixed", ""), "reason"),
                (draft.replace("Scalar excess is fixed", "TBD"), "rationale"),
                (draft.replace("exception", "not-applicable"), "exception"),
                (draft.replace(scripts, self.revision), "Script revision"),
                ("~~~md\n" + draft + "~~~\n", "Script revision")):
            with self.subTest(mutation=mutation):
                self.write_brief(first=FIRST_DRAFT + mutation)
                self.check(error)
        for subcheck in ("code", "standalone"):
            self.write_brief(first=FIRST_DRAFT.replace(
                f"Subcheck {subcheck}: checked | Reviewed relevant material",
                f"Subcheck {subcheck}: not-applicable | no examples") + draft)
            self.check("require a checked")
        self.write_brief(first=FIRST_DRAFT + draft)
        binding = json.loads(self.check(scope=["*"], authors={"Sam": ["*"]}).splitlines()[-1])
        self.audit_text = self.audit_text.replace(self.binding["source_revision"], self.revision).replace(
            "Source read coverage: 1-5", "Source read coverage: 1-12")
        audit = self.bound(binding) + "\n## Code readability\n\n"
        self.assertIn("missing M2", self.findings(audit))
        review = (r + "verified | Alex | The sum names `paid` separately from the input `claims`.\n"
                  + py + "verified | Alex | `net` follows a single labelled subtraction.\n")
        self.assertEqual(self.findings(audit + review), "")
        for mutation, error in (
                (review.split(py)[0], "L7"),
                (review.replace("Alex", "Sam"), "unknown formal reviewer"),
                (review.replace("`paid`", "paid").replace("`claims`", "claims"), "quote"),
                ("~~~~md\n" + review + "~~~~\n", "missing M2")):
            with self.subTest(mutation=mutation):
                self.assertIn(error, self.findings(audit + mutation))
        for status in ("gap", "not-checked"):
            opened = audit + review.replace("verified", status)
            self.assertEqual(self.findings(opened), "")
            self.assertIn("unresolved M2", self.findings(opened.replace("not-ready", "ready")))
        original = script.read_bytes()
        script.write_bytes(original + b"# changed standalone check only\n")
        self.check("differs from Script revision")
        self.assertIn("differs from Script revision", self.findings(audit + review))
        script.write_bytes(original)
        (examples / "new.py").write_text("print(1)\n")
        self.check("missing from Script revision")

    def test_m2_scoped_cross_review_covers_each_declared_item(self):
        self.source.write_text("source\n" * 5 + "```r\npaid <- 3\n```\n")
        self.git("commit", "-qam", "publish listing")
        self.revision = self.git("rev-parse", "HEAD")
        self.audit_text = self.audit_text.replace(self.binding["source_revision"], self.revision).replace(
            "Source read coverage: 1-5", "Source read coverage: 1-8").replace(
            "Reviewer(s): Alex", "Reviewer(s): Alex, Sam").replace(
            "concept-two | Alex", "concept-two | Sam")
        authors = {"Alex": ["route-two"], "Sam": ["route-one", "lookup"]}
        draft = "- M2 r | L6 | - | retain | Blank line splits groups | Name `paid` for claims\n"
        review = "- M2 r | L6 | - | verified | Alex | Route two `paid` makes the result clear.\n"

        def cross_review(extra, record=draft):
            self.write_brief(first=FIRST_DRAFT + record + extra)
            bindings = [json.loads(self.check(scope=scope, reviewer=name, authors=authors).splitlines()[-1])
                        for name, scope in (("Alex", ["route-one", "lookup"]), ("Sam", ["route-two"]))]
            return self.bound(*bindings) + "\n## Code readability\n\n"

        self.assertIn("whole-primer", self.findings(cross_review("") + review))
        mapped = cross_review("- Code scope: route-two/concept-two | L6\n")
        self.assertIn("outside", self.findings(mapped + review))
        self.assertEqual(self.findings(mapped + review.replace("Alex", "Sam")), "")
        self.write_brief(first=FIRST_DRAFT + draft + "- Code scope: unknown | L6\n")
        self.check("unknown")
        self.write_brief(first=FIRST_DRAFT + draft + "- Code scope: route-two | L6, L6\n")
        self.check("duplicate")
        self.source.write_text(self.source.read_text() + "```r {#result}\nprint(paid)\n```\n")
        examples = self.root / "examples"
        examples.mkdir()
        (examples / "runoff.R").write_text("paid <- 3\nprint(paid)\n")
        self.git("add", "examples", "primer.md")
        self.git("commit", "-qm", "publish shared script")
        current = self.git("rev-parse", "HEAD")
        self.audit_text = self.audit_text.replace(self.revision, current).replace(
            "Source read coverage: 1-8", "Source read coverage: 1-11")
        self.revision = current
        group = "L6, #result | examples/runoff.R"
        paired = f"- Script revision: {current}\n" + draft.replace("L6 | -", group)
        finding = review.replace("L6 | -", group).replace("Alex", "Sam")
        for extra, error in (("", "whole-primer"), ("- Code scope: route-one | examples/runoff.R\n", "outside"),
                             ("- Code scope: route-two, route-one | examples/runoff.R\n", "outside")):
            audit = cross_review("- Code scope: route-two | L6, #result\n" + extra, paired)
            self.assertIn(error, self.findings(audit + finding))
        audit = cross_review("- Code scope: route-two | L6, examples/runoff.R\n", paired)
        self.assertIn("#result: require a whole-primer", self.findings(audit + finding))
        audit = cross_review("- Code scope: route-two | L6, #result, examples/runoff.R\n", paired)
        self.assertEqual(self.findings(audit + finding), "")

    def test_m2_manifest_only_fences_and_companion_bytes(self):
        examples = self.root / "examples"
        examples.mkdir()
        manifest = examples / "manifest.toml"
        manifest.write_text('schema_version = 1\n[[examples]]\nid="q"\nlanguage="r"\nprofile="r"\n'
                            'markdown="example.md"\nfence="q"\n')
        companion = self.root / "example.md"
        companion.write_text("```r {#q}\npaid <- 3\n```\n")
        self.git("add", "examples", "example.md")
        self.git("commit", "-qm", "companion fence")
        header = f"- Script revision: {self.git('rev-parse', 'HEAD')}\n"
        draft = FIRST_DRAFT.replace("standalone: checked", "standalone: not-applicable")
        self.write_brief(first=draft.replace("code: checked", "code: not-applicable"))
        self.check("Script revision")
        self.write_brief(first=draft + header)
        self.check("missing M2", "example.md#q")
        record = "- M2 r | example.md#q | - | retain | Labelled payment | `paid` is the net amount\n"
        self.write_brief(first=draft + header + record)
        binding = json.loads(self.check(scope=["*"], authors={"Sam": ["*"]}).splitlines()[-1])
        audit = self.bound(binding) + ("\n## Code readability\n\n- M2 r | example.md#q | - | verified | "
                                       "Alex | `paid` names the result.\n")
        self.assertEqual(self.findings(audit), "")
        # A rebound brief cannot make the companion disappear from a direct Git audit.
        original = self.brief.read_text()
        self.brief.write_text(original.replace("Source path: primer.md", "Source path: example.md").replace(record, ""))
        binding["brief_sha256"] = hashlib.sha256(self.brief.read_bytes()).hexdigest()
        self.assertIn("recorded source path", self.findings(self.bound(binding)))
        self.check("recorded source path")
        self.brief.write_text(original)
        companion.write_text(companion.read_text().replace("3", "8"))
        self.check("example.md differs")
        self.source.write_text("source\n" * 5 + companion.read_text())
        manifest.write_text(manifest.read_text().replace("example.md", "primer.md"))
        self.git("commit", "-qam", "move fence into main text")
        self.revision = self.git("rev-parse", "HEAD")
        record = record.replace("example.md#q", "#q")
        self.write_brief(first=draft + record)
        self.check("Script revision")
        self.write_brief(first=draft + f"- Script revision: {self.revision}\n" + record)
        self.check()
        manifest.write_text(manifest.read_text() + "# revised manifest only\n")
        self.check("manifest.toml differs")

    def test_m2_hash_in_script_filename_does_not_create_a_companion_fence(self):
        examples = self.root / "examples"
        examples.mkdir()
        (examples / "net#case.R").write_text("net <- 3\n")
        (examples / "manifest.toml").write_text(
            'schema_version = 1\n[[examples]]\nid="q"\nlanguage="r"\nprofile="r"\nscript="examples/net#case.R"\n')
        self.git("add", "examples")
        self.git("commit", "-qm", "publish script with hash in filename")
        prefix = "- M2 r | - | examples/net#case.R | "
        first = FIRST_DRAFT + f"- Script revision: {self.git('rev-parse', 'HEAD')}\n" + prefix + (
            "retain | Single operation | `net` names the payout\n")
        self.write_brief(first=first)
        binding = json.loads(self.check(scope=["*"], authors={"Sam": ["*"]}).splitlines()[-1])
        review = "\n## Code readability\n\n" + prefix + "verified | Alex | `net` labels the result.\n"
        self.assertEqual(self.findings(self.bound(binding) + review), "")
        self.write_brief(first=first.replace("standalone: checked", "standalone: not-applicable"))
        self.check("require a checked standalone")
        binding["brief_sha256"] = hashlib.sha256(self.brief.read_bytes()).hexdigest()
        self.assertIn("require a checked standalone", self.findings(self.bound(binding) + review))
        self.write_brief(first=first.replace("- | examples/net#case.R", "examples/net#case.R | -"))
        self.check("M2 listing")

    def test_formal_assignment_is_mandatory_and_matches_current_rows(self):
        self.assertIn("missing Formal review assignment", self.findings(self.audit_text))
        valid = self.bound(self.binding)
        self.assertEqual(self.findings(valid), "")
        self.assertIn("missing Formal review assignment", self.findings("~~~\n" + valid + "~~~\n"))
        self.assertIn("duplicate formal assignment", self.findings(self.bound(self.binding, self.binding)))
        self.assertIn("duplicate formal assignment", self.findings(
            valid.replace("# Audit\n", f"# Audit\n- `Formal review assignment`: {json.dumps(self.binding)}\n")))
        duplicate = "- Numerical reviewer: Alex\n- `Numerical reviewer`: Sam\n"
        self.assertIn("whole-primer", self.findings(valid.replace("# Audit\n", "# Audit\n" + duplicate)))
        self.assertIn("duplicate formal assignment", self.findings(
            valid.replace("# Audit\n", f"# Audit\n- ` Formal review assignment `: {json.dumps(self.binding)}\n")))
        duplicate = "- Numerical reviewer: Alex\n- ` Numerical reviewer `: unrelated\n"
        self.assertIn("whole-primer", self.findings(valid.replace("# Audit\n", "# Audit\n" + duplicate)))
        self.assertIn("Reviewer(s)", self.findings(valid.replace("Reviewer(s): Alex", "Reviewer(s): Alex, ` Alex `")))
        padded = valid.replace("Formal review assignment:", "` Formal review assignment `:").replace(
            "Reviewer(s): Alex", "Reviewer(s): ` Alex `")
        self.assertEqual(self.findings(padded), "")
        self.assertIn("Reviewer(s)", self.findings(valid.replace("Reviewer(s): Alex", "Reviewer(s): Sam")))
        self.assertIn("no matching formal assignment", self.findings(valid.replace("| Alex |", "| Sam |")))
        self.assertIn("stale or mismatched", self.findings(self.bound(self.binding | {"source_revision": "a" * 40})))
        self.brief.write_text(self.brief.read_text() + "\n")
        self.assertIn("stale or mismatched", self.findings(valid))

    def test_health_shaped_partial_matrix_cannot_hide_25_unassigned_rows(self):
        extra = [f"H{number:02}" for number in range(2, 24)]
        self.write_brief(extra_rows=extra)
        name = "review_calculations"
        numerical = json.loads(self.check(reviewer=name, scope=["*"], authors={"Sam": ["*"]}).splitlines()[-1])
        first = next(line for line in self.audit_text.splitlines() if line.startswith("| route-one |"))
        full = self.bound(numerical).replace("Reviewer(s): Alex", f"Reviewer(s): {name}\n- Numerical reviewer: {name}")
        full = full.replace(first, "\n".join([first, *(first.replace("concept-one", item) for item in extra)]))
        full = full.replace("| Alex |", "| health_independent_audit |")
        self.assertEqual(self.findings(full).count("no matching formal assignment"), 25)
        heading = "## Adversarial depth gate"
        decoy = ("\n\n| Route ID | Concept ID | Reviewer | Evidence revision | Status |\n"
                 "|---|---|---|---|---|\n"
                 f"| route-one | concept-one | {name} | {self.revision} | verified |\n")
        self.assertIn("one complete matrix", self.findings(full.replace(heading, heading + decoy)))
        split = full.replace(heading, heading + decoy + "\n## Review findings\n")
        self.assertIn("move the matrix", self.findings(split))
        self.assertIn("incomplete or duplicate depth matrix columns", self.findings(split))
        self.assertIn("missing coverage", self.findings(full.replace(first.replace("| Alex |", "| health_independent_audit |"), "")))
        self.assertIn("no matching brief", self.findings(full.replace("concept-one", "unknown")))
        self.assertIn("duplicate route_id", self.findings(full.replace("H02", "concept-one")))

    def test_rejects_nonformal_overlap_and_underscoped_assignments(self):
        for change, expected in (({"purpose": "preliminary"}, "requires a formal assignment"),
                                 ({"purpose": "self-review"}, "requires a formal assignment"),
                                 ({"authors": {"Alex": ["route-one/concept-one"]}}, "authorship overlap"),
                                 ({"scope": ["route-one"]}, "route-two/concept-two")):
            with self.subTest(change=change):
                mapped = self.binding["declaration"] | change
                self.assertIn(expected, self.findings(self.bound(self.binding | {"declaration": mapped})))

    def test_multi_reviewer_cross_review_and_numerical_scope(self):
        authors = {"Alex": ["route-two"], "Sam": ["route-one", "lookup"]}
        alex = json.loads(self.check(authors=authors, scope=["route-one/concept-one", "lookup"]).splitlines()[-1])
        sam = json.loads(self.check(authors=authors, reviewer="Sam", scope=["route-two"]).splitlines()[-1])
        valid = self.bound(alex, sam).replace("Reviewer(s): Alex", "Reviewer(s): Alex, Sam").replace(
            "concept-two | Alex", "concept-two | Sam")
        self.assertEqual(self.findings(valid), "")
        different = sam | {"declaration": sam["declaration"] | {"authors": {"Alex": ["route-two"]}}}
        self.assertIn("agree on disclosed authors", self.findings(valid.replace(json.dumps(sam), json.dumps(different))))
        self.assertIn("whole-primer", self.findings(valid.replace("# Audit\n", "# Audit\n- Numerical reviewer: Sam\n")))
        self.assertIn("route-one/concept-one", self.findings(valid.replace("concept-one | Alex", "concept-one | Sam")))

    def test_retaining_concept_rows_requires_fresh_code_review_after_script_change(self):
        script = self.root / "examples/net.py"
        script.parent.mkdir()
        script.write_text("net = 2\n")
        self.git("add", "examples")
        self.git("commit", "-qm", "publish script")

        def review():
            self.write_brief(first=FIRST_DRAFT + f"- Script revision: {self.git('rev-parse', 'HEAD')}\n"
                             "- M2 python | - | examples/net.py | retain | Single operation | `net` names the payout\n")
            binding = json.loads(self.check(scope=["*"], authors={"Sam": ["*"]}).splitlines()[-1])
            return self.bound(binding) + "\n## Code readability\n\n"

        record = "- M2 python | - | examples/net.py | verified | Alex | `net` names the result.\n"
        self.audit.write_text(review() + record)
        self.git("add", "primer.brief.md", "primer.audit.md")
        self.git("commit", "-qm", "first code review")
        previous = self.git("rev-parse", "HEAD")
        script.write_text("net = 2  # payment after excess\n")
        self.git("commit", "-qam", "explain payment")
        current = review().replace("# Audit\n", f"# Audit\n- Retained review: {previous} | Alex\n")
        self.assertIn("missing M2", self.findings(current))
        self.assertEqual(self.findings(current + record.replace("names the result", "now explains the excess")), "")

    def test_retained_rows_need_unchanged_evidence_and_current_oversight(self):
        self.audit.write_text(self.bound(self.binding))
        self.git("add", "primer.brief.md", "primer.audit.md")
        self.git("commit", "-qm", "historical review")
        previous = self.git("rev-parse", "HEAD")
        current = self.binding | {"declaration": self.binding["declaration"] | {"reviewer": "Lee"}}
        carried = self.bound(current).replace("Reviewer(s): Alex", "Reviewer(s): Lee").replace(
            "# Audit\n", f"# Audit\n- Retained review: {previous} | Lee\n")
        self.assertEqual(self.findings(carried), "")
        for scope in ("*", "route-one", "route-one/concept-one"):
            with self.subTest(scope=scope):
                change = current["declaration"] | {"authors": {"` alex `": [scope], "Sam": ["*"]}}
                conflict = carried.replace(json.dumps(current), json.dumps(current | {"declaration": change}))
                self.assertIn("route-one/concept-one: retained reviewer Alex has current declared authorship overlap",
                              self.findings(conflict))
        disjoint = current["declaration"] | {"authors": {"Alex": ["route-one"], "Sam": ["*"]}}
        fresh = carried.replace(json.dumps(current), json.dumps(current | {"declaration": disjoint})).replace(
            "concept-one | Alex", "concept-one | Lee")
        self.assertEqual(self.findings(fresh), "")
        for original, changed in (("Finding | Scope decision", "Scope decision | Finding"),
                                  ("Interpretation locator | Limitation locator", "Limitation locator | Interpretation locator")):
            self.assertIn("no unchanged rows", self.findings(carried.replace(original, changed)))
        self.assertIn("no matching formal assignment", self.findings(carried.replace("Original finding", "New finding")))
        self.assertIn("no matching formal assignment", self.findings(carried.replace("| Alex |", "| Sam |", 1)))
        self.assertIn("whole-primer", self.findings(carried.replace("| Lee\n", "| Alex\n")))
        self.assertIn("current Git history", self.findings(carried.replace(previous, "0" * 40)))
        self.assertIn("requires a formal assignment", self.findings(carried.replace('"formal"', '"preliminary"')))
        self.audit.write_text(self.audit_text.replace("Reviewer(s): Alex", "Reviewer(s): Alex, preliminary"))
        self.git("commit", "-qam", "preliminary review")
        self.assertIn("preliminary or self-review", self.findings(carried.replace(previous, self.git("rev-parse", "HEAD"))))

    def test_prior_authorship_cannot_be_omitted_from_current_retention_review(self):
        # The old reviewer checked all rows. FixtureReviewer authored only
        # the first concept, and later revisited the second finding.
        prior = json.loads(self.check(scope=["*"], authors={
            "Sam": ["*"], "` FixtureReviewer `": ["route-one/concept-one"]}).splitlines()[-1])
        self.audit.write_text(self.bound(prior))
        self.git("add", "primer.brief.md", "primer.audit.md")
        self.git("commit", "-qm", "historical review with disclosed authorship")
        previous = self.git("rev-parse", "HEAD")

        def carried(reviewer):
            current = json.loads(self.check(reviewer=reviewer, scope=["*"],
                                            authors={"Sam": ["*"]}).splitlines()[-1])
            return self.bound(current).replace("Reviewer(s): Alex", f"Reviewer(s): {reviewer}").replace(
                "# Audit\n", f"# Audit\n- Retained review: {previous} | {reviewer}\n").replace(
                "concept-two | Alex", f"concept-two | {reviewer}").replace("Second finding", "New finding")

        self.assertEqual(self.findings(carried("Lee")), "")
        self.assertIn("FixtureReviewer has historical declared authorship overlap",
                      self.findings(carried("FixtureReviewer")))
        self.assertIn("historical declared authorship overlap", self.findings(carried("fixturereviewer")))

    def test_retained_assignment_must_validate_against_the_committed_pair(self):
        self.git("add", "primer.brief.md")
        for original, error in (
                (self.audit_text, "missing Formal review assignment"),
                (self.bound(self.binding | {"brief_sha256": "0" * 64}), "stale or mismatched assignment"),
                (self.bound(self.binding | {"declaration": self.binding["declaration"] |
                                            {"authors": {"Alex": ["*"]}}}), "authorship overlap"),
                (self.bound(self.binding | {"declaration": self.binding["declaration"] |
                                            {"scope": ["route-one"]}}), "no matching historical formal assignment")):
            with self.subTest(error=error):
                self.audit.write_text(original)
                self.git("add", "primer.audit.md")
                self.git("commit", "-qm", "historical review")
                previous = self.git("rev-parse", "HEAD")
                binding = self.binding | {"declaration": self.binding["declaration"] | {"reviewer": "Lee"}}
                carried = self.bound(binding).replace("Reviewer(s): Alex", "Reviewer(s): Lee").replace(
                    "# Audit\n", f"# Audit\n- Retained review: {previous} | Lee\n")
                self.assertIn(error, self.findings(carried))

    def test_exact_legacy_pairs_can_supply_retained_rows_but_changed_source_cannot(self):
        import primer_audit
        import primer_draft_check as draft
        import primer_review_acceptance as acceptance
        baseline = "e84d21ebce118e3c5f46f933e360c3ab413277f8"
        # Use the pinned snapshot even when a later branch revises a primer.
        checkout = self.root / "baseline"
        subprocess.run(["git", "clone", "-q", "--shared", "--no-checkout", str(ROOT), str(checkout)], check=True)
        justfiles = [str(Path(path).with_name("Justfile")) for path in draft.LEGACY_BASELINE]
        subprocess.run(["git", "checkout", baseline, "--", *justfiles], cwd=checkout, check=True)
        for path in draft.LEGACY_BASELINE:
            with self.subTest(brief=path):
                source, brief, audit = primer_audit.project_paths(checkout, Path(path).parent.name)
                paths = [str(item.relative_to(checkout)) for item in (source, brief, audit)]
                subprocess.run(["git", "checkout", baseline, "--", *paths], cwd=checkout, check=True)
                revision = primer_audit.metadata(audit.read_text(), require_source=True)["Source revision"]
                concepts, reviews = acceptance._rows(brief.read_text(), audit.read_text(), historical=True)
                retained, authors = acceptance._historical_rows(
                    checkout, source, brief, audit, revision, baseline, concepts, reviews)
                self.assertEqual(retained, reviews.keys())
                self.assertEqual(authors, {})
                if draft.approved_legacy(path, brief.read_bytes(), source.read_bytes()):
                    with self.assertRaisesRegex(ValueError, "valid historical evidence"):
                        acceptance._historical_rows(checkout, self.source, brief, audit, revision, baseline, concepts, reviews)


if __name__ == "__main__":
    unittest.main()
