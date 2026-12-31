"""Markdown helpers shared by the primer evidence and checkpoint readers."""

import re


def outside_fences(text: str) -> str:
    """Mask literal examples while preserving line numbers and character offsets."""
    lines = text.splitlines(keepends=True)
    fence = ""
    for index, line in enumerate(lines):
        content = line.rstrip("\r\n")
        if fence:
            if re.fullmatch(rf" {{0,3}}{fence[0]}{{{len(fence)},}}[ \t]*", content):
                fence = ""
        else:
            opening = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", content)
            if not opening or (opening[1].startswith("`") and "`" in opening[2]):
                continue
            fence = opening[1]
        lines[index] = " " * len(content) + line[len(content):]
    return "".join(lines)
