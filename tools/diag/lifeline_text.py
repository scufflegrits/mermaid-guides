#!/usr/bin/env python3
"""For a sequence diagram, how much of each lifeline still shows where it passes
behind a message or fragment label: the rows inside the label, at the
lifeline, where a render with lifelines differs from one without them. The
sequence template's white halo (themeCSS on .messageText and .loopText) should
leave only the rows just above and below the letters; without it the line shows
in nearly every row. The render check does not measure sequence text; this does.

  lifeline_text.py FILE [--block N] [--version V] [--no-halo] [--svg]

FILE is a Markdown file (its block is rendered with Mermaid V), or with --svg
a saved SVG, such as one VS Code's preview wrote (eval/vscode/preview.py).
--no-halo removes the halo rule first, for comparison.
"""
import re
import struct
import zlib
from pathlib import Path

from _page import RENDER, page, parser, source

SCALE = 3


def png_rgb(data):
    """Rows of (r, g, b) from an 8-bit RGB or RGBA PNG, as Chromium writes them."""
    pos, chunks, w, h, ct = 8, [], 0, 0, 0
    while pos < len(data):
        n, t = struct.unpack('>I4s', data[pos:pos + 8])
        d = data[pos + 8:pos + 8 + n]
        pos += 12 + n
        if t == b'IHDR':
            w, h, _, ct = struct.unpack('>IIBB', d[:10])
        elif t == b'IDAT':
            chunks.append(d)
    bpp = 4 if ct == 6 else 3
    raw, stride, rows, prev = zlib.decompress(b''.join(chunks)), w * bpp, [], bytearray(w * bpp)
    for y in range(h):
        f = raw[y * (stride + 1)]
        line = bytearray(raw[y * (stride + 1) + 1:(y + 1) * (stride + 1)])
        for i in range(stride):
            a = line[i - bpp] if i >= bpp else 0
            b = prev[i]
            c = prev[i - bpp] if i >= bpp else 0
            if f == 1:
                line[i] = (line[i] + a) & 255
            elif f == 2:
                line[i] = (line[i] + b) & 255
            elif f == 3:
                line[i] = (line[i] + (a + b) // 2) & 255
            elif f == 4:
                pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
                line[i] = (line[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        rows.append([tuple(line[x * bpp:x * bpp + 3]) for x in range(w)])
        prev = line
    return rows


CROSSINGS = """() => { const s = document.querySelector('#c svg');
  const xs = [...s.querySelectorAll('line[class*=actor-line]')].map(l => { const r = l.getBoundingClientRect(); return r.x + r.width / 2; });
  const out = [];
  for (const t of s.querySelectorAll('text.messageText, text.loopText')) { const r = t.getBoundingClientRect();
    for (const x of xs) if (x > r.left + 2 && x < r.right - 2)
      out.push({ t: t.textContent.replace(/\\s+/g, ' ').trim().slice(0, 40), x: Math.round(x), y0: Math.round(r.top + 1), y1: Math.round(r.bottom - 1) }); }
  return out; }"""

ap = parser(__doc__.split('\n\n')[0])
ap.add_argument('--no-halo', action='store_true', help='remove the halo rule first, for comparison')
ap.add_argument('--svg', action='store_true', help='FILE is a saved SVG, not Markdown')
a = ap.parse_args()
with page(a.version, scale=SCALE) as pg:
    if a.svg:
        svg = Path(a.file).read_text()
        if a.no_halo:
            svg = re.sub(r'[^}]*paint-order:\s*stroke[^}]*}', '', svg)
        pg.evaluate("(s) => { const c = document.getElementById('c'); c.innerHTML = s; const v = c.querySelector('svg'), vb = v.viewBox.baseVal;"
                    " v.removeAttribute('style'); v.setAttribute('width', vb.width); v.setAttribute('height', vb.height); }", svg)
    else:
        src = source(a)
        if a.no_halo:
            src = re.sub(r'^\s*themeCSS:.*paint-order.*\n', '', src, flags=re.M)
        pg.evaluate(RENDER, src)
    hits = pg.evaluate(CROSSINGS)
    if not hits:
        raise SystemExit('no lifeline passes behind a message or fragment label')
    # Only a strip around each lifeline is read, which keeps the PNG decoding fast.
    clip = lambda h: {'x': h['x'] - 2, 'y': h['y0'], 'width': 5, 'height': max(h['y1'] - h['y0'], 1)}
    shown = [png_rgb(pg.screenshot(clip=clip(h))) for h in hits]
    pg.add_style_tag(content='line[class*=actor-line] { visibility: hidden; }')
    bare = [png_rgb(pg.screenshot(clip=clip(h))) for h in hits]
total = rows_all = 0
for h, sh, ba in zip(hits, shown, bare):
    n = sum(1 for rs, rb in zip(sh, ba) if any(sum(abs(p - q) for p, q in zip(u, v)) > 60 for u, v in zip(rs, rb)))
    total += n
    rows_all += len(sh)
    print(f"{h['t']!r} at x {h['x']}: the line shows in {n} of {len(sh)} rows")
print(f'in all: {total} of {rows_all} rows ({100 * total // max(rows_all, 1)}%)')
