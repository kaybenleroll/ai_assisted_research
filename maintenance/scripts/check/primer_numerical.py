"""Reconcile declared numerical results with recorded evidence, without executing examples."""

from __future__ import annotations

import re
import runpy
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from primer_markdown import outside_fences


# The issue commitments survive later edits to the brief and audit.
REQUIRED_LANGUAGES = {
    "primer_actuarial_life_insurance": {"python", "r"},     # #1003
    "primer_actuarial_general_insurance": {"python", "r"},  # #1006
    "primer_actuarial_health_insurance": {"python", "r"},   # #1009
}
RECORD = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+Numerical\s+(?:coverage|revision|result)\b", re.I)
IDENTIFIER = re.compile(r"[A-Za-z][A-Za-z0-9_-]*")
MISSING = re.compile(r"(?:[-–—]|n/?a|none|pending|not-checked|todo|tbd|fixme|missing(?:\s+[—-].+|\s*:.+)?|\.\.\.|<.*>)", re.I)
PLACEHOLDER = re.compile(r"<[A-Za-z][A-Za-z0-9 _-]*>|\b(?:TODO|TBD|FIXME)\b", re.I)


def missing(value: str) -> bool:
    plain = value.strip("`*_ ")
    return not plain or bool(MISSING.fullmatch(plain) or PLACEHOLDER.search(plain))


def records(text: str) -> list[str]:
    """A fenced illustration cannot fulfil a requirement."""
    return [line.strip() for line in outside_fences(text).splitlines() if RECORD.match(line)]


def identifiers(field: str) -> set[str]:
    values = [value.strip() for value in field.split(",")]
    if len(set(values)) != len(values) or any(not IDENTIFIER.fullmatch(value) for value in values):
        raise ValueError(f"invalid or duplicate identifiers in {field!r}")
    return set(values)


def project_name(brief: Path, source: Path) -> str:
    """A copied brief or renamed source must not hide a registered project."""
    for path in (brief, source):
        project = path.parent.resolve().name
        if project in REQUIRED_LANGUAGES:
            return project
    return brief.parent.resolve().name


def declaration(brief: str, project: str, *, has_evidence: bool = False) -> tuple[set[str], set[str]] | None:
    """Validate the inventory before dispatch, when audit records need not exist yet."""
    declarations = records(brief)
    required = REQUIRED_LANGUAGES.get(project, set())
    if not declarations and not required and not has_evidence:
        return None
    if len(declarations) != 1 or not declarations[0].startswith("- Numerical coverage: "):
        raise ValueError(f"{project}: expected one Numerical coverage declaration in brief")
    checkpoint = re.search(r"^## First-draft reader checkpoint[ \t]*$\n(.*?)(?=^##\s|\Z)",
                           outside_fences(brief), re.M | re.S)
    if checkpoint and records(checkpoint.group(1)):
        raise ValueError("Numerical coverage must be outside the first-draft checkpoint")
    fields = [value.strip() for value in declarations[0].split(":", 1)[1].split("|")]
    if len(fields) != 3 or fields[0] != "all":
        raise ValueError("expected Numerical coverage: all | languages | result IDs")
    languages, expected = identifiers(fields[1]), identifiers(fields[2])
    if not languages <= {"python", "r", "julia"}:
        raise ValueError("unknown example language in Numerical coverage")
    if not required <= languages:
        raise ValueError(f"{project}: Numerical coverage must include {', '.join(sorted(required))}")
    return languages, expected


def numerical_findings(root: Path, source: Path, brief: str, audit: str, *,
                       pair: tuple[Path, Path] | None = None) -> tuple[list[str], bool]:
    """Return structural errors and whether any declared checks remain open."""
    evidence = records(audit)
    project = project_name(pair[0], source) if pair else source.parent.name
    try:
        if project in REQUIRED_LANGUAGES and pair and not evidence and not records(brief):
            from primer_evidence import historical_pair
            if source.parent == pair[0].parent and source.parent.parent == root and historical_pair(*pair):
                return [], False
        inventory = declaration(brief, project, has_evidence=bool(evidence))
        if inventory is None:
            return [], False
        languages, expected = inventory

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
