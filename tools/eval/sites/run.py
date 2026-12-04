"""Paste test diagrams into public online editors and measure each site's drawing.

Usage: python run.py OUT_DIR [--sites viewer,drawing] FILE [FILE ...]
Paste only fictitious test diagrams: the sites are third-party services.
"""
import sys, json, re, hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
import drive
HERE = Path(__file__).resolve().parent
ev = (HERE.parent / 'evaluate.py').read_text()
M = re.search(r'MEASURE = r"""(.*?)"""', ev, re.S).group(1)
body = M[M.index('const vb = svg.viewBox.baseVal;'):]
body = '\n'.join(l for l in body.split('\n') if 'svg.style.maxWidth' not in l).replace('(o.svg.match', '(svg.outerHTML.match')
MEAS = "async () => { const svg = document.querySelector('svg[data-picked]');\n" + body
args = sys.argv[2:]
sites = list(drive.SITES)
if args[:1] == ['--sites']:
    sites, args = args[1].split(','), args[2:]
files = [Path(a) for a in args]
if not files:
    sys.exit('usage: run.py OUT_DIR [--sites viewer,drawing] FILE [FILE ...]')
jobs = []
for f in files:
    for i, blk in enumerate(re.findall(r'^```mermaid\n(.*?)^```', f.read_text(), re.S | re.M), 1):
        jobs.append((f.stem[:40], i, blk))
PICK = drive.find_svg_js()
out = Path(sys.argv[1]); out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/brave.com/brave/brave', args=['--no-sandbox'])
    shot = b.new_page(viewport={'width': 2400, 'height': 1600})
    for name in sites:
        pg, leaks = drive.open_site(b, name)
        def setsrc(src):
            drive.set_src(pg, src)
        setsrc('info'); v = pg.evaluate("() => (document.querySelector('svg[aria-roledescription=info]')?.textContent.match(/v\\d+\\.\\d+\\.\\d+/)||['?'])[0]")
        print(name, 'mermaid', v, flush=True)
        for stem, i, blk in jobs:
            src = re.sub(r'^(---\n.*?\n---\n)', lambda m: m.group(1) + f'%% {drive.MARK}\n', blk, count=1, flags=re.S) if blk.startswith('---') else f'%% {drive.MARK}\n' + blk
            pg.evaluate("() => document.querySelectorAll('[data-picked]').forEach(e => e.removeAttribute('data-picked'))")
            setsrc(src)
            info = pg.evaluate(PICK)
            r = {'site': name, 'ver': v, 'file': stem, 'block': i}
            if not info: r['error'] = 'no svg'
            elif info['role'] == 'error' or pg.evaluate("() => /Syntax error in text/.test(document.querySelector('svg[data-picked]').textContent)"): r['error'] = 'mermaid error: Syntax error in text'
            else:
                try:
                    r.update(pg.evaluate(MEAS)); r['role'] = info['role']
                    if name == 'viewer': r['sizeNote'] = 'fixed canvas; w and h are not the diagram size'
                except Exception as e: r['error'] = 'measure: ' + str(e)[:150]
                html = pg.evaluate("() => document.querySelector('svg[data-picked]').outerHTML")
                shot.set_content('<html><body style="margin:0"><div id="c" style="display:inline-block;padding:16px"></div></body></html>')
                shot.evaluate("h => { const c = document.getElementById('c'); c.innerHTML = h; const s = c.querySelector('svg'); const vb = s.viewBox.baseVal; s.removeAttribute('style'); if (vb && vb.width) { s.setAttribute('width', vb.width); s.setAttribute('height', vb.height); } }", html)
                for bgn, bg in (('light', '#ffffff'), ('dark', '#0d1117')):
                    shot.evaluate(f"document.body.style.background='{bg}'")
                    shot.locator('#c').screenshot(path=str(out / f'{name}-{stem}-b{i}-{bgn}.png'))
            print(json.dumps(r), flush=True)
        print(name, 'LEAKS', leaks, flush=True)
        pg.close()
    b.close()
