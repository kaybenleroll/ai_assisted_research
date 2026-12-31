"""Reconcile M2 records against actual code. No formatting or quality score."""

from __future__ import annotations

import re
import runpy
import subprocess
from pathlib import Path

from primer_markdown import fenced_blocks, outside_fences

# Exact pre-M2 pairs use this snapshot for scripts. Some were updated after
# their Markdown revision, so the latter alone cannot identify those bytes.
BASELINE = "3da972e748386eac27c46e2cef19972b38b47ec7"
SCRIPT_TYPES = {
    ".py": "python", ".r": "r", ".jl": "julia", ".sql": "sql", ".sh": "sh",
    ".bash": "bash", ".zsh": "zsh", ".js": "javascript", ".ts": "typescript",
}
NON_CODE = {"text", "plaintext", "output", "mermaid", "csv", "json", "json5",
            "yaml", "toml", "ini", "dotenv", "markdown", "md"}
MANIFEST = "examples/manifest.toml"
MISSING = re.compile(r"[-–—]|n/?a|none|pending|todo|tbd|fixme|ok[.!]?|checked|pass(?:ed)?|"
                     r"reviewed|no examples|not[- ]applicable|\.\.\.|<.*>", re.I)


def historical_pair(brief: Path, audit: Path) -> bool:
    """Only exact, unrenamed pre-M2 pairs can bypass the additional records."""
    for path in (brief, audit):
        old = subprocess.run(["git", "-C", str(path.parent), "show", f"{BASELINE}:./{path.name}"],
                             capture_output=True)
        if old.returncode or old.stdout != path.read_bytes():
            return False
    return True


def listings(text: str) -> dict[str, tuple[str, str]]:
    """Key each implementation by its Pandoc ID or opening line."""
    result = {}
    lines = text.splitlines()
    for start, end, info in fenced_blocks(lines):
        if end is None:
            raise ValueError(f"unclosed fence at L{start + 1}")
        fields = [part.strip("{}") for part in info.split()]
        if info.startswith("{"):
            tags = [field[1:] for field in fields if field.startswith(".")
                    and field not in {".numberLines", ".number-lines", ".lineAnchors"}]
            if fields and fields[0].startswith("="):
                continue  # Raw Pandoc block.
        else:
            tags = fields[:1]
        if not tags:
            raise ValueError(f"missing fence language at L{start + 1}")
        language = tags[0].lower()
        if language in NON_CODE:
            continue
        ids = [field for field in fields if field.startswith("#")]
        name = ids[0] if ids else f"L{start + 1}"
        if len(ids) > 1 or name in result:
            raise ValueError(f"ambiguous listing ID {name} at L{start + 1}")
        result[name] = language, "\n".join(lines[start + 1:end])
    return result


def scripts(project: Path, revision: str | None, source_path: Path | None = None, *,
            companion_fences: dict | None = None) -> dict[str, tuple[str, str]]:
    """Return standalone scripts and add companion fences to the listing inventory."""
    def git(*args):
        return subprocess.check_output(["git", "-C", str(project), *args], stderr=subprocess.PIPE)

    def candidates(data):
        return {name for name in data.decode().split("\0")
                if name == MANIFEST or Path(name).suffix.lower() in SCRIPT_TYPES}

    paths = candidates(git("ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "examples"))
    result = {}
    if (project / MANIFEST).is_file():
        runner = Path(__file__).resolve().parents[2] / "build/examples/run.py"
        root = Path(git("rev-parse", "--show-toplevel").decode().strip())
        entries = runpy.run_path(str(runner))["load_manifest"](project, root)
        paths.add(MANIFEST)
        for entry in entries:
            name = entry["source"].relative_to(project.resolve()).as_posix()
            if entry["code"] is None:
                paths.add(name)
            elif source_path is None or entry["source"] != source_path.resolve():
                paths.add(name)
                if companion_fences is not None:
                    companion_fences[f"{name}#{entry['fence']}"] = entry["language"], entry["code"]
    if revision is None:
        if paths:
            raise ValueError("standalone scripts and manifests require a Script revision")
        return {}
    try:
        if not re.fullmatch("[0-9a-f]{7,64}", revision) or git("cat-file", "-t", revision) != b"commit\n":
            raise ValueError("Script revision must identify a commit")
    except subprocess.CalledProcessError:
        raise ValueError(f"unknown Script revision {revision}") from None
    old = candidates(git("ls-tree", "-r", "--name-only", "-z", revision, "--", "examples"))
    for name in sorted(paths | old):
        path = project / name
        if not path.is_file() or path.resolve() != path.absolute():
            raise ValueError(f"missing or symlinked example {name}")
        data = path.read_bytes()
        try:
            committed = git("show", f"{revision}:./{name}")
        except subprocess.CalledProcessError:
            raise ValueError(f"{name} missing from Script revision {revision}") from None
        if data != committed:
            raise ValueError(f"{name} differs from Script revision {revision}")
        if path.suffix.lower() in SCRIPT_TYPES:
            result[name] = SCRIPT_TYPES[path.suffix.lower()], data.decode()
    return result


def _observation(value: str) -> bool:
    # A bare code quotation locates a passage but records no judgement.
    prose = re.sub(r"`[^`]*`", "", value).strip(" .,:*-")
    return bool(prose) and not MISSING.fullmatch(prose)


def _scope_map(section: str, expected: dict, brief: str) -> dict[str, set[str]]:
    """Optional item scopes are part of the brief bound to each assignment."""
    records = re.findall(r"^[ \t]*(?:[-*+]|\d+[.)])[ \t]+Code scope\b.*$", section, re.M | re.I)
    if not records:
        return {}
    import primer_evidence as evidence
    errors = []
    _, concepts = evidence._validate_brief(outside_fences(brief), errors)
    if errors:
        raise ValueError("cannot map code scopes without a valid brief: " + "; ".join(errors))
    known = {route for route, _ in concepts} | {f"{route}/{concept}" for route, concept in concepts}
    result = {}
    for record in records:
        match = re.fullmatch(r"- Code scope: ([^|]+) \| ([^|]+)", record)
        if not match:
            raise ValueError(f"malformed Code scope: {record}")
        scopes = {key.strip() for key in match[1].split(",")}
        if scopes - known:
            raise ValueError(f"unknown Code scope: {sorted(scopes - known)}")
        for item in match[2].split(","):
            name = item.strip()
            if name in result or name not in expected:
                raise ValueError(f"duplicate or unknown Code scope item {name}")
            result[name] = scopes
    return result


def _records(text: str, expected: dict, scripts: dict, *, reviewers: dict | None = None,
             scopes: dict | None = None) -> bool:
    """Require exact, unambiguous coverage. Return whether audit work remains."""
    seen = set()
    incomplete = False
    for line in text.splitlines():
        if not re.match(r"^\s*(?:[-*+]|\d+[.)])\s+M2\b", line, re.I):
            continue
        cells = [cell.strip() for cell in line.removeprefix("- M2 ").split(" | ")]
        if not line.startswith("- M2 ") or len(cells) not in (6, 7):
            raise ValueError(f"malformed M2 record: {line}")
        language, ids, path, status, first, second, *reason = cells
        names = [] if ids == "-" else [name.strip() for name in ids.split(",")]
        if any(name in scripts or not re.fullmatch(r"[^#,]*#[^ ,]+|L[1-9]\d*", name) for name in names):
            raise ValueError("M2 listing must be a Pandoc ID or opening line")
        if path != "-":
            if path not in scripts:
                raise ValueError(f"invalid M2 script path {path}")
            names.append(path)
        if not names:
            raise ValueError("M2 record needs a listing or script")
        label = f"M2 {language} {ids} {path}"
        if reviewers is None:
            if status not in {"retain", "revised", "exception"} or (status == "exception") != bool(reason):
                raise ValueError(f"{label}: expected retain, revised or exception with reason")
            if not all(_observation(value) for value in (first, second, *reason)):
                raise ValueError(f"{label}: record layout, operations and any exception rationale")
            finding = first + " " + second
        else:
            if status not in {"verified", "gap", "not-checked"} or reason or not _observation(second):
                raise ValueError(f"{label}: need audit status and finding")
            if first not in reviewers:
                raise ValueError(f"{label}: unknown formal reviewer {first}")
            incomplete |= status != "verified"
            finding = second
        anchors = [value for value in re.findall(r"`([^`]+)`", finding) if value.strip()]
        for name in names:
            if name in seen or name not in expected or expected[name][0] != language:
                raise ValueError(f"{label}: duplicate, unknown or mismatched item {name}")
            seen.add(name)
            if reviewers is not None and "*" not in reviewers[first]:
                # Preflight already rejects authorship overlap for every assigned scope.
                if not scopes or name not in scopes:
                    raise ValueError(f"{name}: require a whole-primer reviewer or a Code scope declaration")
                for key in scopes[name]:
                    if not reviewers[first].intersection({key, key.partition("/")[0]}):
                        raise ValueError(f"{name}: {key} outside {first}'s formal review scope")
            if status != "not-checked" and not any(
                    re.search(r"(?<!\w)" + re.escape(value) + r"(?!\w)", expected[name][1])
                    if value.isidentifier() else value in expected[name][1] for value in anchors):
                raise ValueError(f"{label}: quote a code fragment from {name} in backticks")
    missing = sorted(expected.keys() - seen)
    if missing:
        raise ValueError("missing M2 evidence for " + ", ".join(missing))
    return incomplete


def check(section: str, subchecks: dict, source: bytes, project: Path | None, *,
          audit: str | None = None, reviewers: dict | None = None, brief: str = "",
          source_path: Path | None = None) -> bool:
    """Check the draft and, when supplied, independent audit against the same inventory."""
    expected = listings(source.decode())
    records = re.findall(r"^[ \t]*(?:[-*+]|\d+[.)])[ \t]+Script revision\b.*$", section, re.M | re.I)
    revisions = re.findall(r"^- Script revision:[ \t]*(.*?)[ \t]*$", section, re.M)
    if len(revisions) > 1 or len(records) != len(revisions):
        raise ValueError("malformed or duplicate Script revision")
    files = {}
    if project is not None:
        files = scripts(project, revisions[0] if revisions else None, source_path, companion_fences=expected)
        if files and subchecks.get("standalone", ("",))[0] != "checked":
            raise ValueError("standalone scripts require a checked standalone subcheck")
        expected.update(files)
    if expected and subchecks.get("code", ("",))[0] != "checked":
        raise ValueError("code listings or scripts require a checked code subcheck")
    scopes = _scope_map(section, expected, brief)
    _records(section, expected, files)
    if audit is not None:
        return _records(outside_fences(audit), expected, files, reviewers=reviewers, scopes=scopes)
    return False
