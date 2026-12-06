#!/usr/bin/env python3
"""For every edge end that carries a marker (arrowhead, diamond, triangle, ER
cardinality), print the gap to the node it belongs to and the direction the line
leaves the end in: cos near 1 means the line heads away from the node, as it
should, so the marker fills the gap; cos below 0 means the line heads back toward
the node and the marker sits on the far side, pointing away (the unattached
self-loop that MMD-LAYOUT-13 prevents). The render check's "detached" measure
uses the same test.

  edge_ends.py FILE [--all] [--block N] [--version V]

--all prints every end, not only those with a gap of 3 px or more.
"""
from _page import RENDER, page, parser, source

JS = r"""(all) => {
  const svg = document.querySelector('#c svg');
  const paths = [...svg.querySelectorAll('path[data-id], path.transition, path.relation, path.relationshipLine, g.edgePaths path, path.flowchart-link')]
    .filter((p, i, a) => a.indexOf(p) === i && p.getTotalLength && p.getTotalLength() > 1);
  const nodes = [...svg.querySelectorAll('g.node, g.statediagram-state, g.classGroup, g.er.entityBox')]
    .map(g => ({ id: g.getAttribute('data-id') || g.id.replace(/^d\d+-/, '').replace(/^(flowchart|state|classId|entity)-/, '').replace(/-\d+$/, ''),
                 r: g.getBoundingClientRect() })).filter(n => n.r.width > 2);
  const dist = (pt, r) => Math.hypot(Math.max(r.left - pt.x, 0, pt.x - r.right), Math.max(r.top - pt.y, 0, pt.y - r.bottom));
  const out = [];
  for (const p of paths) {
    const id = (p.getAttribute('data-id') || p.id || '').replace(/^d\d+-/, ''), L = p.getTotalLength(), m = p.getScreenCTM();
    const sc = q => ({ x: q.x * m.a + q.y * m.c + m.e, y: q.x * m.b + q.y * m.d + m.f });
    let own = [null, null];
    for (const a of nodes) if (id.startsWith(`id_${a.id}_`)) for (const b of nodes)
      if (new RegExp(`^id_${a.id}_${b.id}_\\d+$`).test(id)) own = [a, b];
    for (const [attr, d, d2, k] of [['marker-start', 0, Math.min(4, L), 0], ['marker-end', L, Math.max(L - 4, 0), 1]]) {
      if (!/url\(/.test(p.getAttribute(attr) || '')) continue;
      const a = sc(p.getPointAtLength(d)), b = sc(p.getPointAtLength(d2));
      const n = own[k] || nodes.map(x => [dist(a, x.r), x]).sort((u, v) => u[0] - v[0])[0][1], gap = dist(a, n.r);
      if (gap < 3 && !all) continue;
      const cx = (n.r.left + n.r.right) / 2, cy = (n.r.top + n.r.bottom) / 2, tx = b.x - a.x, ty = b.y - a.y, ox = a.x - cx, oy = a.y - cy;
      const cos = (tx * ox + ty * oy) / (Math.hypot(tx, ty) * Math.hypot(ox, oy) || 1);
      out.push(`${id || '(no id)'} ${attr}: node ${n.id}${own[k] ? '' : ' (nearest)'}, gap ${gap.toFixed(1)} px, cos ${cos.toFixed(2)}${cos < 0 ? '  <- points away' : ''}`);
    }
  }
  return out;
}"""

ap = parser(__doc__.split('\n\n')[0])
ap.add_argument('--all', action='store_true', help='print ends with no gap too')
a = ap.parse_args()
with page(a.version) as pg:
    pg.evaluate(RENDER, source(a))
    for line in pg.evaluate(JS, a.all):
        print(line)
