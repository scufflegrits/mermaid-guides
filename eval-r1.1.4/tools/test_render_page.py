"""Drive the guide's render-check page headlessly: default mode and ?github=1.

Usage: python test_render_page.py PAGE.html FILE.md [layout-mode]
Extract PAGE.html from the guide's 'Appendix: Portable render-check page' first.
BROWSER env var selects a Chromium-based browser.
"""
import os, sys, json
from playwright.sync_api import sync_playwright
page_path, md = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('BROWSER', '/opt/brave.com/brave/brave'), args=['--no-sandbox'])
    for q in ('', '?github=1'):
        pg = b.new_page(viewport={'width': 1800, 'height': 1200})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + page_path + q); pg.wait_for_function("document.getElementById('ver').textContent.length > 0", timeout=60000)
        pg.wait_for_timeout(1500)
        pg.fill('#src', open(md, encoding='utf-8').read())
        pg.select_option('#layout', sys.argv[3] if len(sys.argv) > 3 else '')
        pg.click('#go'); pg.wait_for_function("document.getElementById('summary').textContent.length > 0", timeout=180000)
        print('MODE', q or 'default', '|', pg.inner_text('#summary').strip().replace('\n', ' '))
        for blk in pg.query_selector_all('.block'):
            print('  ', blk.query_selector('b').inner_text(), '|', (blk.inner_text().split('\n')[0])[:160])
        if errs: print('  page errors:', errs)
        pg.close()
    b.close()
