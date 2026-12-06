#!/usr/bin/env python3
"""Save a magnified screenshot of one part of a rendered block: around an edge
label, or around a node, at --scale times (default 4). Use it to see a small
detail the full screenshot hides, such as whether a label covers the bar of a
cardinality marker.

  zoom.py FILE OUT.png (--label TEXT | --node ID) [--pad PX] [--scale N] [--dark] [--block N] [--version V]
"""
from pathlib import Path

from _page import RENDER, page, parser, source

JS = r"""([label, node, pad]) => {
  const svg = document.querySelector('#c svg');
  let el = null;
  if (label !== null) el = [...svg.querySelectorAll('.edgeLabel')].find(e => (e.textContent || '').trim() === label);
  else el = [...svg.querySelectorAll('g.node, g.statediagram-state, g.classGroup, g.er.entityBox')]
    .find(g => (g.getAttribute('data-id') || g.id).replace(/^d\d+-/, '').replace(/^(flowchart|state|classId|entity)-/, '').replace(/-\d+$/, '') === node);
  if (!el) return null;
  const r = el.getBoundingClientRect();
  return { x: Math.max(0, r.left - pad), y: Math.max(0, r.top - pad), width: r.width + 2 * pad, height: r.height + 2 * pad };
}"""

ap = parser(__doc__.split('\n\n')[0])
ap.add_argument('out', type=Path, help='PNG to write')
g = ap.add_mutually_exclusive_group(required=True)
g.add_argument('--label', help='exact text of an edge label')
g.add_argument('--node', help='node, state, class, or entity ID')
ap.add_argument('--pad', type=float, default=35, help='margin around it in px (default 35)')
ap.add_argument('--scale', type=float, default=4, help='magnification (default 4)')
ap.add_argument('--dark', action='store_true', help='on #0d1117 instead of white')
a = ap.parse_args()
with page(a.version, scale=a.scale, background='#0d1117' if a.dark else '#ffffff') as pg:
    pg.evaluate(RENDER, source(a))
    box = pg.evaluate(JS, [a.label, a.node, a.pad])
    if not box:
        raise SystemExit(f'no label or node matching {a.label or a.node}')
    pg.screenshot(path=str(a.out), clip=box, full_page=True)  # a node past the 2400 px viewport
    print(a.out)
