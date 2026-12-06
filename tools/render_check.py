#!/usr/bin/env python3
"""Render every Mermaid block in a file and check its layout (MMD-VER-01 to 04).

Usage:
  render_check.py [--out DIR] [--version 12.3.0] [--compare other|dagre|elk|none] FILE [FILE ...]

For each block, in a headless Chromium-based browser:
- renders it as written (the GitHub view: Mermaid 12.3.0 by default) and, for
  flowchart, state, class, and ER diagrams, a comparison copy under another
  engine. --compare other (the default) uses the engine the block does not
  declare: dagre for an ELK block (what a host without ELK draws), ELK for a
  dagre block. --compare dagre or elk forces one engine; none (or --no-dagre)
  skips the copy. Mermaid 11 is loaded without ELK, so with --version 11.x no
  ELK copy is made, and a block declaring ELK is drawn with dagre as written;
  only a state diagram, which fails there instead, gets a dagre copy;
- reports parse or render errors, errors logged to the browser console,
  negative sizes, edge crossings, edges through nodes, shallow clips of a node's
  corner, edges through group-title text, edge labels that overlap another
  label or a node, text or an edge label's background that extends outside the
  white card (one finding per label, MMD-STY-05), ER relationship labels that
  cover a cardinality marker, relationship markers drawn on the far side of
  their gap, pointing away from the node they belong to (MMD-LAYOUT-13), and
  self-loops collapsed to a stub (MMD-LAYOUT-14), naming the edges, nodes,
  labels, titles, and text involved;
- saves PNG screenshots on white and on #0d1117 (GitHub dark) to --out, named
  for the engine that drew them, for looking at (MMD-VER-04).

Prints one line per render, with one indented line per problem found, and a
summary. Status: FAILED (a parse or render error, or an error in the browser
console: MMD-VER-03), CHECK (a negative size, a crossing, an edge more than
3 px inside a node or through a title: MMD-VER-02), LOOK (label overlaps, text
outside the white card, a covered ER marker, a detached marker, a shallow clip
of 1 to 3 px, or a collapsed loop only: open the screenshot and fix or report
what you see; MMD-LAYOUT-12 counts label overlaps for a hub drawn without ELK,
--version 11.16.1), or clean. Clean means only that none of these were
measured: still look at the screenshots (MMD-VER-04). Exit status: 1 if a block
fails to render or the as-written render is CHECK, 2 on a usage error, else 0.
The comparison copy is reported but never fails the run. Each result line names
the render and its engine, for example "as-written (elk)" and
"compare (dagre)"; "default" means the block sets no layout and the version's
default engine drew it. With --json, "engine" and "declared_engine" are the
engine asked for and "effective_engine" the one that drew it.

Counts are heuristics: crossings within 14 px of an edge's own ends are not
counted, and node boxes are rectangles, so look at every flagged drawing. Two
edges that end at the same node within 10 px of each other and meet within
40 px of it are listed as a shared end, not counted as a crossing. An edge is
named by the nodes at its ends (and its edge ID, if it has one), read from the
source where it matches the drawing: class and ER edge IDs, flowchart edge IDs
and A id@--> B, and a state diagram's transitions in source order (edgeN is
the Nth), used only if every one ends at its named states. Otherwise the line
says "end names from geometry" and why, and each end is the nearest node,
preferring a state over a wrapper that merely contains the point. Mermaid 11
draws a self-relationship as three segments, each named
"X -- X (self-loop segment)". Labels are checked against leaf nodes only: a
label touching the border of a container (the card, a composite state) is not
counted. tools/tests/test_render.py tests these measures and the known results
in eval/expected.json.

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


def declared_layout(src):
    """The layout a block's front matter sets, or 'default'."""
    fm = re.match(r'---\n(.*?)\n---\n', src, re.S)
    m = fm and re.search(r'^\s*layout:\s*(\w+)', fm.group(1), re.M)
    return m.group(1) if m else 'default'


def with_layout(src, lay):
    fm = re.match(r'---\n(.*?)\n---\n', src, re.S)
    body = fm.group(1)
    if re.search(r'^\s*layout:', body, re.M):
        body = re.sub(r'^(\s*)layout:.*$', rf'\1layout: {lay}', body, count=1, flags=re.M)
    else:
        body = body.replace('config:\n', f'config:\n  layout: {lay}\n', 1)
    return f'---\n{body}\n---\n' + src[fm.end():]


MEASURE = r"""
async ([src, hints]) => {
  hints = hints || {};
  const c = document.getElementById('c');
  // hints.svg: a prepared drawing to measure instead of rendering (tools/tests/test_render.py).
  let o;
  if (hints.svg) o = { svg: hints.svg };
  else try { o = await mermaid.render('d' + Math.floor(Math.random() * 1e9), src); }
  catch (e) { c.innerHTML = ''; return { error: String(e.message || e).slice(0, 300) }; }
  c.innerHTML = o.svg;
  const svg = c.querySelector('svg');
  const vb = svg.viewBox.baseVal;
  svg.style.maxWidth = 'none'; svg.setAttribute('width', vb.width); svg.setAttribute('height', vb.height);
  // Thresholds below are in the drawing's own px; S converts them to screen px where a host (GitHub's
  // iframe) shows the SVG scaled. Element IDs carry the SVG's ID as a prefix (d123- here, diagram- on
  // GitHub), which unpre removes.
  const S = (svg.getBoundingClientRect().width / vb.width) || 1, px = n => n * S;
  const pre = svg.id ? svg.id + '-' : '', unpre = x => (pre && x.startsWith(pre)) ? x.slice(pre.length) : x.replace(/^d\d+-/, '');
  const neg = (o.svg.match(/\b(?:width|height)="-[\d.]+"/g) || []).length;
  // Edge paths for flowchart, state, class, ER.
  const paths = [...svg.querySelectorAll('path[data-id], path.transition, path.relation, path.relationshipLine, g.edgePaths path, path.flowchart-link')]
    .filter((p, i, a) => a.indexOf(p) === i && p.getTotalLength && p.getTotalLength() > 1)
    .filter(p => getComputedStyle(p).opacity !== '0' && !(p.getAttribute('style') || '').includes('opacity:0'));
  const toScreen = (p, pt) => { const m = p.getScreenCTM(); return { x: pt.x * m.a + pt.y * m.c + m.e, y: pt.x * m.b + pt.y * m.d + m.f }; };
  const polys = paths.map(p => { const L = p.getTotalLength(), n = Math.max(2, Math.ceil(L / 4)), pts = [];
    for (let i = 0; i <= n; i++) pts.push(toScreen(p, p.getPointAtLength(L * i / n))); return pts; });
  // A node's name is its ID in the source where Mermaid keeps it (d123-flowchart-NAME-0 gives NAME).
  const nodeName = g => g.getAttribute('data-id') || unpre(g.id).replace(/^(flowchart|state|classId|entity)-/, '').replace(/-\d+$/, '');
  const nodes = [...svg.querySelectorAll('g.node, g.statediagram-state, g.classGroup, g.er.entityBox')]
    .map(g => ({ id: nodeName(g), r: g.getBoundingClientRect() })).filter(n => n.r.width > 2 && n.r.height > 2);
  for (const n of nodes) n.pseudo = /_(start|end)$/.test(n.id) ? RegExp.$1 : null;
  const holds = (o, r) => o.left <= r.left && o.right >= r.right && o.top <= r.top && o.bottom >= r.bottom;
  for (const n of nodes) n.container = nodes.some(o => o !== n && holds(n.r, o.r));
  const label = n => n.pseudo ? '[*]' : n.id;
  const dist = (pt, r) => Math.hypot(Math.max(r.left - pt.x, 0, pt.x - r.right), Math.max(r.top - pt.y, 0, pt.y - r.bottom));
  const depth = (pt, r) => Math.min(pt.x - r.left, r.right - pt.x, pt.y - r.top, r.bottom - pt.y);
  // Edge ends (ENDS_JS, shared with diag/edge_ends.py). From the source where the drawing allows:
  // class and ER edge IDs name both ends, a flowchart edge ID or Mermaid's L_A_B_n does, and a state
  // diagram's edge0, edge1, ... follow its transitions in source order (hints from Python). A source
  // end counts only if the path's end lies within 20 px of that node; for a state diagram the order
  // is used only if every edge passes, else the whole diagram falls back to geometry. Geometry: the
  // nearest node within 20 px, skipping a container that merely holds the point (the card, a
  // composite) when a closer state's border is there.
  const geoEnd = pt => (nodes.map(n => ({ n, d: dist(pt, n.r), wrap: n.container && depth(pt, n.r) > px(3) }))
    .filter(x => x.d <= px(20)).sort((a, b) => (a.wrap - b.wrap) || (a.d - b.d) || (a.n.r.width * a.n.r.height - b.n.r.width * b.n.r.height))[0] || {}).n || null;
  const named = (name, pt) => {
    const kind = (name.match(/_(start|end)$/) || [])[1];
    return nodes.filter(n => kind ? n.pseudo === kind : n.id === name).map(n => [dist(pt, n.r), n]).filter(x => x[0] <= px(20))
      .sort((a, b) => a[0] - b[0])[0]?.[1] || null; };
  const ids = paths.map(p => unpre(p.getAttribute('data-id') || p.id || ''));
  const pair = id => {
    let m;
    if ((m = id.match(/^(.+?)-cyclic-special/))) return [m[1], m[1]];
    if ((m = id.match(/^id_entity-(.+?)-\d+_entity-(.+?)-\d+/))) return [m[1], m[2]];
    if (hints.named && hints.named[id]) return hints.named[id];
    for (const a of nodes) for (const pre of ['id_', 'L_', 'L-'])
      if (id.startsWith(pre + a.id + pre.slice(-1))) for (const b of nodes)
        if (new RegExp(`^${pre}${a.id}${pre.slice(-1)}${b.id}${pre.slice(-1)}\\d+$`).test(id)) return [a.id, b.id];
    return null; };
  const fit = (names, P) => { if (!names) return null;
    const a = named(names[0], P[0]), b = named(names[1], P[P.length - 1]);
    if (a && b) return [a, b];
    const a2 = named(names[0], P[P.length - 1]), b2 = named(names[1], P[0]);   // drawn target to source
    return a2 && b2 ? [b2, a2] : null; };
  const ends = polys.map(() => null);
  let attribution = polys.length ? 'source' : 'none', why = '';
  // State transitions: edgeN is the source's transition N, whatever order the paths are drawn in;
  // Mermaid 11 splits a self-transition into edgeN-cyclic-special-* segments, whose middle part
  // touches neither end, so those take the state by name.
  const stateIdx = paths.map((p, k) => p.classList.contains('transition') || /^edge\d+-cyclic-special/.test(ids[k]) ? k : -1).filter(k => k >= 0);
  if (stateIdx.length) {
    const T = hints.transitions || [], num = k => +((ids[k].match(/^edge(\d+)/) || [])[1] ?? -1);
    const seen = new Set(stateIdx.map(num));
    if (seen.size !== T.length || [...seen].some(n => !(n >= 0 && n < T.length)))
      why = `the source has ${T.length} transitions and the drawing ${seen.size}`;
    else {
      const fitted = stateIdx.map(k => { const t = T[num(k)];
        if (/-cyclic-special/.test(ids[k])) { const n = t[0] === t[1] && nodes.find(x => x.id === t[0]); return n ? [n, n] : null; }
        return fit(t, polys[k]); });
      if (fitted.every(Boolean)) stateIdx.forEach((k, i) => { ends[k] = fitted[i]; });
      else { const t = T[num(stateIdx[fitted.findIndex(x => !x)])];
        why = `transition ${t.join(' --> ')} is not drawn between those states`; }
    }
  }
  polys.forEach((P, k) => { if (ends[k] || stateIdx.includes(k)) return;
    const loop = ids[k].match(/^(.+?)-cyclic-special/), n = loop && nodes.find(x => x.id === loop[1]);
    ends[k] = n ? [n, n] : fit(pair(ids[k]), P); });
  const fromSource = ends.map(Boolean);
  polys.forEach((P, k) => { if (!ends[k]) { attribution = 'geometry'; const a = geoEnd(P[0]), b = geoEnd(P[P.length - 1]);
    ends[k] = [a || { id: '?', r: null }, b || { id: '?', r: null }]; } });
  if (attribution === 'geometry' && ends.some((e, k) => fit(pair(ids[k]), polys[k]))) attribution = 'mixed';
  if (attribution !== 'source' && !why) why = 'some edges carry no names in their IDs';
  const endOf = pt => { const g = geoEnd(pt); return g ? label(g) : '?'; };
  const edgeNames = polys.map((P, k) => { const id = ids[k], [a, b] = ends[k];
    if (/-cyclic-special/.test(id)) { const n = a.id !== '?' ? a.id : id.replace(/-cyclic-special.*/, ''); return `${n} -- ${n} (self-loop segment)`; }
    const s = `${label(a)} -- ${label(b)}`;
    return /^(L[-_]|edge\d|id\d|id_|$)/.test(id) ? s : `${s} (${id})`; });
  // Self-loops: an edge from a node back to itself, whole (Mermaid 11 splits one into three segments,
  // measured together). A loop too small to see is reported as collapsed.
  const loopGroups = new Map();
  polys.forEach((P, k) => { const [a, b] = ends[k]; if (a && a === b && a.id !== '?' && fromSource[k]) {
    const key = ids[k].replace(/-cyclic-special.*/, '') || k; (loopGroups.get(key) || loopGroups.set(key, []).get(key)).push(k); } });
  const selfLoops = [...loopGroups.values()].map(ks => { const pts = ks.flatMap(k => polys[k]);
    const xs = pts.map(q => q.x), ys = pts.map(q => q.y);
    return { edge: edgeNames[ks[0]], node: label(ends[ks[0]][0]), length: Math.round(ks.reduce((t, k) => t + paths[k].getTotalLength(), 0)),
             w: Math.round((Math.max(...xs) - Math.min(...xs)) / S), h: Math.round((Math.max(...ys) - Math.min(...ys)) / S) }; });
  const textOf = el => { const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), parts = []; let n;
    while ((n = w.nextNode())) if (n.data.trim()) parts.push(n.data.trim()); return parts.join(' '); };
  const short = t => { t = t.replace(/\s+/g, ' ').trim(); return t.length > 40 ? t.slice(0, 39) + '…' : t; };
  // Outermost edge-label elements only (a label's inner span matches too).
  const labelEls = [...svg.querySelectorAll('g.edgeLabel, .edgeLabel')];
  const outerLabels = labelEls.filter(e => !labelEls.some(o => o !== e && o.contains(e)));
  const labels = outerLabels.map(g => ({ el: g, r: g.getBoundingClientRect(), t: short(textOf(g)) })).filter(l => l.r.width > 2 && l.r.height > 2);
  const details = { crossings: [], sharedEnds: [], through: [], clips: [], titleHits: [], labelOverlap: [], outsideCard: [], markerCover: [], detached: [], collapsed: [] };
  // ELK draws a state self-transition in a top-to-bottom block as a 27 px stub, 11 x 5 (MMD-LAYOUT-14);
  // every visible loop measured was at least 46 px long and 32 px across.
  let collapsed = 0;
  for (const x of selfLoops) if (x.length < 40 || Math.max(x.w, x.h) < 20) {
    collapsed++; details.collapsed.push(`${x.edge} is drawn as a ${x.length} px stub (${x.w} x ${x.h}), not a visible loop`); }
  const o0 = svg.getBoundingClientRect(), at = h => `at (${Math.round((h.x - o0.left) / S)}, ${Math.round((h.y - o0.top) / S)})`;
  const near = (a, b, d) => Math.hypot(a.x - b.x, a.y - b.y) < d;
  const inter = (p1, p2, p3, p4) => { const d = (p2.x - p1.x) * (p4.y - p3.y) - (p2.y - p1.y) * (p4.x - p3.x);
    if (Math.abs(d) < 1e-9) return null; const t = ((p3.x - p1.x) * (p4.y - p3.y) - (p3.y - p1.y) * (p4.x - p3.x)) / d,
    u = ((p3.x - p1.x) * (p2.y - p1.y) - (p3.y - p1.y) * (p2.x - p1.x)) / d;
    return (t > 0 && t < 1 && u > 0 && u < 1) ? { x: p1.x + t * (p2.x - p1.x), y: p1.y + t * (p2.y - p1.y) } : null; };
  // Crossings: intersections away from both paths' endpoints. Two edges that end at the same node,
  // at points within 10 px of each other, and meet within 40 px of that node converge on a shared
  // end (two arrows into one end dot): reported apart and not counted. Two edges that reach the same
  // node at different points and cross on the way still cross.
  const crossings = [];
  const termAt = (P, n) => [P[0], P[P.length - 1]].filter(pt => n.r && dist(pt, n.r) <= px(20));
  for (let i = 0; i < polys.length; i++) for (let j = i + 1; j < polys.length; j++) {
    const A = polys[i], B = polys[j], ends4 = [A[0], A[A.length - 1], B[0], B[B.length - 1]], hits = [];
    for (let a = 0; a < A.length - 1; a++) for (let b = 0; b < B.length - 1; b++) {
      const h = inter(A[a], A[a + 1], B[b], B[b + 1]);
      if (h && !ends4.some(e => near(e, h, px(14))) && !hits.some(x => near(x, h, px(10)))) hits.push(h);
    }
    const shared = ends[i].filter(n => n.r && ends[j].includes(n));
    for (const h of hits) {
      const conv = shared.find(n => dist(h, n.r) <= px(40) && termAt(A, n).some(p => termAt(B, n).some(q => near(p, q, px(10)))));
      if (conv) details.sharedEnds.push(`${edgeNames[i]} and ${edgeNames[j]} meet at their shared end ${label(conv)} ${at(h)}`);
      else { crossings.push(h); details.crossings.push(`${edgeNames[i]} crosses ${edgeNames[j]} ${at(h)}`); }
    }
  }
  // Edges through a node that is not one of their ends: through (more than 3 px inside the box,
  // sampled every 4 px), or a shallow clip (an exact segment test finds the line 1 to 3 px inside a
  // leaf node's box, such as a corner cut). Less than 1 px is a border touch and not reported.
  const inside = (pt, r, pad) => pt.x > r.left + pad && pt.x < r.right - pad && pt.y > r.top + pad && pt.y < r.bottom - pad;
  const clipDepth = (P, r) => { let best = 0, where = null;
    for (let i = 0; i < P.length - 1; i++) { const p = P[i], q = P[i + 1];
      let t0 = 0, t1 = 1; const dx = q.x - p.x, dy = q.y - p.y;
      const ok = [[-dx, p.x - r.left], [dx, r.right - p.x], [-dy, p.y - r.top], [dy, r.bottom - p.y]].every(([pp, qq]) => {
        if (Math.abs(pp) < 1e-12) return qq >= 0; const t = qq / pp;
        if (pp < 0) { if (t > t1) return false; if (t > t0) t0 = t; } else { if (t < t0) return false; if (t < t1) t1 = t; } return true; });
      if (!ok || t1 <= t0) continue;
      for (let t = t0; t <= t1; t += Math.max((t1 - t0) / 20, 1e-3)) { const pt = { x: p.x + t * dx, y: p.y + t * dy }, d = depth(pt, r);
        if (d > best) { best = d; where = pt; } } }
    return [best, where]; };
  let through = 0, clips = 0;
  polys.forEach((P, k) => {
    const endNodes = nodes.filter(n => inside(P[0], n.r, -px(6)) || inside(P[P.length - 1], n.r, -px(6)) || ends[k].includes(n));
    for (const n of nodes) { if (endNodes.includes(n)) continue;
      if (P.some(pt => inside(pt, n.r, px(3)))) { through++; details.through.push(`${edgeNames[k]} runs through node ${label(n)}`); continue; }
      if (n.container) continue;
      const [d, w] = clipDepth(P, n.r);
      if (d >= px(1)) { clips++; details.clips.push(`${edgeNames[k]} clips node ${label(n)} by ${(d / S).toFixed(1)} px ${at(w)}`); } }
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
  const leaves = nodes.filter(n => !n.container);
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
  // Relationship markers drawn on the far side of their gap. An edge with a marker stops short of its
  // node and the marker fills the gap; when the line instead heads back toward that node, the marker
  // points away from it and the edge looks unattached (a class self-loop under ELK, outside review 02).
  // The node is the edge's own end (see ENDS above). markerEnds lists every marker end for
  // diag/edge_ends.py.
  let detached = 0;
  const markerEnds = [];
  paths.forEach((p, k) => {
    const L = p.getTotalLength();
    for (const [attr, d, d2, idx] of [['marker-start', 0, Math.min(4, L), 0], ['marker-end', L, Math.max(L - 4, 0), 1]]) {
      const ref = (p.getAttribute(attr) || '').match(/url\(#([^)]+)\)/);
      if (!ref || !svg.querySelector(`marker[id="${ref[1]}"]`)) continue;
      const a = toScreen(p, p.getPointAtLength(d)), b = toScreen(p, p.getPointAtLength(d2));
      const n = ends[k][idx];
      if (!n || !n.r) { markerEnds.push({ edge: edgeNames[k], id: ids[k], attr, node: '?', gap: null, cos: null }); continue; }
      const gap = dist(a, n.r);
      const cx = (n.r.left + n.r.right) / 2, cy = (n.r.top + n.r.bottom) / 2;
      const tx = b.x - a.x, ty = b.y - a.y, ox = a.x - cx, oy = a.y - cy;
      const cos = (tx * ox + ty * oy) / (Math.hypot(tx, ty) * Math.hypot(ox, oy) || 1);
      markerEnds.push({ edge: edgeNames[k], id: ids[k], attr, node: label(n), gap, cos });
      if (gap >= px(3) && cos < 0) {
        detached++; details.detached.push(`the marker at the ${label(n)} end of ${edgeNames[k]} points away from ${label(n)}`); }
    }
  });
  // Text outside the white card (MMD-STY-05). The card is the shape of the SG_CARD group (flowchart,
  // state, class, ER) or the largest white rect (the sequence box); none found means no check.
  const area = e => { const r = e.getBoundingClientRect(); return r.width * r.height; };
  const cardGroup = [...svg.querySelectorAll('[id*="SG_CARD"]')].sort((a, b) => area(b) - area(a))[0];
  const cardShape = cardGroup ? cardGroup.querySelector('rect, path, polygon')
    : [...svg.querySelectorAll('rect.rect')].filter(r => /^(rgb\(255, ?255, ?255\)|#fff(fff)?|white)$/i.test(r.getAttribute('fill') || ''))
        .sort((a, b) => area(b) - area(a))[0];
  let outsideCard = 0;
  if (cardShape) {
    const k = cardShape.getBoundingClientRect();
    // A sequence diagram's white message region wider than its participant box leaves a dark notch.
    if (!cardGroup) for (const r of svg.querySelectorAll('rect.rect')) {
      const b = r.getBoundingClientRect();
      if (r !== cardShape && /^(rgb\(255, ?255, ?255\)|#fff(fff)?|white)$/i.test(r.getAttribute('fill') || '')
          && (b.left < k.left - 1 || b.right > k.right + 1)) {
        outsideCard++; details.outsideCard.push('a white rect region extends past the white participant box');
      }
    }
    // One finding per label (or other text element): its text, its background, or both.
    const out = new Map(), past = b => b.left < k.left - 1 || b.right > k.right + 1 || b.top < k.top - 1 || b.bottom > k.bottom + 1;
    const w = document.createTreeWalker(svg, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) {
      if (!n.data.trim() || n.parentElement.closest('style')) continue;
      const g = document.createRange(); g.selectNodeContents(n);
      const b = g.getBoundingClientRect();
      if (b.width < 1 || b.height < 1 || !past(b)) continue;
      const lab = labels.find(l => l.el.contains(n));
      const key = lab ? lab.el : (n.parentElement.closest('g.node, g.statediagram-state, g.classGroup, g.cluster, text') || n.parentElement);
      const e = out.get(key) || { t: lab ? lab.t : short(textOf(key)), kind: lab ? 'label' : 'text', text: false, bg: false };
      e.text = true; out.set(key, e);
    }
    // An edge label's background can extend past the card while its text stays inside (outside review 02).
    for (const l of labels) if (past(l.r)) { const e = out.get(l.el) || { t: l.t, kind: 'label', text: false, bg: false }; e.bg = true; out.set(l.el, e); }
    for (const e of out.values()) {
      outsideCard++;
      const what = e.text && e.bg ? 'its text and background extend' : e.text ? 'its text extends' : 'its background extends';
      details.outsideCard.push(`${e.kind} "${e.t}": ${what} outside the white card`);
    }
  }
  return { w: Math.round(vb.width), h: Math.round(vb.height), neg, edges: polys.length, nodes: nodes.length,
           crossings: crossings.length, sharedEnds: details.sharedEnds.length, through, clips, titleHits, nodeOverlap, labelOverlap, outsideCard,
           markerCover, detached, collapsed, sharpBends: bend, edgeLen, attribution, attributionWhy: why, markerEnds, selfLoops, details };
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


STATE_TRANSITION = re.compile(r'^\s*(\[\*\]|[\w.]+)\s*-->\s*(\[\*\]|[\w.]+)')
NAMED_EDGE = re.compile(r'(\w+)\s+(\w+)@[<ox]?[-=.]+[>ox]?(?:\|[^|]*\|)?\s+(\w+)')


def source_hints(src):
    """What the source says about each edge's ends, for the measure's end names: a state diagram's
    transitions in source order (Mermaid numbers them edge0, edge1, ... in that order; the measure
    checks the drawing agrees before using them), with [*] as the start or end pseudostate of the
    state block it is in, and a flowchart's named edges (A id@--> B)."""
    body = src.split('\n---', 1)[1] if src.startswith('---') else src
    trans, named, stack = [], {}, ['root']
    for raw in body.splitlines():
        line = raw.split('%%', 1)[0].strip()
        if not line:
            continue
        m = re.match(r'state\s+(?:"[^"]*"\s+as\s+)?([\w.]+)\s*\{', line)
        if m:
            stack.append(m.group(1))
            continue
        if line.startswith('}'):
            if len(stack) > 1:
                stack.pop()
            continue
        m = STATE_TRANSITION.match(line)
        if m and dtype(src).startswith('stateDiagram'):
            a, b = m.groups()
            trans.append([stack[-1] + '_start' if a == '[*]' else a, stack[-1] + '_end' if b == '[*]' else b])
        for m in NAMED_EDGE.finditer(line):
            named[m.group(2)] = [m.group(1), m.group(3)]
    return {'transitions': trans, 'named': named}


def dtype(src):
    body = re.sub(r'^---\n.*?\n---\n', '', src, flags=re.S)
    for line in body.splitlines():
        s = line.strip()
        if s and not s.startswith('%%'):
            return s.split()[0]
    return ''


def open_page(p, version):
    """A browser and a page with Mermaid VERSION loaded (local copy first), for MEASURE."""
    exe = os.environ.get('BROWSER') or next((x for x in ('/opt/brave.com/brave/brave', '/usr/bin/chromium',
                                                          '/usr/bin/google-chrome') if Path(x).exists()), None)
    b = p.chromium.launch(executable_path=exe, args=['--no-sandbox']) if exe else p.chromium.launch()
    pg = b.new_page(viewport={'width': 2400, 'height': 1600})
    pg.set_content('<html><body style="margin:0"><div id="c" style="display:inline-block;padding:16px"></div></body></html>')
    local = Path(__file__).resolve().parent.parent / f'node_modules/mermaid-{version}/dist/mermaid.min.js'
    if local.exists():
        pg.add_script_tag(path=str(local))
    else:
        print(f'{local} not found; loading Mermaid {version} from jsDelivr', file=sys.stderr)
        pg.add_script_tag(url=f'https://cdn.jsdelivr.net/npm/mermaid@{version}/dist/mermaid.min.js')
    pg.evaluate("mermaid.initialize({startOnLoad:false})")
    return b, pg


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('files', nargs='+', type=Path)
    ap.add_argument('--out', type=Path, default=Path('mermaid-render-check'), help='folder for PNG screenshots')
    ap.add_argument('--version', default='12.3.0', help='Mermaid version to load (default: what GitHub reported, 12.3.0)')
    ap.add_argument('--compare', choices=('other', 'dagre', 'elk', 'none'), default='other',
                    help='engine for the comparison copy: other (the one the block does not declare; default), '
                         'dagre, elk, or none')
    ap.add_argument('--no-dagre', action='store_true', help='same as --compare none (kept for older commands)')
    ap.add_argument('--json', action='store_true', help='print results as JSON lines')
    a = ap.parse_args(argv)
    if a.no_dagre:
        a.compare = 'none'
    elk_loaded = int(a.version.split('.')[0]) >= 12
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
        b, pg = open_page(p, a.version)
        # MMD-VER-03: an error in the browser console fails the block even when a picture appears.
        logged = []
        pg.on('console', lambda msg: logged.append(msg.text) if msg.type == 'error' else None)
        pg.on('pageerror', lambda err: logged.append(str(err)))
        for f, line, src in jobs:
            declared = declared_layout(src)
            variants = [('as-written', declared, src)]
            if a.compare != 'none' and dtype(src).startswith(ELK_TYPES) and src.startswith('---'):
                eng = a.compare if a.compare != 'other' else ('elk' if declared == 'dagre' else 'dagre')
                # Without ELK (Mermaid 11) an ELK block already draws with dagre, so a dagre copy repeats
                # it, except for a state diagram, which fails there instead (MMD-LAYOUT-04).
                repeat = not elk_loaded and eng == 'dagre' and declared != 'dagre' and not dtype(src).startswith('stateDiagram')
                if (eng != 'elk' or elk_loaded) and not repeat:
                    variants.append(('compare', eng, with_layout(src, eng)))
            for lay, eng, s in variants:
                shown = f'{eng}, no ELK loaded' if eng == 'elk' and not elk_loaded else eng
                logged.clear()
                m = pg.evaluate(MEASURE, [s, source_hints(s)])
                if 'error' not in m and logged:
                    m = {'error': 'console error: ' + logged[0]}
                # engine: the layout the block asks for (kept for older callers); effective_engine: the
                # one that drew it (Mermaid 11 has no ELK and draws an ELK block with dagre).
                drawn = 'dagre' if eng == 'elk' and not elk_loaded else eng
                r = {'file': str(f), 'line': line, 'layout': lay, 'engine': eng, 'declared_engine': eng,
                     'effective_engine': drawn, 'mermaid': a.version}
                tag = f'{f.stem}-L{line}-{lay}-{drawn}'
                if 'error' in m:
                    r['status'] = 'FAILED'
                    r['error'] = ' '.join(m['error'].split())[:200]
                else:
                    r.update({k: m[k] for k in ('w', 'h', 'neg', 'crossings', 'sharedEnds', 'through', 'clips', 'titleHits',
                                                'labelOverlap', 'outsideCard', 'markerCover', 'detached', 'collapsed', 'attribution', 'attributionWhy',
                                                'details')})
                    problems = m['neg'] or m['crossings'] or m['through'] or m['titleHits']
                    r['status'] = 'CHECK' if problems else 'LOOK' if (m['labelOverlap'] or m['outsideCard'] or m['markerCover']
                                                                    or m['detached'] or m['clips'] or m['collapsed']) else 'clean'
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
                    print(f"{f}:{line}: {lay} ({shown}): FAILED {r['error']}")
                else:
                    detail = ', '.join(f'{r[k]} {n}' for k, n in (('neg', 'negative size'), ('crossings', 'crossings'),
                                       ('through', 'through nodes'), ('clips', 'shallow clips'), ('titleHits', 'through titles'),
                                       ('outsideCard', 'outside the card'), ('labelOverlap', 'label overlaps'),
                                       ('markerCover', 'markers covered'), ('detached', 'markers detached'),
                                       ('collapsed', 'loops collapsed'))
                                      if r[k]) or 'no layout problems'
                    if r['sharedEnds']:
                        detail += f", {r['sharedEnds']} shared ends (not counted)"
                    if r['attribution'] in ('geometry', 'mixed') and dtype(s).startswith(ELK_TYPES):
                        detail += f"; end names from {r['attribution']}: {r['attributionWhy']}"
                    print(f"{f}:{line}: {lay} ({shown}): {r['status']} {r['w']}x{r['h']}, {detail}")
                    for k in ('crossings', 'sharedEnds', 'through', 'clips', 'titleHits', 'outsideCard', 'labelOverlap',
                              'markerCover', 'detached', 'collapsed'):
                        for x in r['details'][k]:
                            print(f'    {x}')
        b.close()
    bad = sum(r['status'] in ('FAILED', 'CHECK') for r in results if r['layout'] == 'as-written')
    look = sum(r['status'] == 'LOOK' for r in results)
    print(f'{len(jobs)} block(s) rendered with Mermaid {a.version}; {bad} as-written render(s) need attention'
          + (f', {look} render(s) marked LOOK to look at' if look else '')
          + f'; screenshots in {a.out}/', file=sys.stderr)
    if a.compare in ('other', 'elk') and not elk_loaded:
        print(f'Mermaid {a.version} is loaded without ELK: no ELK copies were made.', file=sys.stderr)
    kinds = {'flowchart': 'flowchart', 'graph': 'flowchart', 'stateDiagram': 'state', 'stateDiagram-v2': 'state',
             'classDiagram': 'class', 'erDiagram': 'er', 'sequenceDiagram': 'sequence'}
    tpls = sorted({kinds[dtype(src)] for _, _, src in jobs if dtype(src) in kinds})
    if tpls:
        print('Look at every screenshot, light and dark, against "Checks for this type" in '
              + ', '.join(f'mermaid/templates/{t}.md' for t in tpls) + ' (MMD-VER-04).', file=sys.stderr)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
