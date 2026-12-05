"""Regression tests for the standalone PDF pagination probe's geometry checks."""

import contextlib
import importlib.util
import io
from unittest import mock
import unittest
from pathlib import Path


PATH = Path(__file__).parent / "fixtures/pdf-pagination/harness.py"
SPEC = importlib.util.spec_from_file_location("pdf_pagination_harness", PATH)
HARNESS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(HARNESS)


class GeometryTests(unittest.TestCase):
    def test_identical_code_line_positions_fail(self):
        failures = []
        HARNESS.ordered((2, 100, 109, "LINE_001"),
                        (2, 100, 109, "LINE_002"), "lines", failures)
        self.assertTrue(failures)

    def test_lines_can_continue_on_next_page(self):
        failures = []
        HARNESS.ordered((2, 690, 699, "LINE_001"),
                        (3, 90, 99, "LINE_002"), "lines", failures)
        self.assertFalse(failures)

    def test_introduction_order_allows_page_split_but_rejects_reversal(self):
        start = (2, 400, 410, "INTRO")
        failures = []
        HARNESS.introduction_order(start, (3, 90, 100, "END"), "intro", failures)
        HARNESS.introduction_order(start, (2, 400, 410, "END"), "intro", failures)
        self.assertFalse(failures)
        HARNESS.introduction_order(start, (1, 600, 610, "END"), "intro", failures)
        HARNESS.introduction_order(start, (2, 300, 310, "END"), "intro", failures)
        self.assertEqual(len(failures), 2)

    def test_footnote_below_footer_fails(self):
        failures = []
        note = (2, 750, 760, "FOOTNOTE_MARK")
        HARNESS.footnote_bounds([note, (2, 726, 737, "2")], note, failures)
        self.assertTrue(failures)

    def test_footnote_may_extend_beyond_body_but_not_footer(self):
        failures = []
        note = (2, 700, 710, "FOOTNOTE_MARK")
        HARNESS.footnote_bounds([note, (2, 726, 737, "2")], note, failures)
        self.assertFalse(failures)


    def test_checker_rejects_overlapping_code_and_misplaced_footnote(self):
        sweep = []
        for kind in ("P", "U"):
            for n in range(39):
                key = f"{kind}{n:02d}"
                sweep.extend([(1, 100, 110, f"INTRO_{key}"),
                              (1, 112, 122, f"END_{key}"),
                              (1, 130, 140, f"CODE_{key}")])
        content = [(1, 90, 100, "HEADING_MARK"), (1, 110, 120, "PROSE_FIRST"),
                   (1, 130, 140, "PROSE_SECOND"), (2, 86, 95, "LONG_END")]
        for n in range(1, 101):
            page, row = divmod(n - 1, 25)
            content.append((page + 2, 100 + 15 * row, 109 + 15 * row, f"LINE_{n:03d}"))
        content.extend([(5, 490, 499, "ADJACENT_MARK"), (6, 90, 100, "UNTAGGED_INTRO"),
                        (6, 120, 130, "UNTAGGED_MARK"), (6, 150, 160, "LINK_INTRO"),
                        (6, 170, 180, "LINK_CODE"), (6, 698, 707, "FOOTNOTE_MARK"),
                        (6, 726, 737, "6"), (7, 100, 110, "OVERSIZE_END"),
                        (7, 120, 130, "OVERSIZE_CODE")])
        def output(command, **kwargs):
            return ("carefully counted words. " * 185 if command[0] == "pdftotext"
                    else "https://example.com/fixture")
        def run(rows):
            with mock.patch.object(HARNESS, "words", side_effect=lambda path: rows if path.name == "content.pdf" else sweep), \
                 mock.patch.object(HARNESS.subprocess, "check_output", side_effect=output), \
                 contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                return HARNESS.check(Path("synthetic"))
        self.assertEqual(run(content), 0)
        broken = [(page, 100, 109, text) if text.startswith("LINE_") else
                  (page, 750, 760, text) if text == "FOOTNOTE_MARK" else
                  (page, y1, y2, text) for page, y1, y2, text in content]
        self.assertEqual(run(broken), 1)
        sweep[0] = (1, 150, 160, "INTRO_P00")
        self.assertEqual(run(content), 1)


if __name__ == "__main__":
    unittest.main()
