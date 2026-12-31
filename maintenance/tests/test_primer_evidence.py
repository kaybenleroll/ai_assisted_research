import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check/primer_evidence.py"
SPEC = importlib.util.spec_from_file_location("primer_evidence", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


BRIEF = """# Primer brief: Test

- Issue and milestone: #400 validator
- Brief revision: brief-1
- Source revision: abcdef1234567
- Reader: engineers
- Prerequisites: Python
- Problem and motivation: test
- Intended outcome: test
- Scope: test
- Exclusions: test
- Proposed dependency-led route: test
- Teaching-case contract: test
- Core-concept depth matrix: below
- Route classification and teaching spines: below

## Core-concept depth matrix

| Route tier | Route ID | Concept ID | Reader action | Mechanism or reasoning | Significance | Teaching device | Worked evidence | Interpretation | Limitations | Downstream use | Evidence/source plan |
|---|---|---|---|---|---|---|---|---|---|---|
| primary | route-one | concept-one | do it | explain it | matters | example | result | meaning | boundary | downstream | source |
"""


AUDIT = """# Primer audit: Test

- Starting branch: issue/400-test
- Audit revision: audit-1
- Source revision: abcdef1234567
- Reviewer(s): reviewer
- Date: 2026-11-10
- Reviewed revision: abcdef1234567
- Brief reviewed: docs/brief.md
- Review boundary: whole document
- Core-concept depth matrix: below
- Readiness decision: ready

## Adversarial depth gate

| Route tier | Route ID | Concept ID | Explanation locator | Example/action locator | Interpretation locator | Limitation locator | Evidence revision | Reviewer | Status | Finding | Scope decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| primary | route-one | concept-one | primer.md:10 | primer.md:20 | primer.md:30 | primer.md:40 | abcdef1234567 | reviewer | verified | checked | retained |

## Route transition evidence

| route_id | concept_id(s) | transition (from to) | linked input and reader operation | intermediate reasoning or decision | result | interpretation | material limitation | execution status | gap and reader consequence |
|---|---|---|---|---|---|---|---|---|---|
| route-one | concept-one | input to result | input and operation | reasoning | result | interpretation | limitation | illustrative | none |
"""


class PrimerEvidenceTests(unittest.TestCase):
    def files(self, audit=AUDIT, brief=BRIEF):
        temp = tempfile.TemporaryDirectory()
        root = Path(temp.name)
        b, a = root / "brief.md", root / "audit.md"
        b.write_text(brief, encoding="utf-8")
        a.write_text(audit, encoding="utf-8")
        self.addCleanup(temp.cleanup)
        return b, a

    def test_populated_unmodified_template_passes_and_statuses_block(self):
        template = (SCRIPT.parents[2] / "docs/templates/primer-audit.md").read_text(encoding="utf-8")
        metadata = {
            "Audit revision": "audit-1", "Source revision": "abcdef1234567",
            "Starting branch": "infra/407-test", "Reviewer(s)": "reviewer",
            "Date": "2026-11-10", "Reviewed revision": "abcdef1234567",
            "Brief reviewed": "docs/brief.md at brief-1", "Review boundary": "whole document",
            "Core-concept depth matrix": "below", "Readiness decision": "ready",
        }
        lines = template.splitlines()
        for i, line in enumerate(lines):
            for field, value in metadata.items():
                if line.startswith(f"- {field}:"):
                    lines[i] = f"- {field}: {value}"
        audit = "\n".join(lines)
        depth_row = ("| route-one | primary | concept-one | primer.md:10 | primer.md:20 | "
                     "primer.md:30 | primer.md:40 | abcdef1234567 | reviewer | verified | checked | retained |")
        transition_row = ("| route-one | concept-one | input to result | input and operation | reasoning | "
                          "result | interpretation | limitation | illustrative | none |")
        audit = audit.replace("| | | | | | | | | | | | |", depth_row, 1)
        audit = audit.replace("| | | | | | | | | | |", transition_row, 1)
        self.assertEqual(MODULE.validate(*self.files(audit=audit)), [])
        for tier in ("primary", "alternative"):
            for status in ("gap", "not-checked"):
                with self.subTest(tier=tier, status=status):
                    changed_brief = BRIEF.replace("| primary |", f"| {tier} |")
                    changed_audit = audit.replace("| route-one | primary |", f"| route-one | {tier} |").replace(
                        "| verified | checked | retained |", f"| {status} | checked | retained |")
                    errors = MODULE.validate(*self.files(audit=changed_audit, brief=changed_brief))
                    self.assertTrue(any(f"blocking {status}" in error for error in errors), errors)

    def test_valid_revision_bound_matrix(self):
        self.assertEqual(MODULE.validate(*self.files()), [])

    def test_explicit_brief_only_mode_needs_no_audit(self):
        brief, audit = self.files()
        audit.unlink()
        command = [sys.executable, "-I", str(SCRIPT)]
        result = subprocess.run([*command, "--brief-only", str(brief)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("brief structural check passed", result.stdout)
        for args in ([str(brief)], [str(brief), str(audit)], ["--brief-only", str(brief), str(audit)]):
            with self.subTest(args=args):
                result = subprocess.run([*command, *args], capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("Traceback", result.stderr)

    def test_committed_briefs(self):
        briefs = sorted(SCRIPT.parents[3].glob("primer_*/*.brief.md"))
        self.assertTrue(briefs)
        for brief in briefs:
            with self.subTest(brief=brief.name):
                self.assertEqual(MODULE.validate_brief(brief), [])
                audit = brief.with_name(brief.name.replace(".brief.md", ".audit.md"))
                if audit.exists():
                    self.assertEqual(MODULE.validate(brief, audit), [])

    def test_brief_metadata_and_split_rows_are_shared_checks(self):
        missing_labels = BRIEF.replace("Proposed dependency-led route", "Outline").replace(
            "Route classification and teaching spines", "Route table")
        extra = BRIEF.splitlines()[-1].replace("concept-one", "concept-two")
        for separator in ("\n", "\nExplanation.\n", "\n## Notes\n"):
            with self.subTest(separator=separator):
                text = missing_labels + separator + extra + "\n"
                brief, audit = self.files(brief=text)
                errors = MODULE.validate_brief(brief)
                self.assertEqual(MODULE.validate(brief, audit), errors)
                for label in ("Proposed dependency-led route", "Route classification and teaching spines"):
                    self.assertTrue(any(label in error for error in errors), errors)
                line = len(text.splitlines())
                self.assertIn(f"brief:{line}: detached matrix row", "\n".join(errors))

    def test_route_records_and_matrix_tiers(self):
        route_table = ("## Routes\n\n| route_id | tier | spine and handoff |\n"
                       "|---|---|---|\n| route-one | primary | example |\n\n")
        text = BRIEF.replace("## Core-concept", route_table + "## Core-concept")
        self.assertEqual(MODULE.validate_brief(self.files(brief=text)[0]), [])
        for changed, diagnostic in (
            (text.replace("route-one | primary", "route-one | alternative"), "disagrees with matrix"),
            (text.replace("route-one | primary", "bad.id | primary"), "invalid route_id"),
            (text.replace("route-one | primary", "route-one | other"), "invalid route tier"),
            (text.replace("route-one | primary | example", "route-one"), "malformed route row"),
            (text + BRIEF.splitlines()[-1].replace("primary", "alternative").replace(
                "concept-one", "concept-two"), "conflicting tiers"),
        ):
            with self.subTest(diagnostic=diagnostic):
                errors = MODULE.validate_brief(self.files(brief=changed)[0])
                self.assertIn(diagnostic, "\n".join(errors))

    def test_short_first_rows_do_not_hide_column_names(self):
        short = "| primary | route-one |"
        for text in (BRIEF, AUDIT):
            with self.subTest(document=text.splitlines()[0]):
                row = next(line for line in text.splitlines() if line.startswith("| primary |"))
                changed = text.replace(row, short + "\n" + row)
                files = self.files(brief=changed) if text == BRIEF else self.files(audit=changed)
                errors = MODULE.validate(*files)
                self.assertIn("malformed matrix row", "\n".join(errors))
                if text == BRIEF:
                    self.assertEqual(errors, MODULE.validate_brief(files[0]))

    def test_matrix_requires_one_contiguous_table_in_its_section(self):
        matrix = BRIEF.split("## Core-concept depth matrix\n")[1]
        with_concept = BRIEF.replace("| Concept ID |", "| Concept ID | Concept |")
        for changed, diagnostic in (
            (BRIEF + "\n" + matrix, "duplicate matrix table"),
            (BRIEF.replace(matrix, "\n## Other\n" + matrix), "move the matrix"),
            (BRIEF.replace("|---|---|", "|---|oops|", 1), "malformed matrix separator"),
            (BRIEF.replace("| primary | route-one", "|| route-one"), "invalid route tier"),
            (with_concept.replace("| concept-one |", "| concept-one | |"), "missing or placeholder 'Concept'"),
        ):
            with self.subTest(diagnostic=diagnostic):
                errors = MODULE.validate_brief(self.files(brief=changed)[0])
                self.assertIn(diagnostic, "\n".join(errors))

    def test_checkpoint_metadata_cannot_supply_or_override_brief_metadata(self):
        checkpoint = "\n## First-draft reader checkpoint\n\n- Source revision: abcdef1234567\n"
        for value in ("", "- Source revision: invalid\n"):
            with self.subTest(value=value):
                text = BRIEF.replace("- Source revision: abcdef1234567\n", value) + checkpoint
                brief, audit = self.files(brief=text)
                self.assertIn("Source revision", "\n".join(MODULE.validate_brief(brief)))
                self.assertIn("Source revision", "\n".join(MODULE.validate(brief, audit)))
        self.assertEqual(MODULE.validate(*self.files(brief=BRIEF + checkpoint)), [])

    def test_literal_examples_cannot_replace_metadata(self):
        for opener, closer in (("```markdown", "```"), ("  ~~~~text", " ~~~~~"), ("````", "````")):
            with self.subTest(opener=opener):
                example = f"\n{opener}\n- Readiness decision: ready\n- Source revision: wrong\n{closer}\n"
                audit = AUDIT.replace("Readiness decision: ready", "Readiness decision: not-ready")
                audit = audit.replace("| verified |", "| gap |") + example
                self.assertEqual(MODULE.validate(*self.files(audit=audit)), [])
                missing = audit.replace("- Readiness decision: not-ready\n", "")
                self.assertIn("missing metadata 'Readiness decision'", "\n".join(
                    MODULE.validate(*self.files(audit=missing))))
                brief = BRIEF.replace("- Source revision: abcdef1234567", example)
                self.assertIn("Source revision", "\n".join(MODULE.validate_brief(self.files(brief=brief)[0])))

    def test_detached_rows_with_invalid_tiers_or_false_headers(self):
        row = BRIEF.splitlines()[-1].replace("concept-one", "concept-two")
        for tier in ("", "invalid", "primary"):
            for suffix in ("", "|---|---|---|\n"):
                with self.subTest(tier=tier, suffix=suffix):
                    text = BRIEF + "\n## Notes\n\n" + row.replace("primary", tier) + "\n" + suffix
                    line = len(BRIEF.splitlines()) + 4
                    brief, audit = self.files(brief=text)
                    for errors in (MODULE.validate_brief(brief), MODULE.validate(brief, audit)):
                        self.assertIn(f"brief:{line}: detached matrix row", "\n".join(errors))

    def test_matrix_row_inside_handoff_table_is_not_silently_discarded(self):
        handoff = """\n## Route Handoffs and Transfer Challenges

| route_id | Inputs and transformation | Intermediate result and reader operation | Interpretation, boundary and correction |
|---|---|---|---|
| route-one | Inputs | Result | Boundary |
"""
        clean = BRIEF + handoff
        self.assertEqual(MODULE.validate(*self.files(brief=clean)), [])
        row = BRIEF.splitlines()[-1].replace("concept-one", "concept-two")
        for tier in ("primary", "", "invalid"):
            with self.subTest(tier=tier):
                hidden = row.replace("primary", tier)
                text = clean.replace("| route-one | Inputs", hidden + "\n| route-one | Inputs")
                line = text.splitlines().index(hidden) + 1
                brief, audit = self.files(brief=text)
                for errors in (MODULE.validate_brief(brief), MODULE.validate(brief, audit)):
                    self.assertIn(f"brief:{line}: detached matrix row", "\n".join(errors))

    def test_uppercase_ids_match_across_brief_audit_and_transition(self):
        brief = BRIEF.replace("route-one", "GI-PRICING").replace("concept-one", "GI-C01")
        audit = AUDIT.replace("route-one", "GI-PRICING").replace("concept-one", "GI-C01")
        self.assertEqual(MODULE.validate(*self.files(audit=audit, brief=brief)), [])

    def test_ids_reject_punctuation_and_remain_case_sensitive(self):
        brief = BRIEF.replace("route-one", "GI-PRICING").replace("concept-one", "GI-C01")
        audit = AUDIT.replace("route-one", "GI-PRICING").replace("concept-one", "GI-C01")
        invalid = brief.replace("GI-C01", "GI.C01")
        errors = MODULE.validate(*self.files(audit=audit, brief=invalid))
        self.assertTrue(any("invalid concept_id 'GI.C01'" in error for error in errors), errors)
        mismatched = audit.replace("GI-C01", "gi-c01")
        errors = MODULE.validate(*self.files(audit=mismatched, brief=brief))
        self.assertTrue(any("no matching brief" in error for error in errors), errors)
        self.assertTrue(any("missing coverage" in error for error in errors), errors)

    def test_transition_table_is_required_in_its_section(self):
        audit = AUDIT.split("## Route transition evidence")[0]
        errors = MODULE.validate(*self.files(audit=audit))
        self.assertTrue(any("required section 'Route transition evidence'" in e for e in errors))
        self.assertTrue(any("audit transition: required matrix table" in e for e in errors))

    def test_depth_matrix_must_be_unique_complete_and_in_the_current_section(self):
        heading = "## Adversarial depth gate"
        full = AUDIT.split(heading)[1].split("## Route transition evidence")[0]
        decoy = ("\n\n| Route ID | Concept ID | Reviewer | Evidence revision | Status |\n"
                 "|---|---|---|---|---|\n| route-one | concept-one | other | abcdef1234567 | verified |\n")
        for inserted in (decoy, decoy + "\n## Review findings\n", full, "\n## Review findings\n", "\n" + heading):
            errors = MODULE.validate(*self.files(audit=AUDIT.replace(heading, heading + inserted)))
            self.assertTrue(errors, inserted)
        errors = MODULE.validate(*self.files(audit=AUDIT.replace("Finding | Scope decision", "Finding | Finding")))
        self.assertTrue(any("duplicate depth matrix columns" in error for error in errors))
        extra = AUDIT.replace("Finding | Scope decision", "Finding | Scope decision | Reviewer notes")
        self.assertTrue(any("unexpected fields" in error for error in MODULE.validate(*self.files(audit=extra))))
        self.assertEqual(MODULE.validate(*self.files(audit=AUDIT + "\n~~~md\n" + full + "\n~~~\n")), [])

    def test_invalid_execution_status_and_missing_evidence(self):
        audit = AUDIT.replace("| illustrative |", "| guessed |").replace("| reasoning |", "| |")
        errors = MODULE.validate(*self.files(audit=audit))
        self.assertTrue(any("invalid execution status" in e for e in errors))
        self.assertTrue(any("missing or placeholder 'intermediate reasoning or decision'" in e for e in errors))
        audit = AUDIT.replace("| reasoning |", "| MISSING — not reviewed |")
        self.assertTrue(any("missing or placeholder" in e for e in MODULE.validate(*self.files(audit=audit))))

    def test_unresolved_transition_and_route_coverage(self):
        audit = AUDIT.replace("| verified |", "| not-checked |", 1).replace(
            "- Readiness decision: ready", "- Readiness decision: not-ready").replace(
            "| illustrative |", "| not-checked |").replace("| reasoning |", "| MISSING — not reviewed |")
        self.assertEqual(MODULE.validate(*self.files(audit=audit)), [])
        errors = MODULE.validate(*self.files(audit=AUDIT.replace("| illustrative |", "| proposed |")))
        self.assertTrue(any("cannot support a verified concept" in e for e in errors))
        errors = MODULE.validate(*self.files(audit=AUDIT.replace("| route-one | concept-one | input to result", "| unknown | concept-one | input to result")))
        self.assertTrue(any("missing coverage for route" in e for e in errors))
        self.assertTrue(any("no matching brief route/concept ID" in e for e in errors))

    def test_transition_multiple_concepts_are_checked(self):
        brief = BRIEF + "| primary | route-one | concept-two | do it | explain it | matters | example | result | meaning | boundary | downstream | source |\n"
        audit = AUDIT.replace("\n\n## Route transition evidence", "\n| primary | route-one | concept-two | primer.md:10 | primer.md:20 | primer.md:30 | primer.md:40 | abcdef1234567 | reviewer | verified | checked | retained |\n\n## Route transition evidence").replace("| route-one | concept-one | input to result", "| route-one | concept-one, concept-two | input to result")
        self.assertEqual(MODULE.validate(*self.files(audit=audit, brief=brief)), [])

    def test_duplicate_and_missing_coverage_are_rejected(self):
        duplicate = BRIEF.replace(
            "| primary | route-one | concept-one | route-one |",
            "| primary | route-one | concept-one | route-one |",
        )
        duplicate = BRIEF + "| primary | route-one | concept-one | do it | explain it | matters | example | result | meaning | boundary | downstream | source |\n"
        errors = MODULE.validate(*self.files(brief=duplicate))
        self.assertTrue(any("duplicate" in e for e in errors))

        extra = BRIEF.replace(
            "| primary | route-one | concept-one | do it | explain it | matters | example | result | meaning | boundary | downstream | source |",
            "| primary | route-one | concept-one | do it | explain it | matters | example | result | meaning | boundary | downstream | source |\n| primary | route-one | concept-two | do it | explain it | matters | example | result | meaning | boundary | downstream | source |",
        )
        errors = MODULE.validate(*self.files(brief=extra))
        self.assertTrue(any("missing coverage" in e for e in errors))

    def test_status_and_locator_shape_are_mechanical(self):
        audit = AUDIT.replace("| verified |", "| not-checked |", 1).replace("primer.md:10", "see chapter")
        errors = MODULE.validate(*self.files(audit=audit))
        self.assertTrue(any("invalid exact locator" in e for e in errors))
        self.assertTrue(any("blocking not-checked" in e for e in errors))

    def test_scope_reduced_requires_non_placeholder_decision(self):
        audit = AUDIT.replace("| verified | checked | retained |", "| scope-reduced | checked | <rationale> |")
        errors = MODULE.validate(*self.files(audit=audit))
        self.assertTrue(any("placeholder 'Scope decision'" in e for e in errors))

    def test_revision_mismatch_and_unknown_id_are_rejected(self):
        audit = AUDIT.replace("route-one", "other-route").replace("abcdef1234567", "123456789abcd")
        errors = MODULE.validate(*self.files(audit=audit))
        self.assertTrue(any("no matching brief" in e for e in errors))
        self.assertTrue(any("revision does not match" in e for e in errors))

    def test_unresolved_rows_may_record_missing_evidence(self):
        audit = AUDIT.replace("primer.md:10", "MISSING — not reviewed").replace(
            "primer.md:20", "MISSING — not reviewed").replace(
            "primer.md:30", "MISSING — not reviewed").replace(
            "primer.md:40", "MISSING — not reviewed").replace(
            "- Readiness decision: ready", "- Readiness decision: not-ready").replace(
                "| verified |", "| not-checked |", 1)
        self.assertEqual(MODULE.validate(*self.files(audit=audit)), [])

    def test_empty_and_malformed_matrices_are_rejected(self):
        empty_brief = BRIEF[:BRIEF.rfind("| primary |")]
        errors = MODULE.validate(*self.files(brief=empty_brief))
        self.assertTrue(any("at least one row" in e for e in errors))

        malformed = BRIEF + "| primary | route-two | concept-two | incomplete |\n"
        errors = MODULE.validate(*self.files(brief=malformed))
        self.assertTrue(any("malformed matrix row" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
