"""Append measurements to results.jsonl, the test matrix's data file.

Usage: python record.py --rev r2.2.1 [--date YYYY-MM-DD] [--alias 02a=02 ...] METRICS.jsonl [...]

Reads output from mermaid/tools/eval/evaluate.py, tools/eval/sites/run.py,
tools/eval/github/run_gist.py, and tools/eval/vscode/measure.py, run on
mermaid/eval/tests/ (see mermaid/eval/README.md).
A test's ID is its file's two-digit prefix (01-..., 02-...). Files with a
letter after the digits (02b-...) are variants and are skipped unless aliased.
A second block in a test file becomes 05.2, and blocks of mermaid-best-practices-*.md become guide-b1, guide-b2, ...
Then run gen.py to rebuild TEST-MATRIX.md.
"""
import argparse, datetime, json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATES = ('flowchart', 'state', 'class', 'er', 'sequence')
SITE_KEYS = {'github': 'github', 'github-elk': 'github-elk', 'vscode': 'vscode', 'viewer': 'mermaidviewer', 'drawing': 'mermaid-drawing'}  # mermaidpreview excluded

def renderer(m):
    if 'site' in m:
        return SITE_KEYS.get(m['site']), m.get('ver', '').lstrip('v')
    ver = (re.search(r'v(\d+\.\d+\.\d+)', m.get('renderer', '')) or [None, ''])[1]
    if m['renderer'].startswith(('m11-github', 'm12-github')):
        return 'github-approx', ver
    if m['renderer'].startswith('m11-noelk'):
        return 'm11-noelk', ver
    return {'dagre': 'local-dagre', 'elk': 'local-elk'}.get(m.get('layout')), ver

def read_metrics(f):
    """Text of a metrics file. Windows PowerShell 5.1 writes `>` redirects as
    UTF-16 with a byte-order mark, and `Out-File -Encoding utf8` adds a UTF-8 one;
    accept both, and plain UTF-8."""
    b = Path(f).read_bytes()
    if b[:2] in (b'\xff\xfe', b'\xfe\xff'):
        return b.decode('utf-16')
    return b.decode('utf-8-sig')


def test_id(stem, block, aliases):
    if stem.startswith('mermaid-best-practices'):
        return f'guide-b{block}', 'Guide block %d' % block
    if stem.startswith('template-'):  # a template's file on a GitHub gist or a VS Code check page
        stem = stem[len('template-'):]
    if stem in TEMPLATES:
        return f'tpl-{stem}', f'Template: {stem}'
    m = re.match(r'(\d\d)([a-z]?)-(.*)', stem)
    if not m:
        return None, None
    key = m.group(1) + m.group(2)
    if m.group(2):
        if key not in aliases:
            return None, None
        key = aliases[key]
    if block > 1:
        key = f'{key}.{block}'
    return key, f'{key} ' + m.group(3).replace('-', ' ')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rev', required=True)
    ap.add_argument('--date', default=datetime.date.today().isoformat())
    ap.add_argument('--alias', action='append', default=[])
    ap.add_argument('files', nargs='+')
    a = ap.parse_args()
    aliases = dict(x.split('=', 1) for x in a.alias)
    out, n = (HERE / 'results.jsonl').open('a', encoding='utf-8', newline='\n'), 0
    for f in a.files:
        for line in read_metrics(f).splitlines():
            if not line.startswith('{'):
                continue
            m = json.loads(line)
            r, ver = renderer(m)
            tid, label = test_id(Path(m['file']).stem, m['block'], aliases)
            if not r or not tid:
                continue
            rec = {'rev': a.rev, 'date': a.date, 'test': tid, 'label': label, 'renderer': r, 'mermaid': ver,
                   'source': m['file'], 'block': m['block']}
            if 'error' in m:
                rec['error'] = m['error'][:200]
            else:
                rec.update({k: m.get(k) for k in ('w', 'h', 'neg', 'crossings', 'through', 'titleHits')})
            out.write(json.dumps(rec) + '\n'); n += 1
    print(f'recorded {n} measurements for {a.rev}')

if __name__ == '__main__':
    main()
