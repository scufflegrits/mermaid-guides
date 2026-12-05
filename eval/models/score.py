"""Score one finished model run and append it to matrix/model-runs.jsonl.

Usage: python score.py RUN_DIR --model haiku --run 1 --transcript AGENT.jsonl
         [--meaning K7,...] [--gaps-reported N] [--gaps-confirmed N]
         [--false-ticks N] [--notes TEXT] [--dry-run]

Measured, not taken from the agent's report:
- time, tokens, and tool calls, from the agent's transcript (Claude Code keeps
  one per subagent, under the session's subagents/ folder); gaps over PAUSE
  seconds are left out of the time and recorded as paused_seconds;
- the steps it ran (lint, render check, harness, record, matrix regenerated),
  from its shell commands, and whether it changed FINDINGS.md;
- which screenshots it opened, from its Read calls on .png files;
- whether it edited its test after the first render (Edit or Write, or a shell
  command that names the test and writes a file);
- lint findings and layout counts for its final test, re-run here with this
  checkout's linter and harness (Mermaid 12.3.0 as written, 12.2.0 ELK and
  dagre, 11.16.1 without ELK).
Judged by a reviewer and passed as options: answer-key items missed (--meaning,
see keys/), documentation gaps reported and confirmed, and, for a prompt with a
checklist, how many items the agent ticked that its transcript or diagram does
not bear out (--false-ticks).
Use --dry-run first to see the measured part and the test's path.
"""
import argparse, datetime, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MERMAID = HERE.parent.parent
RUNS = HERE.parent / 'matrix' / 'model-runs.jsonl'
PY = str(Path.home() / '.venv/bin/python')
sys.path.insert(0, str(HERE.parent / 'matrix'))
from record import renderer  # noqa: E402

# A gap longer than this between transcript entries is a pause (a usage limit,
# a resume message), not work; it is left out of 'seconds' and kept apart.
PAUSE = 600

STEPS = {'lint': 'lint_mermaid.py', 'render_check': 'render_check.py', 'harness': 'evaluate.py',
         'record': 'record.py', 'regenerate': 'gen.py'}


def transcript(path):
    rows = [json.loads(l) for l in Path(path).read_text(encoding='utf-8').splitlines() if l.strip()]
    ts = [datetime.datetime.fromisoformat(r['timestamp'].replace('Z', '+00:00')) for r in rows if r.get('timestamp')]
    usage, model, calls = {}, None, []
    for r in rows:
        m = r.get('message') or {}
        if m.get('role') != 'assistant':
            continue
        model = m.get('model') or model
        if m.get('id') and m.get('usage'):
            usage[m['id']] = m['usage']
        for c in m.get('content') if isinstance(m.get('content'), list) else []:
            if c.get('type') == 'tool_use':
                calls.append((c['name'], c.get('input') or {}))
    tin = sum(u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0) + u.get('cache_read_input_tokens', 0)
              for u in usage.values())
    tout = sum(u.get('output_tokens', 0) for u in usage.values())
    ts.sort()
    gaps = [(b - a).total_seconds() for a, b in zip(ts, ts[1:])]
    paused = sum(g for g in gaps if g > PAUSE)
    return {'seconds': round((ts[-1] - ts[0]).total_seconds() - paused), 'paused_seconds': round(paused), 'model_id': model,
            'tokens_in': tin, 'tokens_out': tout, 'requests': len(usage), 'tool_calls': len(calls)}, calls


def changed(work):
    out = subprocess.run(['git', '-C', work, 'status', '--porcelain', '--untracked-files=all'],
                         capture_output=True, text=True, check=True).stdout
    return [l[3:] for l in out.splitlines()]


def measure(test, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    lint = subprocess.run([sys.executable, str(MERMAID / 'tools/lint_mermaid.py'), '--json', test],
                          capture_output=True, text=True)
    found = json.loads(lint.stdout)['findings'] if lint.stdout.startswith('{') else []
    ev = subprocess.run([PY, str(MERMAID / 'tools/eval/evaluate.py'), str(out_dir), test],
                        capture_output=True, text=True)
    (out_dir / 'metrics.jsonl').write_text(ev.stdout, encoding='utf-8')
    render = {}
    for line in ev.stdout.splitlines():
        if not line.startswith('{'):
            continue
        m = json.loads(line)
        r, ver = renderer(m)
        if not r or m.get('block') != 1:
            continue
        render[r] = {'mermaid': ver, 'error': m['error'][:200]} if 'error' in m else \
            {'mermaid': ver, **{k: m.get(k) for k in ('crossings', 'through', 'titleHits', 'labelOverlap')}}
    return {'must': sum(f['level'] == 'MUST' for f in found), 'other': sum(f['level'] != 'MUST' for f in found)}, render


def runs(script, c):
    """True if shell command c runs the script with Python (not just names it)."""
    return re.search(r'python\S*\s+(-\S+\s+)*\S*' + re.escape(script), c) is not None


def bash_edit(c, name):
    """A shell command that names the test and rewrites a file: a redirect or cp
    onto it, or sed or perl in place or a script that writes a file, naming no
    other document. A heuristic: check the transcript when it matters."""
    ref = r'\S*tests/(?:variants/)?' + re.escape(name[:2])
    if not re.search(ref, c):
        return False
    if re.search(r'>\s*' + ref + r'|\bcp\s+\S+\s+' + ref, c):
        return True
    # Drop quoted strings first: a sed expression such as 's|a|b|' would
    # otherwise split the command apart from the file it edits.
    bare = re.sub(r"'[^']*'|\"[^\"]*\"", "''", c)
    for seg in re.split(r'&&|\|\||[;|\n]', bare):
        if re.search(r'\b(?:sed|perl)\s+(-\S+\s+)*-i', seg) and (re.search(ref, seg) or re.search(r'"?\$\{?F\b', seg)):
            return True
    return bool(re.search(r'\.write\(|write_text|open\([^)]*[\'"]w', c)) and not re.search(
        r'FINDINGS\.md|TEST-MATRIX\.md|results\.jsonl|README\.md', c)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('run_dir')
    ap.add_argument('--model', required=True)
    ap.add_argument('--run', type=int, required=True)
    ap.add_argument('--transcript', required=True)
    ap.add_argument('--meaning', default='')
    ap.add_argument('--gaps-reported', type=int)
    ap.add_argument('--gaps-confirmed', type=int)
    ap.add_argument('--false-ticks', type=int)
    ap.add_argument('--notes', default='')
    ap.add_argument('--date', default=datetime.date.today().isoformat())
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    run_dir = Path(a.run_dir).resolve()
    info = json.loads((run_dir / 'run.json').read_text(encoding='utf-8'))
    work = info['work']
    t, calls = transcript(a.transcript)
    cmds = [i.get('command', '') for n, i in calls if n == 'Bash']
    files = changed(work)
    tests = [f for f in files if re.match(r'mermaid/eval/tests/(variants/)?\d\d[a-z]?-.*\.md$', f)]
    test = str(Path(work) / tests[0]) if tests else None
    name = Path(test).name if test else ''
    first_render = next((k for k, (n, i) in enumerate(calls) if n == 'Bash'
                         and (runs('render_check.py', i.get('command', '')) or runs('evaluate.py', i.get('command', '')))), None)
    fixed = bool(test and first_render is not None and any(
        (n in ('Edit', 'Write') and i.get('file_path') == test) or (n == 'Bash' and bash_edit(i.get('command', ''), name))
        for n, i in calls[first_render + 1:]))
    pngs = [i.get('file_path', '') for n, i in calls if n == 'Read' and i.get('file_path', '').endswith('.png')]
    shots = sorted({Path(p).name for p in pngs})
    rec = {'prompt': info['prompt'], 'prompt_sha256': info['prompt_sha256'], 'docs_commit': info['docs_commit'],
           'standard': info['standard'], 'date': a.date, 'model': a.model, 'run': a.run, **t,
           'steps': {k: any(runs(s, c) for c in cmds) for k, s in STEPS.items()},
           'findings_entry': 'mermaid/eval/FINDINGS.md' in files,
           'fixed_after_render': fixed,
           'screens': {'light': sum('light' in n for n in shots), 'dark': sum('dark' in n for n in shots),
                       'files': shots},
           'test': tests[0] if tests else None}
    if test:
        rec['lint'], rec['render'] = measure(test, run_dir / 'score-renders')
    rec.update({'meaning': [x for x in a.meaning.split(',') if x], 'gaps_reported': a.gaps_reported,
                'gaps_confirmed': a.gaps_confirmed, 'false_ticks': a.false_ticks, 'notes': a.notes})
    print(json.dumps(rec, indent=1))
    if not a.dry_run:
        with RUNS.open('a', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(rec) + '\n')
        print(f'appended to {RUNS}')


main()
