#!/usr/bin/env python3
"""Generate and check bounded PDF pagination probes; see README.md."""

import argparse
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


FILL = "This ordinary paragraph offers a legal page break before the next paragraph.\n\n"
LONG = "This long introduction contains carefully counted words. "


def generate(directory):
    directory.mkdir(parents=True, exist_ok=True)
    for name, ordinary in (("forced", False), ("prose", True)):
        out = ["# Pagination boundary sweep\n\n"]
        for kind, language in (("P", "python"), ("U", "")):
            for n in range(39):
                key = f"{kind}{n:02d}"
                out.append("\\newpage\n\n")
                out.append(FILL * n if ordinary else f"\\vspace*{{{n}\\baselineskip}}\n\n")
                explanation = ('This introduction deliberately wraps across lines to provide context for the following executable listing. The final words are' if n % 2 else 'Context for the listing:')
                out.append(f'INTRO_{key} {explanation} END_{key}\n\n```{language}\nprint("CODE_{key}")\n```\n\n')
        (directory / f"{name}.md").write_text("".join(out), encoding="utf-8")
    content = ["# Content and spacing\n\n", "## HEADING_MARK\n\n",
               "PROSE_FIRST A normal paragraph follows the heading.\n\n",
               "PROSE_SECOND Another normal paragraph follows the first.\n\n",
               LONG * 35, "LONG_END\n\n```python\n"]
    content.extend(f'print("LINE_{n:03d}")\n' for n in range(1, 101))
    content.extend(["```\n\n```python\nprint(\"ADJACENT_MARK\")\n```\n\n",
                    "UNTAGGED_INTRO Untagged code follows:\n\n```\nUNTAGGED_MARK\n```\n\n",
                    "LINK_INTRO A [linked source](https://example.com/fixture) and footnote support this example.[^fn]\n\n",
                    "```python\nprint(\"LINK_CODE\")\n```\n\n",
                    "[^fn]: FOOTNOTE_MARK This footnote must survive.\n\n",
                    "\\newpage\n\n", LONG * 150, "OVERSIZE_END\n\n",
                    "```python\nprint(\"OVERSIZE_CODE\")\n```\n"])
    (directory / "content.md").write_text("".join(content), encoding="utf-8")


def words(pdf):
    raw = subprocess.check_output(["pdftotext", "-bbox", str(pdf), "-"], stderr=subprocess.PIPE)
    root = ET.fromstring(raw)
    pages = [node for node in root.iter() if node.tag.endswith("}page") or node.tag == "page"]
    if not pages:
        raise ValueError(f"{pdf}: no pages in bbox output")
    result = []
    for number, page in enumerate(pages, 1):
        width, height = float(page.attrib["width"]), float(page.attrib["height"])
        if abs(width - 612) > 1 or abs(height - 792) > 1:
            raise ValueError(f"{pdf}: expected US Letter, got {width} x {height} pt")
        for word in page:
            if word.tag.endswith("}word") or word.tag == "word":
                result.append((number, float(word.attrib["yMin"]), float(word.attrib["yMax"]), "".join(word.itertext())))
    return result


def ordered(first, second, label, failures):
    """Require reading order and non-overlap, including across page breaks."""
    if first and second and (second[0] < first[0] or
                             (second[0] == first[0] and second[1] < first[2])):
        failures.append(f"{label}: reversed or overlapping positions")


def introduction_order(first, last, label, failures):
    """Allow a paragraph to span pages or share a line, but not reverse it."""
    if first and last and (last[0] < first[0] or
                           (last[0] == first[0] and last[1] + 0.1 < first[1])):
        failures.append(f"{label}: introduction markers are out of reading order")


def footnote_bounds(items, footnote, failures):
    """Bound the note by the page footer, allowing the normal footnote zone."""
    if not footnote:
        return
    page = footnote[0]
    footer = [w for w in items if w[0] == page and w[3] == str(page) and w[1] > 705.6]
    if len(footer) != 1:
        failures.append(f"FOOTNOTE_MARK: expected one page-number footer, found {len(footer)}")
    elif footnote[1] < 84.4 or footnote[2] > footer[0][1] - 3:
        failures.append(f"FOOTNOTE_MARK: outside safe region above page {page} footer")


def check(directory):
    failures = []
    def fail(message):
        failures.append(message)
    def find(items, marker):
        found = [w for w in items if marker in w[3]]
        if len(found) != 1:
            fail(f"{marker}: expected once, found {len(found)}")
            return None
        return found[0]
    def body(word, marker):
        # Fixed 1.2 in margins on US Letter; allow 2 pt for glyph descenders.
        if word and (word[1] < 86.4 - 2 or word[2] > 705.6 + 2):
            fail(f"{marker}: page {word[0]} outside body: y={word[1]:.2f}–{word[2]:.2f} pt")
    def pair(items, intro, code):
        a, b = find(items, intro), find(items, code)
        body(a, intro)
        body(b, code)
        if a and b and a[0] != b[0]:
            fail(f"{intro} and {code}: split across pages {a[0]} and {b[0]}")
        if a and b and a[0] == b[0] and b[1] - a[2] < 1:
            fail(f"{intro} and {code}: gap {b[1] - a[2]:.2f} pt")
    for name in ("forced", "prose"):
        items = words(directory / f"{name}.pdf")
        for kind in ("P", "U"):
            for n in range(39):
                key = f"{kind}{n:02d}"
                intro = find(items, f"INTRO_{key}")
                end = find(items, f"END_{key}")
                body(intro, f"INTRO_{key}")
                introduction_order(intro, end, key, failures)
                pair(items, f"END_{key}", f"CODE_{key}")
    pdf = directory / "content.pdf"
    items = words(pdf)
    lines = []
    for n in range(1, 101):
        marker = f"LINE_{n:03d}"
        line = find(items, marker)
        body(line, marker)
        lines.append(line)
    for n, (first, second) in enumerate(zip(lines, lines[1:]), 1):
        ordered(first, second, f"LINE_{n:03d} to LINE_{n + 1:03d}", failures)
    for marker in ("ADJACENT_MARK", "UNTAGGED_MARK", "LINK_CODE", "OVERSIZE_CODE", "LONG_END", "OVERSIZE_END"):
        body(find(items, marker), marker)
    pair(items, "UNTAGGED_INTRO", "UNTAGGED_MARK")
    pair(items, "LONG_END", "LINE_001")
    pair(items, "OVERSIZE_END", "OVERSIZE_CODE")
    adjacent = find(items, "ADJACENT_MARK")
    untagged_intro = find(items, "UNTAGGED_INTRO")
    ordered(lines[-1], adjacent, "numbered to adjacent listing", failures)
    ordered(adjacent, untagged_intro, "adjacent listing to untagged introduction", failures)
    ordered(untagged_intro, find(items, "UNTAGGED_MARK"), "untagged introduction to listing", failures)
    note = find(items, "FOOTNOTE_MARK")
    footnote_bounds(items, note, failures)
    link_intro = find(items, "LINK_INTRO")
    if link_intro and note and link_intro[0] != note[0]:
        fail("footnote: not on the same page as its reference")
    a, b, c = (find(items, marker) for marker in ("HEADING_MARK", "PROSE_FIRST", "PROSE_SECOND"))
    for first, second in ((a, b), (b, c)):
        if first and second and first[0] == second[0] and second[1] - first[2] < 3:
            fail(f"ordinary text spacing: {first[3]} to {second[3]} gap {second[1] - first[2]:.2f} pt")
    text = subprocess.check_output(["pdftotext", str(pdf), "-"], text=True)
    if " ".join(text.split()).count("carefully counted words.") != 185:
        fail("long introductions: missing or duplicate counted phrases")
    urls = subprocess.check_output(["pdfinfo", "-url", str(pdf)], text=True)
    if urls.count("https://example.com/fixture") != 1:
        fail("link annotation: expected exactly one fixture URL")
    if failures:
        print("FAIL: candidate did not meet fixture expectations:", file=sys.stderr)
        print("\n".join(failures), file=sys.stderr)
        return 1
    print("PASS: fixture checks only; realistic document review remains required")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("generate", "check"))
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    try:
        if args.action == "generate":
            generate(args.directory)
            return 0
        return check(args.directory)
    except (OSError, ValueError, ET.ParseError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
