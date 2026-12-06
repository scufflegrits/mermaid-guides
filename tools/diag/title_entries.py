#!/usr/bin/env python3
"""List flowchart edges written from outside a titled group to a node inside it.

  title_entries.py FILE [FILE ...]

Such an edge enters the group from above under top-to-bottom layouts and can
run through the group's title (MMD-LAYOUT-09), which only a render shows. It is
a risk, not a finding: on the evaluation suite (2026-12-06) it flagged 7
flowcharts, of which 2 crossed a title on render (variants 11b and 30b), and
every title crossing the suite records was among them. Use it in lint-only
mode, where nothing is rendered, to decide which edges to check or whether to
leave a group untitled; with a render, trust the render check.

Reads source text only, like the linter; needs no browser. A node belongs to
the innermost group where it is declared or first used; a title made only of
spaces or `#nbsp;` counts as untitled.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import lint_mermaid as lm  # noqa: E402

SUB = re.compile(r'^\s*subgraph\s+(\w+)(?:\s*\[\s*"([^"]*)"\s*\])?')
DECL = re.compile(r'^\s*(\w+)\s*(?:\[|\(|\{|>)')
EDGE = re.compile(r'^\s*(\w+)\s+(?:\w+@)?[-.=<ox]*[-.=]{2,}[->ox]*(?:\|[^|]*\|)?\s*(\w+)\b')
KEYWORDS = {'class', 'classDef', 'style', 'linkStyle', 'direction', 'subgraph', 'end'}


def entries(lines):
    """(from, to, group) for each edge written into a titled group from outside it."""
    stack, home, titled, edges = [], {}, {}, []
    for line in lines:
        s = line.split('%%')[0]
        m = SUB.match(s)
        if m:
            title = (m.group(2) or '').replace('#nbsp;', '').strip()
            titled[m.group(1)] = bool(title)
            stack.append(m.group(1))
            continue
        if s.strip() == 'end' and stack:
            stack.pop()
            continue
        e = EDGE.match(s)
        if e and e.group(1) not in KEYWORDS:
            edges.append((e.group(1), e.group(2)))
            for n in e.groups():
                home.setdefault(n, list(stack))
            continue
        d = DECL.match(s)
        if d and d.group(1) not in KEYWORDS:
            home[d.group(1)] = list(stack)
    out = []
    for a, z in edges:
        ha, hz = home.get(a, []), home.get(z, [])
        entered = [g for g in hz if g not in ha and titled.get(g)]
        if entered:
            out.append((a, z, entered[-1]))
    return out


if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
    raise SystemExit(__doc__)
for f in sys.argv[1:]:
    for b in lm.blocks_of(Path(f)):
        if not any(l.strip().startswith(('flowchart', 'graph')) for l in b.lines):
            continue
        found = entries(b.lines)
        print(f'{f}:{b.start}: {len(found)} edge(s) into a titled group from outside')
        for a, z, g in found:
            print(f'    {a} --> {z} enters {g}')
