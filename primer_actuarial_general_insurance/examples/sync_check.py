#!/usr/bin/env python3
"""Check classification and correspondence of Python and R document fences."""
import importlib.util
from pathlib import Path
import re
import sys
import tomllib

PRIMER = Path(__file__).resolve().parent.parent
RUNNER = PRIMER.parent / 'maintenance/build/examples/run.py'
spec = importlib.util.spec_from_file_location('example_runner', RUNNER)
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)
OPEN = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')
ID = re.compile(r'(?<!\S)#([A-Za-z][A-Za-z0-9_-]*)(?=\s|\}|$)')
MARKER = re.compile(r'^\s*#\s*sync:(begin|end)\s+([A-Za-z][A-Za-z0-9_-]*)\s*$')
NESTED_FENCE = re.compile(r'^(?:\s|>|[-+*]\s|\d+[.)]\s)*(`{3,}|~{3,})')
# These are the primer's deliberately paired complete examples, not a rule for
# unrelated or future illustrative fences.
PAIRED_EXAMPLES = (
    'pricing', 'experience', 'experience-probability', 'experience-tail', 'reserving', 'reserving-triangle', 'reserving-diagnostics', 'catastrophe', 'risk', 'risk-cash', 'risk-liquidity',
    'pricing-reserving-depth', 'legacy-aggregate', 'legacy-reserve', 'model-risk', 'model-decision', 'credibility-recovery', 'credibility-cash',
    'transfer', 'event-transfer', 'operating-depth', 'risk-depth', 'risk-depth-continuation', 'teaching-repairs', 'teaching-repairs-continuation',
    'policy-records', 'policy-portfolio', 'policy-pricing', 'policy-reserving', 'policy-catastrophe', 'practical-workshop', 'practical-reserve', 'practical-curve', 'practical-treaty', 'matched-decision', 'reinsurance-accounts',
)


def fail(message):
    raise ValueError(message)


def fences(text, spans=None):
    found = {}
    opening = None
    content = []
    for number, line in enumerate(text.splitlines(keepends=True)):
        if opening is None:
            match = OPEN.match(line)
            if match:
                opening = (match.group(1), match.group(2).strip(), number)
                content = []
            elif NESTED_FENCE.match(line):
                fail('nested or indented fences are unsupported')
            continue
        delimiter, info, start = opening
        if re.fullmatch(r' {0,3}' + re.escape(delimiter[0]) + '{' + str(len(delimiter)) + r',}\s*', line):
            words = info.replace('{', ' ').replace('}', ' ').split()
            # Bare language is the first info word; Pandoc attributes use classes.
            candidates = ([words[0]] if words and not info.startswith('{') else [])
            candidates += [word[1:] for word in words if word.startswith('.')]
            languages = [word.lower() for word in candidates if word.lower() in ('python', 'r')]
            if len(languages) > 1:
                fail('ambiguous fence language')
            language = languages[0] if languages else ''
            if language in ('python', 'r'):
                ids = ID.findall(info.replace('{', ' '))
                if len(ids) != 1 or ids[0] in found:
                    fail('every Python/R fence needs one unique ID')
                found[ids[0]] = (language, ''.join(content))
                if spans is not None:
                    spans[ids[0]] = (start, number)
            opening = None
        else:
            content.append(line)
    if opening is not None:
        fail('unclosed fence')
    return found


def check_pairs(lines, spans):
    """Check authored pair adjacency; this does not test rendered controls."""
    for prefix in PAIRED_EXAMPLES:
        python, r = prefix + '-python', prefix + '-r'
        if python not in spans or r not in spans:
            fail('missing intended pair: ' + prefix)
        p_start, p_end = spans[python]
        r_start, _ = spans[r]
        before = p_start - 1
        while before >= 0 and not lines[before].strip():
            before -= 1
        if before < 0 or lines[before].strip() != '**Python:**':
            fail('missing Python label: ' + prefix)
        between = [line.strip() for line in lines[p_end + 1:r_start] if line.strip()]
        # Pandoc drops this explicitly raw LaTeX page break from HTML.
        if (between[:3] == ['```{=latex}', r'\clearpage', '```'] or
                between[:3] == ['```{=latex}',
                                r'\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi',
                                '```']):
            between = between[3:]
        if between != ['**R:**']:
            fail('pair must be consecutive with an R label: ' + prefix)


def regions(text):
    result = {}
    active = None
    lines = []
    for line in text.splitlines(keepends=True):
        marker = MARKER.fullmatch(line.rstrip('\r\n'))
        if marker:
            kind, name = marker.groups()
            if kind == 'begin':
                if active is not None or name in result:
                    fail('duplicate or nested region marker')
                active, lines = name, []
            else:
                if active != name:
                    fail('unmatched region marker')
                result[name] = ''.join(lines)
                active = None
        elif re.match(r'^\s*#\s*sync:', line):
            fail('malformed region marker')
        elif active is not None:
            lines.append(line)
    if active is not None:
        fail('unmatched region marker')
    return result


def check(primer):
    mapping = tomllib.loads((primer / 'examples/code-map.toml').read_text(encoding='utf-8'))
    if set(mapping) != {'mapped', 'illustrative'} or not isinstance(mapping['mapped'], list) or not isinstance(mapping['illustrative'], list):
        fail('invalid code map')
    with (primer / 'primer_actuarial_general_insurance.md').open(encoding='utf-8', newline='') as source:
        document = source.read()
    spans = {}
    blocks = fences(document, spans)
    check_pairs(document.splitlines(), spans)
    classified = set()
    for name in mapping['illustrative']:
        if not isinstance(name, str) or name in classified or name not in blocks:
            fail('invalid illustrative classification')
        classified.add(name)
    entries = {}
    if mapping['mapped']:
        entries = {item['id']: item for item in runner.load_manifest(primer, primer.parent)}
    for item in mapping['mapped']:
        if not isinstance(item, dict) or set(item) not in ({'fence', 'example'}, {'fence', 'example', 'region'}):
            fail('invalid mapping')
        name, example = item['fence'], item['example']
        if not isinstance(name, str) or name in classified or name not in blocks or not isinstance(example, str) or example not in entries:
            fail('missing, duplicate or unknown mapping')
        entry = entries[example]
        if entry['code'] is not None or entry['language'] != blocks[name][0]:
            fail('mapping must reference a same-language standalone script')
        with entry['source'].open(encoding='utf-8', newline='') as source:
            text = source.read()
        parts = regions(text)
        if 'region' in item:
            region = item['region']
            if not isinstance(region, str) or region not in parts:
                fail('missing region')
            text = parts[region]
        def trim_final_newline(value):
            return value[:-1] if value.endswith('\n') else value
        if trim_final_newline(text) != trim_final_newline(blocks[name][1]):
            fail('code differs: ' + name)
        classified.add(name)
    if classified != set(blocks):
        fail('unclassified Python/R fence')


if __name__ == '__main__':
    try:
        check(PRIMER)
    except (ValueError, OSError, runner.ManifestError) as exc:
        print(f'code correspondence: {exc}', file=sys.stderr)
        sys.exit(1)
    print('code correspondence: passed')
