"""Measure GitHub's own Mermaid renders on a secret gist.

Usage: python run_gist.py GIST_URL OUT_DIR [SITE] > OUT_DIR/metrics.jsonl

SITE labels the records: github (default) for diagrams as written, github-elk
for a gist whose copies were switched to layout: elk.

The gist holds one file per test, named as in this folder (00-info.md first,
holding an `info` block), each containing only that test's mermaid blocks.
GitHub draws each block in a viewscreen.githubusercontent.com iframe; this
measures the SVG inside each iframe with render_check.py's MEASURE, and screenshots
it in GitHub's light and dark color modes. Gist files are shown sorted by name.
"""
import sys, json, re
from pathlib import Path
from playwright.sync_api import sync_playwright

TOOLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from render_check import MEASURE as M, blocks_of, source_hints  # noqa: E402  (the render check's measure)
body = M[M.index('const vb = svg.viewBox.baseVal;'):].replace('(o.svg.match', '(svg.outerHTML.match')
MEAS = "async (hints) => { hints = hints || {}; const svg = document.querySelector('svg[aria-roledescription]');\n" + body


def local_hints(stem, block=1):
    """Source hints for a measured block, from the repository file with this stem (a test, a
    variant, or template-<type> for a template); {} if none is found."""
    root = Path(__file__).resolve().parents[3]
    name = stem[len('template-'):] if stem.startswith('template-') else stem
    for d in ('eval/tests', 'eval/tests/variants', 'templates'):
        f = root / d / f'{name}.md'
        if f.exists():
            blocks = blocks_of(f)
            return source_hints(blocks[block - 1][1]) if 0 < block <= len(blocks) else {}
    return {}

if len(sys.argv) < 3:
    sys.exit('usage: run_gist.py GIST_URL OUT_DIR [SITE]')
url, out = sys.argv[1], Path(sys.argv[2])
site = sys.argv[3] if len(sys.argv) > 3 else 'github'
out.mkdir(parents=True, exist_ok=True)

def load(b, scheme):
    pg = b.new_page(viewport={'width': 1400, 'height': 2600}, color_scheme=scheme)
    pg.goto(url, wait_until='load', timeout=90000)
    for _ in range(40):
        pg.mouse.wheel(0, 1500); pg.wait_for_timeout(400)
    pg.wait_for_timeout(15000)
    # Files in page order, then each file's mermaid iframes.
    names = pg.evaluate("() => [...document.querySelectorAll('.file')].map(f => [f.querySelector('.file-info a, .file-header strong, .gist-blob-name')?.textContent.trim(), f.querySelectorAll('iframe').length])")
    print(scheme, names, file=sys.stderr)
    return pg, names

ver = '?'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/brave.com/brave/brave', args=['--no-sandbox'])
    for scheme in ('light', 'dark'):
        pg, names = load(b, scheme)
        frames = pg.locator('iframe[src*="viewscreen.githubusercontent.com"]')
        k = 0
        for name, n in names:
            stem = Path(name).stem
            for i in range(1, n + 1):
                el = frames.nth(k); k += 1
                el.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
                el.screenshot(path=str(out / f'{site}-{stem}-b{i}-{scheme}.png'))
                if scheme == 'dark':
                    continue
                fr = el.element_handle().content_frame()
                role = fr.evaluate("() => document.querySelector('svg[aria-roledescription]')?.getAttribute('aria-roledescription') || null")
                text = fr.evaluate("() => document.body.innerText.slice(0, 300)")
                if role == 'info':
                    ver = (re.search(r'v\d+\.\d+\.\d+', fr.evaluate("() => document.querySelector('svg').textContent")) or ['?'])[0]
                    print('github mermaid', ver, flush=True)
                    continue
                r = {'site': site, 'ver': ver, 'file': stem, 'block': i}
                if not role or role == 'error' or 'Syntax error' in text:
                    r['error'] = 'render failed: ' + text[-150:]
                else:
                    try:
                        r.update(fr.evaluate(MEAS, local_hints(stem, i))); r['role'] = role
                    except Exception as e:
                        r['error'] = 'measure: ' + str(e)[:150]
                print(json.dumps(r), flush=True)
        print('github', scheme, 'files', len(names), 'frames', k, file=sys.stderr, flush=True)
        pg.close()
    b.close()
