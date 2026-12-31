"""Git-backed numerical acceptance tests, using synthetic example records."""

import contextlib
import io
import runpy
import subprocess
import tempfile
import unittest
from pathlib import Path


CHECK = Path(__file__).resolve().parents[1] / "scripts/check/primer_audit.py"
AUDIT = runpy.run_path(str(CHECK))
DECLARATION = "- Numerical coverage: all | python,r | subtotal,change\n"
SUBTOTAL = ("- Numerical result subtotal: verified | 1-2 | renewal-python,renewal-r | "
            "mix_by_group | visits plus admissions at old prices | currency/month, exact cents | "
            "swap groups and expect unchanged labelled costs | A and B reconcile\n")
CHANGE = ("- Numerical result change: verified | 3 | renewal-python,renewal-r | change_from_expected | "
          "difference in benefits | currency/quarter, within 1e-8 | move Expected to last, retain signs | "
          "loss unchanged\n")
GAP = ("- Numerical result subtotal: gap | 1-2 | - | - | - | - | - | "
       "Only the overall total is generated, add A and B to both scripts\n")


class NumericalEvidenceTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        registry = self.root / "maintenance/docs/primer-audit-legacy.json"
        registry.parent.mkdir(parents=True)
        registry.write_text('{"version": 1, "legacy": []}\n')
        examples = self.root / "examples"
        examples.mkdir()
        self.source = self.root / "primer.md"
        self.source.write_text("A: 1728\nB: 3584\nChange: -986.40\n")
        self.manifest = examples / "manifest.toml"
        self.manifest.write_text('''schema_version = 1
[[examples]]
id = "renewal-python"
language = "python"
profile = "python-base"
script = "examples/renewal.py"
[[examples]]
id = "renewal-r"
language = "r"
profile = "r"
script = "examples/renewal.R"
''')
        # Successful scripts deliberately omit the subtotals. Structural evidence
        # can expose a missing declaration's counterpart, not false testimony.
        (examples / "renewal.py").write_text("print(5312)\n")
        (examples / "renewal.R").write_text("print(5312)\n")
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Fixture")
        self.git("add", ".")
        self.git("commit", "-qm", "source and examples")
        self.revision = self.git("rev-parse", "HEAD")
        self.binding = f"- Numerical revision: {self.revision}\n"

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], text=True).strip()

    def check(self, rows, declaration=DECLARATION, binding=None, release="ready", metadata=None):
        brief, audit = self.root / "brief.md", self.root / "audit.md"
        brief.write_text(f"- Source revision: {self.revision}\n" + declaration)
        audit.write_text(
            f"- Audit schema: 2\n- Source revision: {self.revision}\n- Reviewed revision: {self.revision}\n"
            f"- Readiness decision: {metadata or release}\n"
            "## Outline and hierarchy review\n- Source read coverage: 1-3\n"
            "- Rendered contents: **checked**\n"
            "| Actual section and hierarchy at reviewed revision | Purpose and parent/child relationship | Adjacent sibling boundary and rationale | Finding and disposition |\n"
            "|---|---|---|---|\n| Introduction | Establishes context | Precedes foundations | Retain |\n"
            "## Examples\n" + (self.binding if binding is None else binding) + rows +
            "## Release readiness checklist\n- Structural gate: **pass**\n"
            f"- Content gate: **pass**\n- Release readiness: **{release}**\n"
        )
        with contextlib.redirect_stdout(io.StringIO()):
            return "\n".join(AUDIT["validate"](self.root, self.source, brief, audit))

    def test_inventory_and_independent_decisions(self):
        self.assertEqual(self.check(SUBTOTAL + CHANGE), "")
        comparison = "A = 1728 < 5312 and B = 3584 > 1728"
        self.assertEqual(self.check(SUBTOTAL.replace("visits plus admissions at old prices", comparison) + CHANGE), "")
        self.assertIn("missing result records: subtotal", self.check(CHANGE))
        self.assertIn("unknown or duplicate", self.check(CHANGE + CHANGE))
        self.assertIn("unknown or duplicate", self.check(SUBTOTAL + CHANGE.replace("change:", "other:")))
        self.assertIn("unresolved numerical", self.check(GAP + CHANGE, metadata="not-ready"))
        self.assertIn("unresolved numerical", self.check(GAP + CHANGE, release="not-ready", metadata="ready"))
        self.assertEqual(self.check(GAP + CHANGE, release="not-ready"), "")
        self.assertIn("unresolved numerical", self.check(GAP.replace("gap", "not-checked") + CHANGE))
        self.assertIn("unresolved numerical", self.check(GAP + CHANGE, release="not-ready", metadata="ready\n```\n- Readiness decision: not-ready\n```"))
        self.assertIn("unresolved numerical", self.check(GAP + CHANGE, release="not-ready", metadata="not-ready\n- Readiness  decision: ready"))
        self.assertIn("unresolved numerical", self.check(GAP + CHANGE, release="not-ready", metadata="not-ready\n-Readiness decision: ready"))
        self.assertIn("unresolved numerical", self.check(GAP + CHANGE, release="not-ready", metadata="not-ready\n- `Readiness decision`: ready"))
        self.assertIn("unresolved numerical", self.check(GAP + CHANGE, release="not-ready", metadata="not-ready\n- ``Readiness decision``: ready"))
        bypass = ("- Readiness  decision: ready\n## Release readiness checklist\n"
                  "- Content gate: **pass**\n- Release readiness: **not-ready**\n")
        self.assertIn("unresolved numerical", "\n".join(AUDIT["checklist_findings"](bypass, numerical_open=True)))
        self.assertIn("missing result", self.check("~~~\n" + SUBTOTAL + "~~~\n" + CHANGE))

    def test_fence_info_and_unfenced_records_use_the_same_rules(self):
        rows = SUBTOTAL + CHANGE
        invalid = "```markdown `example`\n"
        for prefix in ("", invalid):
            with self.subTest(prefix=prefix):
                self.assertIn("unknown or duplicate result subtotal", self.check(rows + prefix + GAP))
                self.assertIn("unresolved numerical", self.check(
                    GAP + CHANGE, release="not-ready",
                    metadata="not-ready\n" + prefix + "- Readiness decision: ready"))
        for opener, closer in (("```markdown", "```"), ("  ~~~~text `example`", " ~~~~~")):
            with self.subTest(opener=opener):
                example = f"{opener}\n- Source revision: deadbeef\n- Readiness decision: ready\n{GAP}{closer}\n"
                self.assertEqual(self.check(rows + example), "")
                self.assertEqual(self.check(GAP + CHANGE, release="not-ready",
                                            metadata="not-ready\n" + example), "")
                self.assertEqual(self.check(rows, declaration=DECLARATION + example), "")
        self.assertIn("revision", self.check(rows + "- Source revision: deadbeef\n"))

    def test_declared_evidence_is_required_but_ordinary_reviews_are_unchanged(self):
        self.assertIn("Numerical revision", self.check("", binding=""))
        self.assertIn("Numerical coverage", self.check(SUBTOTAL + CHANGE, declaration=""))
        self.assertIn("duplicate identifiers", self.check(SUBTOTAL + CHANGE, declaration=DECLARATION.replace(
            "subtotal,change", "subtotal,subtotal")))
        self.assertIn("Numerical coverage", self.check(SUBTOTAL + CHANGE, declaration=DECLARATION * 2))
        self.manifest.unlink()
        self.assertEqual(self.check("", declaration="", binding=""), "")

    def test_registered_source_requires_evidence_even_when_both_record_sets_are_absent(self):
        project = self.root / "primer_actuarial_life_insurance"
        project.mkdir()
        self.source = self.source.rename(project / "primer.md")
        self.manifest.parent.rename(project / "examples")
        self.git("add", "-A")
        self.git("commit", "-qm", "register life primer")
        self.revision = self.git("rev-parse", "HEAD")
        self.binding = f"- Numerical revision: {self.revision}\n"
        self.assertIn("Numerical coverage", self.check("", declaration="", binding=""))
        self.assertIn("Numerical revision", self.check("", binding=""))
        self.assertIn("python, r", self.check(SUBTOTAL + CHANGE, declaration=DECLARATION.replace("python,r", "r")))
        self.assertEqual(self.check(SUBTOTAL + CHANGE), "")

    def test_verified_fields_and_manifest_references(self):
        for old, new, diagnostic in (
            ("renewal-r", "unknown", "unknown example"),
            (",renewal-r", "", "missing promised"),
            ("1-2", "2-4", "invalid source lines"),
            ("1-2", "3-1", "invalid source lines"),
            ("verified", "executed", "invalid numerical status"),
            ("mix_by_group", "-", "incomplete verification"),
            ("visits plus admissions at old prices", "TODO", "incomplete verification"),
            ("visits plus admissions at old prices", "FIXME", "incomplete verification"),
            ("visits plus admissions at old prices", "not-checked", "incomplete verification"),
            ("visits plus admissions at old prices", "MISSING — no benchmark", "incomplete verification"),
            ("visits plus admissions at old prices", "`MISSING`", "incomplete verification"),
            ("visits plus admissions at old prices", "`not-checked`", "incomplete verification"),
            ("visits plus admissions at old prices", "**TODO**", "incomplete verification"),
            ("visits plus admissions at old prices", "TODO: independently derive", "incomplete verification"),
            ("visits plus admissions at old prices", "<benchmark> (pending)", "incomplete verification"),
            ("visits plus admissions at old prices", "****", "incomplete verification"),
            ("swap groups and expect unchanged labelled costs", "pending", "incomplete verification"),
            ("A and B reconcile", "-", "finding or remaining work"),
            ("| currency/month, exact cents", "", "eight nonempty"),
        ):
            with self.subTest(old=old, new=new):
                self.assertIn(diagnostic, self.check(SUBTOTAL.replace(old, new) + CHANGE))

    def test_numerical_revision_binds_source_manifest_and_examples(self):
        rows = SUBTOTAL + CHANGE
        self.assertIn("Numerical revision", self.check(rows, binding="- Numerical revision: HEAD\n"))
        for path in (self.manifest, self.root / "examples/renewal.R", self.source):
            previous = path.read_bytes()
            path.write_bytes(previous + b"\n")
            self.assertIn("changed since numerical revision", self.check(rows))
            path.write_bytes(previous)
        self.manifest.write_bytes(self.manifest.read_bytes() + b"\n")
        self.git("commit", "-qam", "example-only update")
        later = self.git("rev-parse", "HEAD")
        self.assertEqual(self.check(rows, binding=f"- Numerical revision: {later}\n"), "")
        guard = AUDIT["squash_base_findings"]
        self.assertEqual(guard(self.root, self.root / "audit.md", later), [])
        errors = guard(self.root, self.root / "audit.md", self.revision)
        self.assertEqual(len(errors), 1)
        self.assertIn("numerical revision", errors[0])


if __name__ == "__main__":
    unittest.main()
