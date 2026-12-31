"""Markdown helpers shared by the primer evidence and checkpoint readers."""

import re


def clean_field(value: str) -> str:
    """Normalise whitespace and optional inline code delimiters in a field."""
    # Trim spaces and code delimiters together, including padding inside spans.
    return re.sub(r"\s+", " ", value).strip(" `")


def fenced_blocks(lines: list[str]):
    """Yield zero-based opening and closing lines (None if unclosed) and info."""
    fence = ""
    for index, line in enumerate(lines):
        content = line.rstrip("\r\n")
        if fence:
            if re.fullmatch(rf" {{0,3}}{fence[0]}{{{len(fence)},}}[ \t]*", content):
                yield start, index, info
                fence = ""
        else:
            opening = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", content)
            if not opening or (opening[1].startswith("`") and "`" in opening[2]):
                continue
            start, fence, info = index, opening[1], opening[2].strip()
    if fence:
        yield start, None, info


def outside_fences(text: str) -> str:
    """Mask literal examples while preserving line numbers and character offsets."""
    lines = text.splitlines(keepends=True)
    for start, end, _ in fenced_blocks(lines):
        for index in range(start, len(lines) if end is None else end + 1):
            line = lines[index]
            content = line.rstrip("\r\n")
            lines[index] = " " * len(content) + line[len(content):]
    return "".join(lines)
