#!/usr/bin/env python3
"""Print each edge label's box (its background) and its text's box, as distances
from the white card's left, right, top, and bottom edges; negative means outside.
A wrapped label's background is wider than its words, so the two can differ.
Use it when a screenshot shows a label on the card's edge (MMD-STY-05).

  label_boxes.py FILE [--near PX] [--block N] [--version V]

--near limits the output to labels within PX of a card edge (default: all).
"""
from _page import RENDER, page, parser, source

JS = r"""(near) => {
  const svg = document.querySelector('#c svg');
  const area = e => { const r = e.getBoundingClientRect(); return r.width * r.height; };
  const g = [...svg.querySelectorAll('[id*="SG_CARD"]')].sort((a, b) => area(b) - area(a))[0];
  if (!g) return ['no SG_CARD in this block'];
  const k = g.querySelector('rect, path, polygon').getBoundingClientRect(), out = [];
  const els = [...svg.querySelectorAll('g.edgeLabel, .edgeLabel')];
  for (const e of els.filter(e => !els.some(o => o !== e && o.contains(e)))) {
    const t = (e.textContent || '').replace(/\s+/g, ' ').trim(); if (!t) continue;
    const r = e.getBoundingClientRect(); let x = null;
    const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) { if (!n.data.trim()) continue; const q = document.createRange(); q.selectNodeContents(n);
      const b = q.getBoundingClientRect(); x = x ? { l: Math.min(x.l, b.left), r: Math.max(x.r, b.right), t: Math.min(x.t, b.top), b: Math.max(x.b, b.bottom) }
        : { l: b.left, r: b.right, t: b.top, b: b.bottom }; }
    const d = (L, R, T, B) => [L - k.left, k.right - R, T - k.top, k.bottom - B].map(v => Math.round(v));
    const bg = d(r.left, r.right, r.top, r.bottom), tx = x ? d(x.l, x.r, x.t, x.b) : null;
    if (near !== null && Math.min(...bg) > near) continue;
    out.push(`"${t.slice(0, 40)}" background ${bg.join('/')}` + (tx ? `, text ${tx.join('/')}` : '') + ' (left/right/top/bottom)');
  }
  return out;
}"""

ap = parser(__doc__.split('\n\n')[0])
ap.add_argument('--near', type=float, default=None, help='only labels within this many px of a card edge')
a = ap.parse_args()
with page(a.version) as pg:
    pg.evaluate(RENDER, source(a))
    for line in pg.evaluate(JS, a.near):
        print(line)
