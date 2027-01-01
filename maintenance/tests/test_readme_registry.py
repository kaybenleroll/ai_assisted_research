"""Focused checks for the generated README catalogue contract."""

from contextlib import redirect_stdout
from dataclasses import replace
from datetime import date
from html.parser import HTMLParser
import importlib.util
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


MODULE = Path(__file__).parents[1] / "scripts/update_readme_recent.py"
SPEC = importlib.util.spec_from_file_location("readme_registry", MODULE)
registry = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = registry
SPEC.loader.exec_module(registry)


class CatalogueParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.in_body = False
        self.row = None
        self.categories = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "tbody":
            self.in_body = True
        elif tag == "tr" and self.in_body:
            self.row = {"links": [], "date": None, "title": None, "text": ""}
            self.rows.append(self.row)
        elif tag == "a" and self.row is not None:
            self.row["links"].append(attrs["href"])
        elif tag == "time" and self.row is not None:
            self.row["date"] = attrs["datetime"]
        elif tag == "th" and self.row is not None:
            self.row["title"] = attrs["data-sort"]
        elif tag == "option" and attrs.get("value"):
            self.categories.append(attrs["value"])

    def handle_endtag(self, tag):
        if tag == "tr":
            self.row = None
        elif tag == "tbody":
            self.in_body = False

    def handle_data(self, data):
        if self.row is not None:
            self.row["text"] += data


class ReadmeRegistryTests(unittest.TestCase):
    def test_current_registry_is_unambiguous_and_safe(self):
        registry.validate_document_registry()
        registry.validate_primer_registry()

    def test_current_readme_is_generated_from_registry(self):
        current = registry.README.read_text(encoding="utf-8")
        self.assertEqual(registry.generate(current, registry.registry_dates()), current)

    def test_html_catalogue_matches_every_primary_primer(self):
        dates = registry.registry_dates()
        current = registry.CATALOGUE.read_text(encoding="utf-8")
        self.assertEqual(registry.generate_catalogue(dates), current)
        parser = CatalogueParser()
        parser.feed(current)
        expected = sorted(
            (doc for doc in registry.DOCUMENTS if doc.justfile.startswith("primer_")),
            key=lambda doc: (doc.catalogue_title or doc.title).casefold(),
        )
        self.assertEqual(len(parser.rows), len(expected))
        self.assertEqual(set(parser.categories), {category for doc in expected for category in doc.memberships()})
        readme = registry.README.read_text(encoding="utf-8")
        block = readme.split(registry.markers("PRIMER CATALOGUE")[0], 1)[1]
        block = block.split(registry.markers("PRIMER CATALOGUE")[1], 1)[0]
        self.assertEqual(sum(line.startswith("| ") for line in block.splitlines()), len(expected) + 1)
        for row, doc in zip(parser.rows, expected):
            with self.subTest(primer=doc.title):
                self.assertEqual(row["title"], doc.catalogue_title or doc.title)
                self.assertEqual(row["links"][:2], ["./" + doc.html] + (["./" + doc.pdf] if doc.pdf else []))
                self.assertEqual(row["date"], dates[doc][1])
                for category in doc.memberships():
                    self.assertIn(category, row["text"])
                    self.assertIn(category, next(line for line in block.splitlines() if f"({doc.html})" in line))
                self.assertIn(f"({doc.html})", block)
        self.assertNotIn("workbook_catmodel_elt_documents", block)
        self.assertNotIn("gaming_silo_rpg", block)
        self.assertIn("Agent Architecture Quick Reference", current)
        self.assertNotIn("[Agent Architecture Quick Reference]", current)

    def test_html_escapes_text_and_path_attributes(self):
        doc = replace(registry.DOCUMENTS[0],
                      title='Title <script> & "quotes"',
                      catalogue_title=None,
                      description='An <img src=x onerror=alert(1)> & [companion](primer_knowledge_graph/primer_knowledge_graph.html)',
                      html='primer_example/"&<name>.html', pdf=None)
        with patch.object(registry, "DOCUMENTS", (doc,)):
            result = registry.generate_catalogue({doc: (date(2026, 12, 1), "2026-12")})
        self.assertIn('Title &lt;script&gt; &amp; &quot;quotes&quot;', result)
        self.assertIn('&lt;img src=x onerror=alert(1)&gt; &amp; <a href="./primer_knowledge_graph/primer_knowledge_graph.html">companion</a>', result)
        self.assertIn('href="./primer_example/%22%26%3Cname%3E.html"', result)
        self.assertNotIn('<img src=x', result)
        self.assertIn('<time datetime="2026-12">2026-12</time>', result)

    def test_check_reports_missing_and_stale_outputs_without_writing(self):
        current_readme = registry.README.read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as folder:
            readme = Path(folder) / "README.md"
            catalogue = Path(folder) / "catalogue.html"
            readme.write_text(current_readme.replace("## All Primers", "## Outdated"), encoding="utf-8")
            with patch.object(registry, "README", readme), patch.object(registry, "CATALOGUE", catalogue):
                with patch.object(sys, "argv", ["generator", "--check"]), redirect_stdout(io.StringIO()) as output:
                    self.assertEqual(registry.main(), 1)
                    self.assertIn("generated README.md", output.getvalue())
                    self.assertIn("generated catalogue.html", output.getvalue())
                self.assertIn("## Outdated", readme.read_text(encoding="utf-8"))
                self.assertFalse(catalogue.exists())
                with patch.object(sys, "argv", ["generator"]), redirect_stdout(io.StringIO()):
                    self.assertEqual(registry.main(), 0)
                self.assertEqual(readme.read_text(encoding="utf-8"), current_readme)
                current_catalogue = catalogue.read_text(encoding="utf-8")
                catalogue.write_text(current_catalogue + "<!-- outdated -->\n", encoding="utf-8")
                with patch.object(sys, "argv", ["generator", "--check"]), redirect_stdout(io.StringIO()) as output:
                    self.assertEqual(registry.main(), 1)
                    self.assertIn("generated catalogue.html", output.getvalue())
                self.assertTrue(catalogue.read_text(encoding="utf-8").endswith("<!-- outdated -->\n"))
                with patch.object(sys, "argv", ["generator"]), redirect_stdout(io.StringIO()):
                    self.assertEqual(registry.main(), 0)
                with patch.object(sys, "argv", ["generator", "--check"]), redirect_stdout(io.StringIO()):
                    self.assertEqual(registry.main(), 0)
                self.assertEqual(catalogue.read_text(encoding="utf-8"), current_catalogue)

    def test_registry_rejects_duplicate_catalogue_titles(self):
        first, second, *rest = registry.DOCUMENTS
        duplicate = replace(second, catalogue_title=(first.catalogue_title or first.title).upper())
        with patch.object(registry, "DOCUMENTS", (first, duplicate, *rest)):
            with self.assertRaisesRegex(ValueError, "Duplicate registry catalogue title"):
                registry.validate_document_registry()

    def test_subject_navigation_links_match_headings(self):
        import re
        readme = registry.README.read_text(encoding="utf-8")
        navigation = readme.split("## Browse by subject\n\n", 1)[1].split("\n", 1)[0]
        for category in registry.CATEGORIES:
            anchor = re.sub(r"[^\w -]", "", category.lower()).replace(" ", "-")
            self.assertIn(f"](#{anchor})", navigation)
            self.assertIn(f"## {category}\n", readme)

    def test_secondary_memberships_render_once_in_both_subjects(self):
        expected = {
            "The Evaluation Loop": (registry.ML, registry.AGENTS),
            "Information Retrieval, Embeddings, and Retrieval-Augmented Generation": (registry.ML, registry.PROGRAMMING),
            "Running LLMs Locally": (registry.ML, registry.PROGRAMMING),
            "Building Knowledge Graphs: From Sources to Verifiable Queries": (registry.PROGRAMMING, registry.ML),
            "Optimisation for Machine Learning": (registry.ML, registry.MATHS),
        }
        dates = registry.registry_dates()
        for title, categories in expected.items():
            doc = next(doc for doc in registry.DOCUMENTS if doc.title == title)
            self.assertEqual(doc.memberships(), categories)
            for category in registry.CATEGORIES:
                table = registry.generate_category(category, dates)
                self.assertEqual(sum(f"({doc.html})" in line.split(" | ")[0] for line in table.splitlines()), int(category in categories))
        rag = next(doc for doc in registry.DOCUMENTS if doc.title.startswith("Information Retrieval,"))
        kg_link = '(primer_knowledge_graph/primer_knowledge_graph.html)'
        for category in rag.memberships():
            row = next(line for line in registry.generate_category(category, dates).splitlines()
                       if f"({rag.html})" in line.split(" | ")[0])
            self.assertIn(kg_link, row)
        parser = CatalogueParser()
        parser.feed(registry.generate_catalogue(dates))
        rag_row = next(row for row in parser.rows if row["title"] == rag.title)
        self.assertIn('./primer_knowledge_graph/primer_knowledge_graph.html', rag_row['links'])

    def test_registry_rejects_invalid_memberships_and_description_links(self):
        doc = registry.DOCUMENTS[0]
        for secondary, error in [
            (((doc.category, "duplicate"),), "Duplicate category"),
            ((("unknown", "description"),), "Unknown category"),
            (((registry.ML, ""),), "Empty secondary description"),
            (((registry.ML, "bad | cell"),), "unescaped pipe"),
            (((registry.ML, "[bad](../outside.html)"),), "escapes repository"),
        ]:
            with self.subTest(secondary=secondary), patch.object(registry, "DOCUMENTS", (replace(doc, secondary=secondary),)):
                with self.assertRaisesRegex(ValueError, error):
                    registry.validate_document_registry()

    def test_generation_rejects_reversed_marker_pair(self):
        begin, end = registry.markers("PRIMER CATALOGUE")
        current = registry.README.read_text(encoding="utf-8")
        prefix, marked = current.split(begin, 1)
        content, suffix = marked.split(end, 1)
        reversed_markers = prefix + end + content + begin + suffix
        with self.assertRaisesRegex(ValueError, "Expected one pair of README markers for PRIMER CATALOGUE"):
            registry.generate(reversed_markers, registry.registry_dates())

    def test_registry_rejects_duplicate_output_identity(self):
        original = registry.DOCUMENTS
        try:
            registry.DOCUMENTS = original + (original[0],)
            with self.assertRaisesRegex(ValueError, "Duplicate registry title"):
                registry.validate_document_registry()
        finally:
            registry.DOCUMENTS = original

    def test_registry_rejects_unsafe_paths(self):
        with self.assertRaisesRegex(ValueError, "repository-relative"):
            registry.checked_path("/tmp/out.html")
        with self.assertRaisesRegex(ValueError, "escapes repository"):
            registry.checked_path("../outside.html")

    def test_registry_rejects_table_breaking_text(self):
        original = registry.DOCUMENTS
        try:
            document = original[0]
            registry.DOCUMENTS = (registry.Document(
                document.title,
                document.category,
                "bad | cell",
                document.html,
                document.pdf,
                document.justfile,
                document.date_variable,
                document.catalogue_title,
                document.recent_priority,
            ), *original[1:])
            with self.assertRaisesRegex(ValueError, "unescaped pipe"):
                registry.validate_document_registry()
        finally:
            registry.DOCUMENTS = original


if __name__ == "__main__":
    unittest.main()
