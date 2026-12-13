#!/usr/bin/env python3
"""Tests for lint_mermaid.py. Run: python3 tools/tests/test_lint.py (from the repository root).

1. Every template lints clean.
2. Each fixture in fixtures/ raises at least the rule IDs in its
   <!-- expect: ... --> comment, none in its optional <!-- forbid: ... -->
   comment, and no rule outside the standard.
3. The linter's required theme variables match each template's.
4. Every rule ID the linter can emit exists in the standard, and every
   rule the standard marks "Check: lint" is emitted somewhere in the linter.
5. tools/render-check.html matches the copy in the rationale guide.
6. The skill's lint-only report names every rule the standard checks by
   rendering, so the visual checks handed to the user cover them all.
Exit 1 on any failure.
"""
import re
import sys
from pathlib import Path

TESTS = Path(__file__).resolve().parent
TOOLS = TESTS.parent
MERMAID = TOOLS.parent
sys.path.insert(0, str(TOOLS))
import lint_mermaid as lm  # noqa: E402

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
    print(('ok   ' if cond else 'FAIL ') + msg)


def lint(path):
    out = []
    for blk in lm.blocks_of(path):
        lm.lint_block(blk)
        out += blk.findings
    return out


standard = (MERMAID / 'mermaid-standard-r2.5.1.md').read_text(encoding='utf-8')
known = set(re.findall(r'^### (MMD-[A-Z]+-\d{2}):', standard, re.M))

# 1. Templates are clean.
for t in sorted((MERMAID / 'templates').glob('*.md')):
    f = lint(t)
    check(not f, f'template {t.name} lints clean' + ('' if not f else ': ' + '; '.join(f"{x['rule']} line {x['line']}" for x in f)))

# 2. Fixtures raise their expected rules.
for fx in sorted((TESTS / 'fixtures').glob('*.md')):
    text = fx.read_text()
    expect = set(re.search(r'<!-- expect: (.*?) -->', text).group(1).split())
    fm = re.search(r'<!-- forbid: (.*?) -->', text)
    forbid = set(fm.group(1).split()) if fm else set()
    got = {x['rule'] for x in lint(fx)}
    missing = sorted(expect - got)
    check(not missing, f'fixture {fx.name} raises {len(expect)} expected rules' + (f'; missing {missing}' if missing else ''))
    if forbid:
        extra = sorted(forbid & got)
        check(not extra, f'fixture {fx.name} raises none of {sorted(forbid)}' + (f'; raised {extra}' if extra else ''))
    check(got <= known, f'fixture {fx.name} raises only rules in the standard' + ('' if got <= known else f': {sorted(got - known)}'))

# 3. Required theme variables match the templates.
names = {'flowchart': 'flowchart', 'state': 'state', 'class': 'class', 'er': 'er', 'sequence': 'sequence'}
for dtype, fname in names.items():
    blk = lm.blocks_of(MERMAID / 'templates' / f'{fname}.md')[0]
    _, fm, _ = lm.parse_front_matter(blk.lines)
    tvars = {k.split('.', 2)[2] for k in fm if k.startswith('config.themeVariables.')}
    check(set(lm.REQUIRED_VARS[dtype]) == tvars, f'REQUIRED_VARS[{dtype}] matches templates/{fname}.md'
          + ('' if set(lm.REQUIRED_VARS[dtype]) == tvars else f': linter-only {sorted(set(lm.REQUIRED_VARS[dtype]) - tvars)}, template-only {sorted(tvars - set(lm.REQUIRED_VARS[dtype]))}'))

# 4. Rule IDs agree with the standard.
src = (TOOLS / 'lint_mermaid.py').read_text(encoding='utf-8')
emitted = set(re.findall(r"'(MMD-[A-Z]+-\d{2})'", src))
check(emitted <= known, 'every rule the linter emits is in the standard' + ('' if emitted <= known else f': {sorted(emitted - known)}'))
lint_rules = {r for r in known if re.search(rf'^### {r}:[^\n]*\n\n\*\*\w+\*\* · Check: lint', standard, re.M)}
not_checked = sorted(lint_rules - emitted)
check(not not_checked, 'every rule marked "Check: lint" is checked by the linter' + (f': not {not_checked}' if not_checked else ''))

# 5. The standalone render-check page matches the copy in the rationale guide.
guide = (MERMAID / 'mermaid-best-practices-r1.1.10.md').read_text(encoding='utf-8')
gpage = re.search(r'^````html\n(.*?)^````', guide[guide.index('## Appendix: Portable render-check page'):], re.S | re.M).group(1)
check(gpage == (TOOLS / 'render-check.html').read_text(encoding='utf-8'), 'tools/render-check.html matches the guide appendix')

# 6. The skill's lint-only checklist covers every rule checked by rendering.
skill = (MERMAID / '.claude' / 'skills' / 'mermaid-diagram' / 'SKILL.md').read_text(encoding='utf-8')
report = skill[skill.index('### Lint-only report'):]
render_rules = {r for r in known if re.search(rf'^### {r}:[^\n]*\n\n\*\*\w+\*\* · Check: [^·\n]*render', standard, re.M)}
missing = sorted(r for r in render_rules if r not in report)
check(render_rules and not missing, f'the skill\'s lint-only report names all {len(render_rules)} rules checked by rendering'
      + (f': missing {missing}' if missing else ''))

# 7. Paths in the repository's own files point at files that exist. The repository was once the
# mermaid/ folder of a larger one: current files must not use that layout. History keeps it
# (eval/FINDINGS.md, the r2.5.0 roadmap), and so does `git show COMMIT:mermaid/...`, which is still right.
import subprocess  # noqa: E402
tracked = subprocess.run(['git', '-C', str(MERMAID), 'ls-files'], capture_output=True, text=True).stdout.split()
HISTORY = ('eval/FINDINGS.md', 'roadmap/r2.5.0-release-roadmap-')
current = [f for f in tracked if not f.startswith(HISTORY) and f != 'package-lock.json'
           and f.endswith(('.md', '.py', '.html', '.sh', '.js', '.json')) and (MERMAID / f).is_file()]
OLD = re.compile(r'(?<![\w/.:-])mermaid/(?:eval|tools|templates|scripts|private|node_modules|roadmap|README|\.claude)')
old = [f'{f}:{i}' for f in current for i, l in enumerate((MERMAID / f).read_text(encoding='utf-8', errors='replace').splitlines(), 1)
       if OLD.search(l)]
check(not old, 'no current file uses the old mermaid/ folder layout' + (f': {old}' if old else ''))
LINK = re.compile(r'\]\(([^)\s#]+)(?:#[^)]*)?\)')
TICK = re.compile(r'`((?:tools|eval|templates|scripts|roadmap)/[\w./-]+)`')
broken, missing = [], []
for f in tracked:
    if not f.endswith('.md') or not (MERMAID / f).is_file():
        continue
    text = (MERMAID / f).read_text(encoding='utf-8', errors='replace')
    prose = re.sub(r'^(```+).*?^\1', '', text, flags=re.S | re.M)
    for m in LINK.finditer(prose):
        u = m.group(1)
        if not re.match(r'[a-z]+:', u) and not u.startswith('/') and not ((MERMAID / f).parent / u).exists():
            broken.append(f'{f} -> {u}')
    if f.startswith(HISTORY):
        continue
    for m in TICK.finditer(text):
        q = m.group(1).rstrip('.')
        # A test cited by number (eval/tests/26) names the file that starts with it.
        if not any((base / q).exists() or any((base / q).parent.glob((base / q).name + '*'))
                   for base in (MERMAID, (MERMAID / f).parent)):
            # A folder git ignores (eval/renders/, roadmap/99_Archive/) is absent from a fresh
            # clone, but citing it is still right.
            if subprocess.run(['git', '-C', str(MERMAID), 'check-ignore', '-q', q]).returncode != 0:
                missing.append(f'{f}: {q}')
check(not broken, 'every relative Markdown link resolves' + (f': {broken}' if broken else ''))
check(not missing, 'every `tools/`, `eval/`, `templates/`, `scripts/`, `roadmap/` path in current docs exists or is ignored by git'
      + (f': {missing}' if missing else ''))
rc_src = (TOOLS / 'render_check.py').read_text(encoding='utf-8')
hinted = re.search(r"f'(\w+)/\{t\}\.md'", rc_src)
kinds = set(re.findall(r"'(\w+)'(?=[,}])", rc_src[rc_src.index('kinds = {'):rc_src.index('}', rc_src.index('kinds = {')) + 1]))
absent = sorted(k for k in kinds if not hinted or not (MERMAID / hinted.group(1) / f'{k}.md').exists())
check(hinted and not absent, 'render_check.py points to template files that exist' + (f': not {absent}' if absent else ''))

# 8. The linter and this test run on Python 3.9 (tools/README.md). Python 3.12+ accepts an f-string
# that reuses its own quote inside {...} (PEP 701) whatever feature_version says, so a run on a new
# Python cannot catch one: look for it in the tokens. FSTRING_START exists from 3.12; an older
# Python would fail to import such a file before reaching this check.
import ast  # noqa: E402
import tokenize  # noqa: E402
for f in (TOOLS / 'lint_mermaid.py', TESTS / 'test_lint.py'):
    try:
        ast.parse(f.read_text(encoding='utf-8'), feature_version=(3, 9))
        old = []
    except SyntaxError as e:
        old = [f'line {e.lineno}: {e.msg}']
    if hasattr(tokenize, 'FSTRING_START'):
        with f.open('rb') as fh:
            quotes = []
            for tok in tokenize.tokenize(fh.readline):
                body = tok.string.lstrip('fFrRbBuU')
                if tok.type == tokenize.FSTRING_START:
                    if quotes and quotes[-1] == body:
                        old.append(f'line {tok.start[0]}: nested f-string reuses its quote')
                    quotes.append(body)
                elif tok.type == tokenize.FSTRING_END:
                    quotes.pop()
                elif quotes and tok.type == tokenize.STRING:
                    q = body[:3] if body[:3] in ('"""', "'''") else body[:1]
                    if q == quotes[-1] or '\\' in tok.string:
                        old.append(f'line {tok.start[0]}: a string inside an f-string reuses its quote or has a backslash')
    check(not old, f'{f.name} runs on Python 3.9' + (f': {old}' if old else ''))

# 9. Without the standard, the linter warns and lints anyway, with the same exit status.
import contextlib  # noqa: E402
import io  # noqa: E402
import tempfile  # noqa: E402
with tempfile.TemporaryDirectory() as tmp:
    bad = Path(tmp) / 'self-loop.md'
    bad.write_text('```mermaid\nclassDiagram\n  ROUTE *-- ROUTE\n```\n', encoding='utf-8')
    for f in (MERMAID / 'templates' / 'state.md', bad):
        runs = []
        for std in ([], ['--standard', str(Path(tmp) / 'no-such-standard.md')]):
            err = io.StringIO()
            with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                code = lm.main(std + [str(f)])
            runs.append((code, err.getvalue()))
        (code, err), (code2, err2) = runs
        check('warning: standard not found' not in err and 'warning: standard not found' in err2
              and 'no-such-standard.md' in err2 and code == code2,
              f'missing standard: warns and keeps exit status {code} ({f.name})' + ('' if code == code2 else f', got {code2}'))

print(f'\n{len(failures)} failure(s)')
sys.exit(1 if failures else 0)
