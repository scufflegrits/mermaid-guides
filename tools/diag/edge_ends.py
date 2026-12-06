#!/usr/bin/env python3
"""For every edge end that carries a marker (arrowhead, diamond, triangle, ER
cardinality), print the node it belongs to, the gap to that node, and the
direction the line leaves the end in: cos near 1 means the line heads away from
the node, as it should, so the marker fills the gap; cos below 0 means the line
heads back toward the node and the marker sits on the far side, pointing away
(the unattached loop that MMD-LAYOUT-13 prevents). It prints the render check's
own measure (render_check.py MEASURE, markerEnds), so the two always agree on
which node an end belongs to, and says whether the names came from the source
or, when the source could not be matched to the drawing, from geometry.

  edge_ends.py FILE [--all] [--block N] [--version V]

--all prints every end, not only those with a gap of 3 px or more.
"""
from _page import page, parser, source

import render_check as rc

ap = parser(__doc__.split('\n\n')[0])
ap.add_argument('--all', action='store_true', help='print ends with no gap too')
a = ap.parse_args()
src = source(a)
with page(a.version) as pg:
    m = pg.evaluate(rc.MEASURE, [src, rc.source_hints(src)])
    if 'error' in m:
        raise SystemExit(f"render failed: {m['error']}")
    note = f": {m['attributionWhy']}" if m['attribution'] in ('geometry', 'mixed') else ''
    print(f"end names from {m['attribution']}{note}")
    for e in m['markerEnds']:
        if e['gap'] is None:
            print(f"{e['id'] or '(no id)'} {e['attr']}: {e['edge']}, end not found")
            continue
        if e['gap'] < 3 and not a.all:
            continue
        print(f"{e['id'] or '(no id)'} {e['attr']}: {e['edge']}, node {e['node']}, gap {e['gap']:.1f} px, "
              f"cos {e['cos']:.2f}" + ('  <- points away' if e['cos'] < 0 else ''))
