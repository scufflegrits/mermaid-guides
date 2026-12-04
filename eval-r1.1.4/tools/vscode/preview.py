"""Open check.md's Markdown preview in a real VS Code and save each Mermaid SVG.

Usage: xvfb-run -a -s "-screen 0 1920x1200x24" python preview.py CODE_EXECUTABLE WORKSPACE PROFILE_DIR
WORKSPACE holds check.md: an info block, then each test block as written and
with layout: dagre (see measure.py for the order). PROFILE_DIR is a throwaway
user-data and extensions directory, so the user's own VS Code settings are not
used. VS Code is started with --remote-debugging-port=9333 and driven over CDP.
Prints each block's type and size; writes svg-NN.svg and window.png to PROFILE_DIR.
"""
import sys, json, time, subprocess, urllib.request
from playwright.sync_api import sync_playwright
exe, ws, prof = sys.argv[1], sys.argv[2], sys.argv[3]
EXPECTED = open(f'{ws}/check.md').read().count('```mermaid')
with sync_playwright() as p:
    proc = subprocess.Popen([exe, '--remote-debugging-port=9333', ws, f'{ws}/check.md', f'--user-data-dir={prof}/data', f'--extensions-dir={prof}/ext',
        '--disable-workspace-trust', '--skip-welcome', '--skip-release-notes', '--disable-telemetry', '--no-sandbox', '--disable-gpu', '--disable-updates', '--new-window'],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        try: urllib.request.urlopen('http://127.0.0.1:9333/json/version', timeout=2); break
        except Exception: time.sleep(1)
    b = p.chromium.connect_over_cdp('http://127.0.0.1:9333')
    win = None
    for _ in range(60):
        pages = [pg for c in b.contexts for pg in c.pages if 'workbench' in pg.url]
        if pages: win = pages[0]; break
        time.sleep(1)
    win.wait_for_timeout(8000)
    win.keyboard.press('Escape')
    win.click('.monaco-editor .view-lines', timeout=30000)
    win.keyboard.press('Control+Shift+V')
    svgs = []
    for _ in range(60):
        win.wait_for_timeout(2000)
        for fr in [f for c in b.contexts for pg in c.pages for f in pg.frames]:
            try:
                n = fr.evaluate("() => document.querySelectorAll('svg[aria-roledescription], .mermaid svg').length")
            except Exception: continue
            if n >= EXPECTED:
                svgs = fr.evaluate("""() => [...document.querySelectorAll('h2, svg[aria-roledescription], .mermaid')].map(e => e.tagName === 'H2' ? {h: e.textContent} :
                    e.tagName.toLowerCase() === 'svg' ? {role: e.getAttribute('aria-roledescription'), vb: e.getAttribute('viewBox'), text: e.getAttribute('aria-roledescription') === 'info' ? e.textContent : ''} :
                    (e.querySelector('svg') ? null : {div: e.textContent.slice(0, 160)})).filter(Boolean)""")
                win.screenshot(path=f'{prof}/window.png')
                for i, h in enumerate(fr.evaluate("() => [...document.querySelectorAll('svg[aria-roledescription]')].map(e => e.outerHTML)")):
                    open(f'{prof}/svg-{i:02d}.svg', 'w').write(h)
                break
        if svgs: break
    import re as _re
    for e in svgs:
        if 'h' in e: print('  ' + e['h'], end=' -> ')
        elif 'role' in e:
            v = _re.search(r'v\d+\.\d+\.\d+', e['text'] or '')
            w, h = [round(float(x)) for x in (e['vb'] or '0 0 0 0').split()[2:]]
            print(e['role'], f'{w}x{h}', v.group(0) if e['role'] == 'info' and v else '')
        else: print('NOT RENDERED:', e['div'][:120])
    print('' if svgs else 'no preview svgs found; frames: ' + str([f.url[:80] for f in win.frames]))
    if not svgs: win.screenshot(path=f'{prof}/window.png')
    b.close(); proc.terminate(); proc.wait(timeout=20)
