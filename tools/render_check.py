#!/usr/bin/env python3
"""Render every Mermaid block in a file and check its layout (MMD-VER-01 to 04).

Usage:
  render_check.py [--out DIR] [--version 12.3.0] [--no-dagre] FILE [FILE ...]

For each block, in a headless Chromium-based browser:
- renders it as written (the GitHub view: Mermaid 12.3.0 by default) and, for
  flowchart, state, class, and ER diagrams, a copy forced to dagre (the
  fallback a host without ELK draws);
- reports parse or render errors, errors logged to the browser console,
  negative sizes, edge crossings, edges through nodes, edges through group-title
  text, edge labels that overlap another label or a node, and text that extends
  outside the white card (MMD-STY-05), and ER relationship labels that cover a
  cardinality marker, naming the edges, nodes, labels, titles, and text
  involved;
- saves PNG screenshots on white and on #0d1117 (GitHub dark) to --out, for
  looking at (MMD-VER-04).

Prints one line per render, with one indented line per problem found, and a
summary. Status: FAILED (a parse or render error, or an error in the browser
console: MMD-VER-03), CHECK (a negative size, a crossing, an edge through a node
or a title: MMD-VER-02), LOOK (label overlaps, text outside the white card, or
a covered ER marker only: open the screenshot and fix or report what you see; MMD-LAYOUT-12 counts
label overlaps for a hub drawn without ELK, --version 11.16.1), or clean. Clean
means only that none of these were measured: still look at the screenshots
(MMD-VER-04). Exit status: 1 if a block fails to render or the as-written render is
CHECK, 2 on a usage error, else 0. The dagre copy is reported but never fails
the run.

Counts are heuristics: crossings within 14 px of an edge's own ends are not
counted, and node boxes are rectangles, so look at every flagged drawing; two
edges meeting at their shared end can still count as a crossing. An edge is
named by the nodes at its ends (and its edge ID, if it has one); the ends are
found from the drawing, so a reply drawn as its own edge may name them in either
order. Labels are checked against leaf nodes only: a label touching the border
of a container (the card, a composite state) is not counted.

Needs Python Playwright (pip install playwright) and a Chromium-based browser:
set BROWSER to its executable, or run "playwright install chromium" once.
Mermaid loads from mermaid/node_modules/mermaid-<version> (12.3.0 is installed
by npm ci in mermaid/), so no network is needed; any other --version loads from
cdn.jsdelivr.net.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

ELK_TYPES = ('flowchart', 'graph', 'stateDiagram', 'classDiagram', 'erDiagram')


def with_layout(src, lay):
    fm = re.match(r'---\n(.*?)\n---\n', src, re.S)
    body = fm.group(1)
    if re.search(r'^\s*layout:', body, re.M):
        body = re.sub(r'^(\s*)layout:.*$', rf'\1layout: {lay}', body, count=1, flags=re.M)
    else:
        body = body.replace('config:\n', f'config:\n  layout: {lay}\n', 1)
    return f'---\n{body}\n---\n' + src[fm.end():]


MEASURE = r"""
async (src) => {
  const c = document.getElementById('c');
  let o;
  try { o = await mermaid.render('d' + Math.floor(Math.random() * 1e9), src); }
  catch (e) { c.innerHTML = ''; return { error: String(e.message || e).slice(0, 300) }; }
  c.innerHTML = o.svg;
  const svg = c.querySelector('svg');
  const vb = svg.viewBox.baseVal;
  svg.style.maxWidth = 'none'; svg.setAttribute('width', vb.width); svg.setAttribute('height', vb.height);
  const neg = (o.svg.match(/\b(?:width|height)="-[\d.]+"/g) || []).length;
  // Edge paths for flowchart, state, class, ER.
  const paths = [...svg.querySelectorAll('path[data-id], path.transition, path.relation, path.relationshipLine, g.edgePaths path, path.flowchart-link')]
    .filter((p, i, a) => a.indexOf(p) === i && p.getTotalLength && p.getTotalLength() > 1)
    .filter(p => getComputedStyle(p).opacity !== '0' && !(p.getAttribute('style') || '').includes('opacity:0'));
  const toScreen = (p, pt) => { const m = p.getScreenCTM(); return { x: pt.x * m.a + pt.y * m.c + m.e, y: pt.x * m.b + pt.y * m.d + m.f }; };
  const polys = paths.map(p => { const L = p.getTotalLength(), n = Math.max(2, Math.ceil(L / 4)), pts = [];
    for (let i = 0; i <= n; i++) pts.push(toScreen(p, p.getPointAtLength(L * i / n))); return pts; });
  // A node's name is its ID in the source where Mermaid keeps it (d123-flowchart-NAME-0 gives NAME).
  const nodeName = g => g.getAttribute('data-id') || g.id.replace(/^d\d+-/, '').replace(/^(flowchart|state|classId|entity)-/, '').replace(/-\d+$/, '');
  const nodes = [...svg.querySelectorAll('g.node, g.statediagram-state, g.classGroup, g.er.entityBox')]
    .map(g => ({ id: nodeName(g), r: g.getBoundingClientRect() })).filter(n => n.r.width > 2 && n.r.height > 2);
  // An edge's name: the nodes at its two ends, and its edge ID if the source gave one.
  const near6 = (pt, r) => pt.x > r.left - 6 && pt.x < r.right + 6 && pt.y > r.top - 6 && pt.y < r.bottom + 6;
  const endOf = pt => (nodes.filter(n => near6(pt, n.r)).sort((a, b) => a.r.width * a.r.height - b.r.width * b.r.height)[0] || { id: '?' }).id;
  const edgeNames = polys.map((P, i) => { const id = paths[i].getAttribute('data-id') || paths[i].id || '', s = `${endOf(P[0])} -- ${endOf(P[P.length - 1])}`;
    return /^(L[-_]|edge\d|id\d|id_|$)/.test(id) ? s : `${s} (${id})`; });
  const short = t => { t = t.replace(/\s+/g, ' ').trim(); return t.length > 40 ? t.slice(0, 39) + '…' : t; };
  // Outermost edge-label elements only (a label's inner span matches too).
  const labelEls = [...svg.querySelectorAll('g.edgeLabel, .edgeLabel')];
  const labels = labelEls.filter(e => !labelEls.some(o => o !== e && o.contains(e)))
    .map(g => ({ r: g.getBoundingClientRect(), t: short(g.textContent || '') })).filter(l => l.r.width > 2 && l.r.height > 2);
  const details = { crossings: [], through: [], titleHits: [], labelOverlap: [], outsideCard: [], markerCover: [] };
  const near = (a, b, d) => Math.hypot(a.x - b.x, a.y - b.y) < d;
  const inter = (p1, p2, p3, p4) => { const d = (p2.x - p1.x) * (p4.y - p3.y) - (p2.y - p1.y) * (p4.x - p3.x);
    if (Math.abs(d) < 1e-9) return null; const t = ((p3.x - p1.x) * (p4.y - p3.y) - (p3.y - p1.y) * (p4.x - p3.x)) / d,
    u = ((p3.x - p1.x) * (p2.y - p1.y) - (p3.y - p1.y) * (p2.x - p1.x)) / d;
    return (t > 0 && t < 1 && u > 0 && u < 1) ? { x: p1.x + t * (p2.x - p1.x), y: p1.y + t * (p2.y - p1.y) } : null; };
  // Crossings: intersections away from both paths' endpoints (shared nodes are not crossings).
  const crossings = [];
  for (let i = 0; i < polys.length; i++) for (let j = i + 1; j < polys.length; j++) {
    const A = polys[i], B = polys[j], ends = [A[0], A[A.length - 1], B[0], B[B.length - 1]], hits = [];
    for (let a = 0; a < A.length - 1; a++) for (let b = 0; b < B.length - 1; b++) {
      const h = inter(A[a], A[a + 1], B[b], B[b + 1]);
      if (h && !ends.some(e => near(e, h, 14)) && !hits.some(x => near(x, h, 10))) hits.push(h);
    }
    crossings.push(...hits);
    for (const h of hits) details.crossings.push(`${edgeNames[i]} crosses ${edgeNames[j]}`);
  }
  // Edges passing through a node that is not one of their endpoints.
  const inside = (pt, r, pad) => pt.x > r.left + pad && pt.x < r.right - pad && pt.y > r.top + pad && pt.y < r.bottom - pad;
  let through = 0;
  polys.forEach((P, k) => {
    const endNodes = nodes.filter(n => inside(P[0], n.r, -6) || inside(P[P.length - 1], n.r, -6));
    const hit = nodes.filter(n => !endNodes.includes(n) && P.some(pt => inside(pt, n.r, 3)));
    through += hit.length;
    for (const n of hit) details.through.push(`${edgeNames[k]} runs through node ${n.id}`);
  });
  // Edges that run through a subgraph title (excluding the edge's own end nodes' areas).
  // A title's visible text, without padding or spaces (a padded title can sit off center).
  const textBox = (el) => {
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n, r = null;
    while ((n = w.nextNode())) {
      const s = n.data.search(/\S/); if (s < 0) continue;
      const g = document.createRange(); g.setStart(n, s); g.setEnd(n, n.data.search(/\S\s*$/) + 1);
      const b = g.getBoundingClientRect();
      r = r ? { left: Math.min(r.left, b.left), top: Math.min(r.top, b.top), right: Math.max(r.right, b.right), bottom: Math.max(r.bottom, b.bottom) } : b;
    }
    return r;
  };
  const titles = [...svg.querySelectorAll('g.cluster-label, .cluster-label')]
    .filter((e, i, a) => !a.some(o => o !== e && o.contains(e)))
    .map(e => ({ r: textBox(e), t: short(e.textContent || '') })).filter(x => x.r);
  let titleHits = 0;
  polys.forEach((P, k) => { for (const x of titles) if (P.some(pt => inside(pt, x.r, 0))) {
    titleHits++; details.titleHits.push(`${edgeNames[k]} runs through title "${x.t}"`); } });
  const ov = (a, b) => a.left < b.right - 2 && b.left < a.right - 2 && a.top < b.bottom - 2 && b.top < a.bottom - 2;
  let nodeOverlap = 0, labelOverlap = 0;
  for (let i = 0; i < nodes.length; i++) for (let j = i + 1; j < nodes.length; j++)
    if (ov(nodes[i].r, nodes[j].r) && !(nodes[i].r.left <= nodes[j].r.left && nodes[i].r.right >= nodes[j].r.right && nodes[i].r.top <= nodes[j].r.top && nodes[i].r.bottom >= nodes[j].r.bottom) && !(nodes[j].r.left <= nodes[i].r.left && nodes[j].r.right >= nodes[i].r.right && nodes[j].r.top <= nodes[i].r.top && nodes[j].r.bottom >= nodes[i].r.bottom)) nodeOverlap++;
  // Labels are checked against leaf nodes only: a box that holds another node (the card, a composite
  // state, a concurrency region) is a container, and a label touching its border is not an overlap.
  const holds = (o, r) => o.left <= r.left && o.right >= r.right && o.top <= r.top && o.bottom >= r.bottom;
  const leaves = nodes.filter(n => !nodes.some(o => o !== n && holds(n.r, o.r)));
  for (let i = 0; i < labels.length; i++) {
    for (let j = i + 1; j < labels.length; j++) if (ov(labels[i].r, labels[j].r)) {
      labelOverlap++; details.labelOverlap.push(`label "${labels[i].t}" overlaps label "${labels[j].t}"`); }
    for (const n of leaves) if (ov(labels[i].r, n.r)) {
      labelOverlap++; details.labelOverlap.push(`label "${labels[i].t}" overlaps node ${n.id}`); }
  }
  const bend = polys.reduce((s, P) => { let k = 0; for (let i = 1; i < P.length - 1; i++) {
    const a = Math.atan2(P[i].y - P[i - 1].y, P[i].x - P[i - 1].x), b = Math.atan2(P[i + 1].y - P[i].y, P[i + 1].x - P[i].x);
    let d = Math.abs(a - b); if (d > Math.PI) d = 2 * Math.PI - d; if (d > 0.5) k++; } return s + k; }, 0);
  const edgeLen = Math.round(polys.reduce((s, P) => s + P.slice(1).reduce((t, p, i) => t + Math.hypot(p.x - P[i].x, p.y - P[i].y), 0), 0));
  // ER relationship labels that cover a cardinality marker. A marker reaches along its line for
  // (markerWidth - refX) at the start and refX at the end, in stroke widths; a label box that holds a
  // point of the line within that reach hides part of the marker.
  let markerCover = 0;
  for (const p of paths) {
    if (!p.classList.contains('relationshipLine')) continue;
    const k = paths.indexOf(p), L = p.getTotalLength();
    const sw = parseFloat(getComputedStyle(p).strokeWidth) || 1;
    for (const [attr, atStart] of [['marker-start', true], ['marker-end', false]]) {
      const ref = (p.getAttribute(attr) || '').match(/url\(#([^)]+)\)/);
      const mk = ref && svg.querySelector(`marker[id="${ref[1]}"]`);
      if (!mk) continue;
      const units = mk.getAttribute('markerUnits') === 'userSpaceOnUse' ? 1 : sw;
      const w = parseFloat(mk.getAttribute('markerWidth')) || 0, rx = parseFloat(mk.getAttribute('refX')) || 0;
      const reach = Math.min(L / 2, (atStart ? w - rx : rx) * units);
      const pts = []; for (let d = 0; d <= reach; d += 2) pts.push(toScreen(p, p.getPointAtLength(atStart ? d : L - d)));
      for (const l of labels) {
        const r = l.r;
        if (pts.some(pt => pt.x > r.left + 2 && pt.x < r.right - 2 && pt.y > r.top + 2 && pt.y < r.bottom - 2)) {
          markerCover++;
          details.markerCover.push(`label "${l.t}" covers the marker at the ${endOf(polys[k][atStart ? 0 : polys[k].length - 1])} end of ${edgeNames[k]}`);
        }
      }
    }
  }
  // Text outside the white card (MMD-STY-05). The card is the shape of the SG_CARD group (flowchart,
  // state, class, ER) or the largest white rect (the sequence box); none found means no check.
  const area = e => { const r = e.getBoundingClientRect(); return r.width * r.height; };
  const cardGroup = [...svg.querySelectorAll('[id*="SG_CARD"]')].sort((a, b) => area(b) - area(a))[0];
  const cardShape = cardGroup ? cardGroup.querySelector('rect, path, polygon')
    : [...svg.querySelectorAll('rect.rect')].filter(r => /^(rgb\(255, ?255, ?255\)|#fff(fff)?|white)$/i.test(r.getAttribute('fill') || ''))
        .sort((a, b) => area(b) - area(a))[0];
  let outsideCard = 0;
  if (cardShape) {
    const k = cardShape.getBoundingClientRect(), seen = new Set();
    // A sequence diagram's white message region wider than its participant box leaves a dark notch.
    if (!cardGroup) for (const r of svg.querySelectorAll('rect.rect')) {
      const b = r.getBoundingClientRect();
      if (r !== cardShape && /^(rgb\(255, ?255, ?255\)|#fff(fff)?|white)$/i.test(r.getAttribute('fill') || '')
          && (b.left < k.left - 1 || b.right > k.right + 1)) {
        outsideCard++; details.outsideCard.push('a white rect region extends past the white participant box');
      }
    }
    const w = document.createTreeWalker(svg, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) {
      if (!n.data.trim() || n.parentElement.closest('style')) continue;
      const g = document.createRange(); g.selectNodeContents(n);
      const b = g.getBoundingClientRect();
      if (b.width < 1 || b.height < 1) continue;
      if (b.left < k.left - 1 || b.right > k.right + 1 || b.top < k.top - 1 || b.bottom > k.bottom + 1) {
        const t = short(n.data);
        if (!seen.has(t)) { seen.add(t); outsideCard++; details.outsideCard.push(`text "${t}" extends outside the white card`); }
      }
    }
  }
  return { w: Math.round(vb.width), h: Math.round(vb.height), neg, edges: polys.length, nodes: nodes.length,
           crossings: crossings.length, through, titleHits, nodeOverlap, labelOverlap, outsideCard, markerCover, sharpBends: bend, edgeLen, details };
}
"""


def blocks_of(path):
    text = path.read_text(encoding='utf-8')
    if path.suffix == '.mmd':
        return [(1, text)]
    out, lines, i = [], text.split('\n'), 0
    while i < len(lines):
        if re.match(r'^\s*```mermaid\s*$', lines[i]):
            j = i + 1
            while j < len(lines) and not re.match(r'^\s*```\s*$', lines[j]):
                j += 1
            out.append((i + 2, '\n'.join(lines[i + 1:j]) + '\n'))
            i = j
        i += 1
    return out


def dtype(src):
    body = re.sub(r'^---\n.*?\n---\n', '', src, flags=re.S)
    for line in body.splitlines():
        s = line.strip()
        if s and not s.startswith('%%'):
            return s.split()[0]
    return ''


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('files', nargs='+', type=Path)
    ap.add_argument('--out', type=Path, default=Path('mermaid-render-check'), help='folder for PNG screenshots')
    ap.add_argument('--version', default='12.3.0', help='Mermaid version to load (default: what GitHub reported, 12.3.0)')
    ap.add_argument('--no-dagre', action='store_true', help='skip the dagre copy')
    ap.add_argument('--json', action='store_true', help='print results as JSON lines')
    a = ap.parse_args(argv)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(f'Python Playwright is not installed for {sys.executable}. Run this with a Python that has it '
              '(~/.venv/bin/python in this repository; see mermaid-toolchain-setup), or use the render-check page '
              'instead: mermaid/tools/render-check.html', file=sys.stderr)
        return 2
    a.out.mkdir(parents=True, exist_ok=True)
    jobs = []
    for f in a.files:
        if not f.exists():
            print(f'{f}: no such file', file=sys.stderr)
            return 2
        for line, src in blocks_of(f):
            jobs.append((f, line, src))
    failed, results = False, []
    with sync_playwright() as p:
        exe = os.environ.get('BROWSER') or next((x for x in ('/opt/brave.com/brave/brave', '/usr/bin/chromium',
                                                              '/usr/bin/google-chrome') if Path(x).exists()), None)
        b = p.chromium.launch(executable_path=exe, args=['--no-sandbox']) if exe else p.chromium.launch()
        pg = b.new_page(viewport={'width': 2400, 'height': 1600})
        pg.set_content('<html><body style="margin:0"><div id="c" style="display:inline-block;padding:16px"></div></body></html>')
        local = Path(__file__).resolve().parent.parent / f'node_modules/mermaid-{a.version}/dist/mermaid.min.js'
        if local.exists():
            pg.add_script_tag(path=str(local))
        else:
            print(f'{local} not found; loading Mermaid {a.version} from jsDelivr', file=sys.stderr)
            pg.add_script_tag(url=f'https://cdn.jsdelivr.net/npm/mermaid@{a.version}/dist/mermaid.min.js')
        pg.evaluate("mermaid.initialize({startOnLoad:false})")
        # MMD-VER-03: an error in the browser console fails the block even when a picture appears.
        logged = []
        pg.on('console', lambda msg: logged.append(msg.text) if msg.type == 'error' else None)
        pg.on('pageerror', lambda err: logged.append(str(err)))
        for f, line, src in jobs:
            variants = [('as-written', src)]
            if not a.no_dagre and dtype(src).startswith(ELK_TYPES) and src.startswith('---'):
                variants.append(('dagre', with_layout(src, 'dagre')))
            for lay, s in variants:
                logged.clear()
                m = pg.evaluate(MEASURE, s)
                if 'error' not in m and logged:
                    m = {'error': 'console error: ' + logged[0]}
                r = {'file': str(f), 'line': line, 'layout': lay, 'mermaid': a.version}
                tag = f'{f.stem}-L{line}-{lay}'
                if 'error' in m:
                    r['status'] = 'FAILED'
                    r['error'] = ' '.join(m['error'].split())[:200]
                else:
                    r.update({k: m[k] for k in ('w', 'h', 'neg', 'crossings', 'through', 'titleHits', 'labelOverlap',
                                                'outsideCard', 'markerCover', 'details')})
                    problems = m['neg'] or m['crossings'] or m['through'] or m['titleHits']
                    r['status'] = 'CHECK' if problems else 'LOOK' if m['labelOverlap'] or m['outsideCard'] or m['markerCover'] else 'clean'
                    shots = []
                    for name, bg in (('light', '#ffffff'), ('dark', '#0d1117')):
                        pg.evaluate(f"document.body.style.background='{bg}'")
                        shot = a.out / f'{tag}-{name}.png'
                        pg.locator('#c').screenshot(path=str(shot))
                        shots.append(str(shot))
                    r['screenshots'] = shots
                if lay == 'as-written' and r['status'] in ('FAILED', 'CHECK'):
                    failed = True
                results.append(r)
                if a.json:
                    print(json.dumps(r))
                elif r['status'] == 'FAILED':
                    print(f"{f}:{line}: {lay}: FAILED {r['error']}")
                else:
                    detail = ', '.join(f'{r[k]} {n}' for k, n in (('neg', 'negative size'), ('crossings', 'crossings'),
                                       ('through', 'through nodes'), ('titleHits', 'through titles'),
                                       ('outsideCard', 'outside the card'), ('labelOverlap', 'label overlaps'),
                                       ('markerCover', 'markers covered'))
                                      if r[k]) or 'no layout problems'
                    print(f"{f}:{line}: {lay}: {r['status']} {r['w']}x{r['h']}, {detail}")
                    for k in ('crossings', 'through', 'titleHits', 'outsideCard', 'labelOverlap', 'markerCover'):
                        for x in r['details'][k]:
                            print(f'    {x}')
        b.close()
    bad = sum(r['status'] in ('FAILED', 'CHECK') for r in results if r['layout'] == 'as-written')
    look = sum(r['status'] == 'LOOK' for r in results)
    print(f'{len(jobs)} block(s) rendered with Mermaid {a.version}; {bad} as-written render(s) need attention'
          + (f', {look} render(s) marked LOOK to look at' if look else '')
          + f'; screenshots in {a.out}/', file=sys.stderr)
    kinds = {'flowchart': 'flowchart', 'graph': 'flowchart', 'stateDiagram': 'state', 'stateDiagram-v2': 'state',
             'classDiagram': 'class', 'erDiagram': 'er', 'sequenceDiagram': 'sequence'}
    tpls = sorted({kinds[dtype(src)] for _, _, src in jobs if dtype(src) in kinds})
    if tpls:
        print('Look at every screenshot, light and dark, against "Checks for this type" in '
              + ', '.join(f'mermaid/templates/{t}.md' for t in tpls) + ' (MMD-VER-04).', file=sys.stderr)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
