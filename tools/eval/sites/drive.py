import sys, json, re, time
from pathlib import Path
from playwright.sync_api import sync_playwright
# mermaidpreview.com was dropped on 2026-12-04 (Mermaid 10.9.6 cannot parse edge IDs).
SITES = {'viewer': 'https://mermaidviewer.com/', 'drawing': 'https://mermaid-drawing.com/'}
MARK = 'ZQXMARK'
def find_svg_js():
    return """() => { const s=[...document.querySelectorAll('svg[aria-roledescription], svg[id*=mermaid i]')]
      .map(e=>({e,r:e.getBoundingClientRect()})).filter(o=>o.r.width>30).sort((a,b)=>b.r.width*b.r.height-a.r.width*a.r.height);
      if(!s.length) return null; const e=s[0].e; e.setAttribute('data-picked','1');
      return {role:e.getAttribute('aria-roledescription'), w:Math.round(s[0].r.width), h:Math.round(s[0].r.height), text:e.textContent.slice(0,200)} }"""
def open_site(b, name):
    pg = b.new_page(viewport={'width':1800,'height':1200})
    leaks=[]
    def onreq(r):
        d = r.post_data or ''
        if MARK in d or MARK in r.url: leaks.append(f'{r.method} {r.url[:120]}')
    pg.on('request', onreq)
    pg.goto(SITES[name], wait_until='networkidle', timeout=60000); pg.wait_for_timeout(2500)
    for t in ('Decline',):
        btn = pg.get_by_role('button', name=t)
        if btn.count(): btn.first.click(); pg.wait_for_timeout(500)
    return pg, leaks
def set_src(pg, src):
    ed = pg.locator('.cm-content').first
    ed.click(); pg.keyboard.press('Control+A'); pg.keyboard.press('Delete')
    pg.keyboard.insert_text(src)
    pg.wait_for_timeout(4000)
    return pg.evaluate("() => document.querySelector('.cm-content').innerText.length")
if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/opt/brave.com/brave/brave', args=['--no-sandbox'])
        for name in SITES:
            try:
                pg, leaks = open_site(b, name)
                n = set_src(pg, f'%% {MARK}\ninfo')
                svg = pg.evaluate(find_svg_js())
                print(name, 'editor chars', n, json.dumps(svg)[:300], 'leaks', leaks)
                pg.screenshot(path=f'{name}-info.png')
                pg.close()
            except Exception as e: print(name, 'ERR', str(e)[:300])
        b.close()
