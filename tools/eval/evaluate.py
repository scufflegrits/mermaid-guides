"""Render every mermaid block in the evaluation files under several renderers,
screenshot each on white and on #0d1117, and measure layout quality.

Usage: python evaluate.py OUT_DIR file.md [...]
Renderers: Mermaid 12.2.0 (local) with layout forced to elk and to dagre;
Mermaid 12.3.0 as written (approximates GitHub, Dec. 2026); and Mermaid 11.16.1
with no ELK loader, as written (a host that falls back to dagre, as GitHub did
in Aug. 2026).
All three load from mermaid/node_modules (12.3.0 and 11.16.1 are the npm aliases
mermaid-12.3.0 and mermaid-11.16.1 in package.json; run npm ci in mermaid/), so
no network is needed. A version that is not installed loads from jsDelivr.
Needs Python Playwright and a Chromium-based browser (BROWSER env var).
"""
import json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
NODE_MODULES = HERE.parent.parent / 'node_modules'
LOCAL = NODE_MODULES / 'mermaid/dist/mermaid.min.js'


def pinned(version):
    """Script source for a pinned Mermaid: the local npm alias, else jsDelivr."""
    f = NODE_MODULES / f'mermaid-{version}/dist/mermaid.min.js'
    if f.exists():
        return {'path': str(f)}
    print(f'evaluate.py: {f} not found (run npm ci in mermaid/); loading Mermaid {version} from jsDelivr',
          file=sys.stderr)
    return {'url': f'https://cdn.jsdelivr.net/npm/mermaid@{version}/dist/mermaid.min.js'}

BROWSER = os.environ.get('BROWSER', '/opt/brave.com/brave/brave')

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
  const nodes = [...svg.querySelectorAll('g.node, g.statediagram-state, g.classGroup, g.er.entityBox')]
    .map(g => ({ id: g.id, r: g.getBoundingClientRect() })).filter(n => n.r.width > 2 && n.r.height > 2);
  // Outermost edge-label elements only (a label's inner span matches too).
  const labelEls = [...svg.querySelectorAll('g.edgeLabel, .edgeLabel')];
  const labels = labelEls.filter(e => !labelEls.some(o => o !== e && o.contains(e)))
    .map(g => g.getBoundingClientRect()).filter(r => r.width > 2 && r.height > 2);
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
  }
  // Edges passing through a node that is not one of their endpoints.
  const inside = (pt, r, pad) => pt.x > r.left + pad && pt.x < r.right - pad && pt.y > r.top + pad && pt.y < r.bottom - pad;
  let through = 0;
  for (const P of polys) {
    const endNodes = nodes.filter(n => inside(P[0], n.r, -6) || inside(P[P.length - 1], n.r, -6));
    const hit = nodes.filter(n => !endNodes.includes(n) && P.some(pt => inside(pt, n.r, 3)));
    through += hit.length;
  }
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
    .map(textBox).filter(Boolean);
  let titleHits = 0;
  for (const P of polys) for (const r of titles) if (P.some(pt => inside(pt, r, 0))) titleHits++;
  const ov = (a, b) => a.left < b.right - 2 && b.left < a.right - 2 && a.top < b.bottom - 2 && b.top < a.bottom - 2;
  let nodeOverlap = 0, labelOverlap = 0;
  for (let i = 0; i < nodes.length; i++) for (let j = i + 1; j < nodes.length; j++)
    if (ov(nodes[i].r, nodes[j].r) && !(nodes[i].r.left <= nodes[j].r.left && nodes[i].r.right >= nodes[j].r.right && nodes[i].r.top <= nodes[j].r.top && nodes[i].r.bottom >= nodes[j].r.bottom) && !(nodes[j].r.left <= nodes[i].r.left && nodes[j].r.right >= nodes[i].r.right && nodes[j].r.top <= nodes[i].r.top && nodes[j].r.bottom >= nodes[i].r.bottom)) nodeOverlap++;
  // Labels are checked against leaf nodes only: a box that holds another node (the card, a composite
  // state, a concurrency region) is a container, and a label touching its border is not an overlap.
  const holds = (o, r) => o.left <= r.left && o.right >= r.right && o.top <= r.top && o.bottom >= r.bottom;
  const leaves = nodes.filter(n => !nodes.some(o => o !== n && holds(n.r, o.r)));
  for (let i = 0; i < labels.length; i++) {
    for (let j = i + 1; j < labels.length; j++) if (ov(labels[i], labels[j])) labelOverlap++;
    for (const n of leaves) if (ov(labels[i], n.r)) labelOverlap++;
  }
  const bend = polys.reduce((s, P) => { let k = 0; for (let i = 1; i < P.length - 1; i++) {
    const a = Math.atan2(P[i].y - P[i - 1].y, P[i].x - P[i - 1].x), b = Math.atan2(P[i + 1].y - P[i].y, P[i + 1].x - P[i].x);
    let d = Math.abs(a - b); if (d > Math.PI) d = 2 * Math.PI - d; if (d > 0.5) k++; } return s + k; }, 0);
  const edgeLen = Math.round(polys.reduce((s, P) => s + P.slice(1).reduce((t, p, i) => t + Math.hypot(p.x - P[i].x, p.y - P[i].y), 0), 0));
  return { w: Math.round(vb.width), h: Math.round(vb.height), neg, edges: polys.length, nodes: nodes.length,
           crossings: crossings.length, through, titleHits, nodeOverlap, labelOverlap, sharpBends: bend, edgeLen };
}
"""

def main():
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    files = [Path(f) for f in sys.argv[2:]]
    results = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=BROWSER, args=['--no-sandbox'])
        for rname, script, layouts in (('m12', {'path': str(LOCAL)}, ('elk', 'dagre')),
                                       ('m12-github', pinned('12.3.0'), ('as-written',)),
                                       ('m11-noelk', pinned('11.16.1'), ('as-written',))):
            pg = b.new_page(viewport={'width': 2400, 'height': 1600})
            pg.set_content('<html><body style="margin:0"><div id="c" style="display:inline-block;padding:16px"></div></body></html>')
            pg.add_script_tag(**script)
            pg.evaluate("mermaid.initialize({startOnLoad:false})")
            ver = pg.evaluate("(typeof mermaid.version === 'function' ? mermaid.version() : mermaid.version) || ''") if False else ''
            info = pg.evaluate("""async () => { try { const o = await mermaid.render('v1', 'info'); return (o.svg.match(/v\\d+\\.\\d+\\.\\d+/)||[''])[0]; } catch(e) { return 'unknown'; } }""")
            for f in files:
                blocks = re.findall(r'^```mermaid\n(.*?)^```', f.read_text(encoding='utf-8'), re.S | re.M)
                for i, blk in enumerate(blocks, 1):
                    for lay in layouts:
                        src = blk if lay == 'as-written' else with_layout(blk, lay)
                        m = pg.evaluate(MEASURE, src)
                        tag = f'{f.stem}-b{i}-{rname}-{lay}'
                        m.update(file=f.name, block=i, renderer=f'{rname} {info}', layout=lay)
                        if 'error' not in m:
                            for name, bg in (('light', '#ffffff'), ('dark', '#0d1117')):
                                pg.evaluate(f"document.body.style.background='{bg}'")
                                pg.locator('#c').screenshot(path=str(out / f'{tag}-{name}.png'))
                        results.append(m)
                        print(json.dumps(m))
            pg.close()
        b.close()
    (out / 'metrics.json').write_text(json.dumps(results, indent=1))

main()
