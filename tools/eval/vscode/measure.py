"""Measure the SVGs that preview.py saved from VS Code's Markdown preview.

Usage: python measure.py PROFILE_DIR VERSION [CHECK_MD] > metrics.jsonl
The test document (see preview.py) holds an info block, then one block per
"## <file stem> <layout>" heading. Without CHECK_MD, the r1.1.4 order is used:
each test as written (layout: elk) and forced to dagre.
"""
import sys, glob, re, json
from pathlib import Path
from playwright.sync_api import sync_playwright

ev = (Path(__file__).resolve().parent.parent / 'evaluate.py').read_text()
M = re.search(r'MEASURE = r"""(.*?)"""', ev, re.S).group(1)
body = M[M.index('const vb = svg.viewBox.baseVal;'):].replace('(o.svg.match', '(svg.outerHTML.match')
MEAS = "async () => { const svg = document.querySelector('svg');\n" + body
TESTS = ['01-three-site-network', '03-service-lifecycle-state', '05-inventory-er', '06-backup-class', '07-proxmox-backup']
names = [None] + [(t, lay) for t in TESTS for lay in ('as-written', 'dagre')]
if len(sys.argv) > 3:
    names = [None] + [tuple(h.split()[:2]) for h in re.findall(r'^## (.+)$', Path(sys.argv[3]).read_text(), re.M)]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/brave.com/brave/brave', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 2400, 'height': 2000})
    for i, f in enumerate(sorted(glob.glob(sys.argv[1] + '/svg-*.svg'))):
        if not names[i]:
            continue
        pg.set_content('<div id=c style="display:inline-block">' + open(f).read() + '</div>')
        r = {'site': 'vscode', 'ver': sys.argv[2], 'file': names[i][0], 'block': 1, 'layout': names[i][1]}
        r.update(pg.evaluate(MEAS))
        print(json.dumps(r))
    b.close()
