"""Shared setup for the diagnostic scripts: open a headless browser with a local
Mermaid build, and render one block of a file into it.

Each script takes FILE, an optional --block N (1-based, default 1), and
--version (default 12.3.0, the copy in mermaid/node_modules). Run them with a
Python that has Playwright: ~/.venv/bin/python in this repository.
"""
import argparse
import os
import sys
from contextlib import contextmanager
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TOOLS))
from render_check import blocks_of  # noqa: E402

RENDER = r"""async (src) => {
  const c = document.getElementById('c');
  const o = await mermaid.render('d' + Math.floor(Math.random() * 1e9), src);
  c.innerHTML = o.svg;
  const svg = c.querySelector('svg'), vb = svg.viewBox.baseVal;
  svg.style.maxWidth = 'none'; svg.setAttribute('width', vb.width); svg.setAttribute('height', vb.height);
  return [Math.round(vb.width), Math.round(vb.height)];
}"""


def parser(description):
    ap = argparse.ArgumentParser(description=description)
    ap.add_argument('file', type=Path, help='Markdown file with ```mermaid blocks, or a .mmd file')
    ap.add_argument('--block', type=int, default=1, help='which block, counting from 1 (default 1)')
    ap.add_argument('--version', default='12.3.0', help='Mermaid version in mermaid/node_modules (default 12.3.0)')
    return ap


def source(a):
    blocks = blocks_of(a.file)
    if not 1 <= a.block <= len(blocks):
        sys.exit(f'{a.file} has {len(blocks)} block(s)')
    return blocks[a.block - 1][1]


@contextmanager
def page(version, scale=1, background='#ffffff'):
    """Yield a Playwright page with Mermaid loaded and a #c container to render into."""
    from playwright.sync_api import sync_playwright
    local = TOOLS.parent / f'node_modules/mermaid-{version}/dist/mermaid.min.js'
    if not local.exists():
        sys.exit(f'{local} not found: run npm ci in mermaid/')
    with sync_playwright() as p:
        exe = os.environ.get('BROWSER') or next((x for x in ('/opt/brave.com/brave/brave', '/usr/bin/chromium',
                                                              '/usr/bin/google-chrome') if Path(x).exists()), None)
        b = p.chromium.launch(executable_path=exe, args=['--no-sandbox']) if exe else p.chromium.launch()
        pg = b.new_page(viewport={'width': 2400, 'height': 1600}, device_scale_factor=scale)
        pg.set_content(f'<html><body style="margin:0;background:{background}">'
                       '<div id="c" style="display:inline-block;padding:16px"></div></body></html>')
        pg.add_script_tag(path=str(local))
        pg.evaluate('mermaid.initialize({startOnLoad:false})')
        try:
            yield pg
        finally:
            b.close()
