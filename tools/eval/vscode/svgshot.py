"""Screenshot each saved preview SVG on VS Code's dark editor color."""
import sys, glob
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/brave.com/brave/brave', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1600, 'height': 1600})
    for f in sorted(glob.glob(sys.argv[1] + '/svg-*.svg')):
        pg.set_content('<body style="margin:0;background:#1f1f1f"><div id=c style="display:inline-block;padding:12px">'
                       + open(f).read() + '</div></body>')
        pg.evaluate("() => { const s = document.querySelector('svg'); const vb = s.viewBox.baseVal;"
                    " s.removeAttribute('style'); s.setAttribute('width', vb.width); s.setAttribute('height', vb.height); }")
        pg.locator('#c').screenshot(path=f[:-4] + '.png')
    b.close()
