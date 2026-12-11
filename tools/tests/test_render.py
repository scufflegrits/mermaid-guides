#!/usr/bin/env python3
"""Tests for render_check.py. Run with the Python that has Playwright, from the repository root:

    ~/.venv/bin/python tools/tests/test_render.py [--part svg|hints|expect] [--update]

1. svg: hand-drawn SVGs pin each measure's boundaries: two edges converging on
   a shared end against two that cross 27 px from a shared node; a border touch,
   a shallow clip, and a deep hit; end names read from edge IDs.
2. hints: source_hints() reads state transitions in source order, with [*] as
   the start or end of its own state block, and named flowchart edges.
3. expect: every test, variant, and template, rendered as written with Mermaid
   12.3.0 and 11.16.1, against eval/expected.json, the known results. A count
   above its expectation is a NEW problem (exit 1). A count below it is a
   CHANGED known result (exit 3 if nothing is new): look at the screenshots,
   then run with --update to record it. A render missing from the file is
   expected clean. --update rewrites the file from this run; review the diff.
"""
import argparse
import contextlib
import io
import json
import sys
import tempfile
from pathlib import Path

TESTS = Path(__file__).resolve().parent
MERMAID = TESTS.parent.parent
sys.path.insert(0, str(TESTS.parent))
import render_check as rc  # noqa: E402

EXPECTED = MERMAID / 'eval/expected.json'
COUNTS = ('failed', 'crossings', 'sharedEnds', 'through', 'clips', 'titleHits', 'labelOverlap', 'outsideCard',
          'markerCover', 'detached', 'collapsed')
VERSIONS = ('12.3.0', '11.16.1')
failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
    print(('ok   ' if cond else 'FAIL ') + msg)


def svg(nodes, edges):
    """nodes: {name: (x, y, w, h)}; edges: {mermaid_edge_id: 'path d'}."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">']
    for i, (n, (x, y, w, h)) in enumerate(nodes.items()):
        out.append(f'<g class="node" id="flowchart-{n}-{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#eef"/></g>')
    for eid, d in edges.items():
        out.append(f'<path class="flowchart-link" id="{eid}" d="{d}" fill="none" stroke="#000"/>')
    return ''.join(out) + '</svg>'


ABC = {'A': (70, 170, 60, 30), 'B': (270, 170, 60, 30), 'C': (150, 300, 100, 40)}
DIAG = {'A': (20, 20, 60, 30), 'C': (300, 300, 60, 40), 'D': (150, 150, 60, 40)}
# D's lower-left corner is (150, 190); a line y = x + k passes it at depth (40 - k) / 2.
CASES = [
    ('two arrows converge on a shared end (ends 6 px apart, meeting 27 px from C)',
     svg(ABC, {'L_A_C_0': 'M100,200 L210,280 L203,300', 'L_B_C_0': 'M300,200 L190,280 L197,300'}),
     {'crossings': 0, 'sharedEnds': 1}),
    ('two edges cross 27 px from their shared node C, ends 70 px apart',
     svg(ABC, {'L_A_C_0': 'M100,200 L210,280 L235,300', 'L_B_C_0': 'M300,200 L190,280 L165,300'}),
     {'crossings': 1, 'sharedEnds': 0}),
    ('a line 0.25 px inside a corner is a border touch',
     svg(DIAG, {'L_A_C_0': 'M50,50 L50,89.5 L260.5,300 L300,320'}), {'clips': 0, 'through': 0}),
    ('a line 2 px inside a corner is a shallow clip',
     svg(DIAG, {'L_A_C_0': 'M50,50 L50,86 L264,300 L300,320'}), {'clips': 1, 'through': 0}),
    ('a line 10 px inside a corner runs through the node',
     svg(DIAG, {'L_A_C_0': 'M50,50 L50,70 L280,300 L300,320'}), {'clips': 0, 'through': 1}),
]


def part_svg(p):
    b, pg = rc.open_page(p, VERSIONS[0])
    for name, drawing, want in CASES:
        m = pg.evaluate(rc.MEASURE, ['', {'svg': drawing}])
        got = {k: m[k] for k in want}
        check(got == want, f'svg: {name}: {got}' + ('' if got == want else f', expected {want}'))
        check(m['attribution'] == 'source', f"svg: {name}: end names from the edge IDs ({m['attribution']})")
    b.close()


def part_hints():
    src = ('---\nconfig:\n  layout: elk\n---\nstateDiagram-v2\n  [*] --> A\n  state P {\n    [*] --> B\n'
           '    B --> [*]\n  }\n  A --> P: go %% note\n  P --> [*]\n')
    got = rc.source_hints(src)['transitions']
    want = [['root_start', 'A'], ['P_start', 'B'], ['B', 'P_end'], ['A', 'P'], ['P', 'root_end']]
    check(got == want, f'hints: state transitions in source order, [*] per block: {got}')
    got = rc.source_hints('flowchart TB\n  a e1@--> b\n  b e2@-.->|x| c\n  c --> d\n')['named']
    check(got == {'e1': ['a', 'b'], 'e2': ['b', 'c']}, f'hints: named flowchart edges: {got}')


def files():
    ev = MERMAID / 'eval'
    return sorted((ev / 'tests').glob('*.md')) + sorted((ev / 'tests/variants').glob('*.md')) + sorted(
        (MERMAID / 'templates').glob('*.md'))


def run_all(version, paths, out):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
        rc.main(['--json', '--compare', 'none', '--version', version, '--out', str(out)] + [str(f) for f in paths])
    res = {}
    for line in buf.getvalue().splitlines():
        if not line.startswith('{'):
            continue
        r = json.loads(line)
        key = f"{Path(r['file']).resolve().relative_to(MERMAID)}:{r['line']}@{version}"
        c = {k: r.get(k, 0) for k in COUNTS[1:]}
        c['failed'] = int(r['status'] == 'FAILED')
        res[key] = {'counts': {k: v for k, v in c.items() if v}, 'status': r['status'],
                    'details': [x for k in ('crossings', 'sharedEnds', 'through', 'clips', 'titleHits', 'labelOverlap',
                                            'outsideCard', 'markerCover', 'detached', 'collapsed') for x in r.get('details', {}).get(k, [])]
                    + ([r['error']] if 'error' in r else [])}
    return res


def part_expect(update):
    expected = json.loads(EXPECTED.read_text()) if EXPECTED.exists() else {}
    got = {}
    with tempfile.TemporaryDirectory() as tmp:
        for v in VERSIONS:
            got.update(run_all(v, files(), Path(tmp) / v))
    if update:
        known = {k: v for k, v in sorted(got.items()) if v['counts']}
        for k, v in known.items():
            v['reason'] = expected.get(k, {}).get('reason', 'TODO: say why this is expected')
        EXPECTED.write_text(json.dumps(known, indent=1) + '\n')
        print(f'wrote {len(known)} known result(s) to {EXPECTED.relative_to(MERMAID)}; review the diff and the reasons')
        return 0
    changed = []
    for k in sorted(set(got) | set(expected)):
        if k not in got:
            changed.append(f'{k}: expected but not rendered (renamed or removed?)')
            continue
        want, have = expected.get(k, {}).get('counts', {}), got[k]['counts']
        for c in COUNTS:
            if have.get(c, 0) > want.get(c, 0):
                check(False, f'expect: {k}: NEW {c} {want.get(c, 0)} -> {have[c]}: ' + '; '.join(got[k]['details']))
            elif have.get(c, 0) < want.get(c, 0):
                changed.append(f'{k}: {c} {want[c]} -> {have.get(c, 0)} (known result changed; look, then --update)')
    check(True, f'expect: {len(got)} renders, {sum(1 for k in got if got[k]["counts"])} with known results')
    for x in changed:
        print('CHANGED ' + x)
    return 3 if changed and not failures else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--part', choices=('svg', 'hints', 'expect'), action='append')
    ap.add_argument('--update', action='store_true', help='rewrite eval/expected.json from this run')
    a = ap.parse_args()
    parts = a.part or ['svg', 'hints', 'expect']
    from playwright.sync_api import sync_playwright
    code = 0
    if 'hints' in parts:
        part_hints()
    if 'svg' in parts:
        with sync_playwright() as p:
            part_svg(p)
    if 'expect' in parts:
        code = part_expect(a.update)
    print(f'{len(failures)} failure(s)')
    return 1 if failures else code


if __name__ == '__main__':
    sys.exit(main())
