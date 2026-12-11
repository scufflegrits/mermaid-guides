"""Render every mermaid block in the evaluation files under several renderers,
screenshot each on white and on #0d1117, and measure layout quality.

Usage: python evaluate.py OUT_DIR file.md [...]
Renderers: Mermaid 12.2.0 (local) with layout forced to elk and to dagre;
Mermaid 12.3.0 as written (approximates GitHub, Dec. 2026); and Mermaid 11.16.1
with no ELK loader, as written (a host that falls back to dagre, as GitHub did
in Aug. 2026).
All three load from node_modules (12.3.0 and 11.16.1 are the npm aliases
mermaid-12.3.0 and mermaid-11.16.1 in package.json; run npm ci at the repository root), so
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
    print(f'evaluate.py: {f} not found (run npm ci at the repository root); loading Mermaid {version} from jsDelivr',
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

# The render check's own measure, so the matrix counts what render_check.py reports
# (shared ends, end names from the source, clips, collapsed loops).
sys.path.insert(0, str(HERE.parent))
from render_check import MEASURE, source_hints  # noqa: E402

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
                        m = pg.evaluate(MEASURE, [src, source_hints(src)])
                        for k in ('markerEnds', 'selfLoops'):
                            m.pop(k, None)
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
