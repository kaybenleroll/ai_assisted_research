"""Reconcile declared numerical results with recorded evidence, without executing examples."""

from __future__ import annotations

import re
import runpy
import subprocess
from pathlib import Path


RECORD = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+Numerical (?:coverage|revision|result)\b", re.I)
IDENTIFIER = re.compile(r"[A-Za-z][A-Za-z0-9_-]*")
MISSING = re.compile(r"(?:[-–—]|n/?a|none|pending|not-checked|todo|tbd|fixme|missing(?:\s+[—-].+|\s*:.+)?|\.\.\.|<.*>)", re.I)
PLACEHOLDER = re.compile(r"<[A-Za-z][A-Za-z0-9 _-]*>|\b(?:TODO|TBD|FIXME)\b", re.I)


def missing(value: str) -> bool:
    plain = value.strip("`*_ ")
    return not plain or bool(MISSING.fullmatch(plain) or PLACEHOLDER.search(plain))


def records(text: str) -> list[str]:
    """A fenced illustration cannot fulfil a requirement."""
    result = []
    fence = None
    for line in text.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if marker:
            token = marker.group(1)
            if fence is None:
                fence = (token[0], len(token))
            elif token[0] == fence[0] and len(token) >= fence[1] and not line[marker.end():].strip():
                fence = None
        elif fence is None and RECORD.match(line):
            result.append(line.strip())
    return result


def identifiers(field: str) -> set[str]:
    values = [value.strip() for value in field.split(",")]
    if len(set(values)) != len(values) or any(not IDENTIFIER.fullmatch(value) for value in values):
        raise ValueError(f"invalid or duplicate identifiers in {field!r}")
    return set(values)


def numerical_findings(root: Path, source: Path, brief: str, audit: str) -> tuple[list[str], bool]:
    """Return structural errors and whether any declared checks remain open."""
    declarations, evidence = records(brief), records(audit)
    if not declarations and not evidence:
        return [], False
    try:
        if len(declarations) != 1 or not declarations[0].startswith("- Numerical coverage: "):
            raise ValueError("expected one Numerical coverage declaration in brief")
        fields = [value.strip() for value in declarations[0].split(":", 1)[1].split("|")]
        if len(fields) != 3 or fields[0] != "all":
            raise ValueError("expected Numerical coverage: all | languages | result IDs")
        languages, expected = identifiers(fields[1]), identifiers(fields[2])
        if not languages <= {"python", "r", "julia"}:
            raise ValueError("unknown example language in Numerical coverage")

        revisions = [line for line in evidence if line.startswith("- Numerical revision: ")]
        if len(revisions) != 1 or not re.fullmatch(r"- Numerical revision: [0-9a-f]{7,64}", revisions[0]):
            raise ValueError("expected one commit ID for Numerical revision")
        revision = revisions[0].split()[-1]
        commit = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "--verify", f"{revision}^{{commit}}"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()

        # Use the same ID, language, profile, path and fence checks as the runner.
        runner = Path(__file__).resolve().parents[2] / "build/examples/run.py"
        entries = runpy.run_path(str(runner))["load_manifest"](source.parent, root)
        examples = {entry["id"]: entry for entry in entries}
        bound = {source, source.parent / "examples/manifest.toml"}
        line_count = len(source.read_text(encoding="utf-8").splitlines())
        seen = set()
        incomplete = False
        for line in evidence:
            if line == revisions[0]:
                continue
            row = re.fullmatch(r"- Numerical result ([A-Za-z][A-Za-z0-9_-]*): (.*)", line)
            if not row:
                raise ValueError(f"malformed numerical record: {line}")
            name = row[1]
            if name not in expected or name in seen:
                raise ValueError(f"unknown or duplicate result {name}")
            seen.add(name)
            cells = [cell.strip() for cell in row[2].split("|")]
            if len(cells) != 8 or not all(cells):
                raise ValueError(f"{name}: expected eight nonempty fields")
            status, ranges, ids, output, benchmark, units, challenge, finding = cells
            if status not in {"verified", "gap", "not-checked"}:
                raise ValueError(f"{name}: invalid numerical status")
            if missing(finding):
                raise ValueError(f"{name}: finding or remaining work required")
            for span in ranges.split(","):
                match = re.fullmatch(r"([1-9]\d*)(?:-([1-9]\d*))?", span.strip())
                if not match or not 1 <= int(match[1]) <= int(match[2] or match[1]) <= line_count:
                    raise ValueError(f"{name}: invalid source lines {span!r}")
            supplied = set()
            for example in identifiers(ids) if ids != "-" else ():
                if example not in examples:
                    raise ValueError(f"{name}: unknown example {example}")
                supplied.add(examples[example]["language"])
                bound.add(examples[example]["source"])
            if status == "verified":
                if not languages <= supplied:
                    raise ValueError(f"{name}: missing promised example languages")
                if any(missing(value) for value in (output, benchmark, units, challenge)):
                    raise ValueError(f"{name}: incomplete verification evidence")
            else:
                incomplete = True
        if seen != expected:
            raise ValueError(f"missing result records: {', '.join(sorted(expected - seen))}")
        for path in sorted(bound):
            relative = path.relative_to(root).as_posix()
            blob = subprocess.run(["git", "-C", str(root), "show", f"{commit}:{relative}"], capture_output=True)
            if blob.returncode or blob.stdout != path.read_bytes():
                raise ValueError(f"{relative} absent or changed since numerical revision {revision}")
        return [], incomplete
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        return [f"numerical evidence: {error}"], True
