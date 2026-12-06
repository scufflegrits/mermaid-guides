#!/usr/bin/env python3
"""List the SVG elements a rendered block draws: tag, class, parent, computed
stroke and fill, and size. Use it to find which element draws something seen
in a screenshot (a border, a strip, a background) before writing a themeCSS
selector for it.

  svg_elements.py FILE [--selector CSS] [--min-width PX] [--block N] [--version V]

Example: the state card's border came from rect.outer, not the group's rect:
  svg_elements.py templates/state.md --selector '[id*="SG_CARD"] rect' --min-width 300
"""
from _page import RENDER, page, parser, source

JS = r"""([sel, minw]) => {
  const svg = document.querySelector('#c svg'), out = [];
  for (const e of svg.querySelectorAll(sel)) {
    const r = e.getBoundingClientRect(); if (r.width < minw) continue;
    const cs = getComputedStyle(e), par = e.parentElement;
    out.push(`${e.tagName}${e.id ? '#' + e.id.replace(/^d\d+-/, '') : ''} class="${e.getAttribute('class') || ''}" `
      + `parent=${par.tagName}.${(par.getAttribute('class') || '').replace(/ /g, '.')} `
      + `stroke=${cs.stroke} fill=${cs.fill} ${Math.round(r.width)}x${Math.round(r.height)} at ${Math.round(r.left)},${Math.round(r.top)}`);
  }
  return out;
}"""

ap = parser(__doc__.split('\n\n')[0])
ap.add_argument('--selector', default='rect, path, polygon, line', help='CSS selector (default: shapes)')
ap.add_argument('--min-width', type=float, default=0, help='skip elements narrower than this')
a = ap.parse_args()
with page(a.version) as pg:
    pg.evaluate(RENDER, source(a))
    for line in pg.evaluate(JS, [a.selector, a.min_width]):
        print(line)
