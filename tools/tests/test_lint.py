#!/usr/bin/env python3
"""Tests for lint_mermaid.py. Run: python3 tools/tests/test_lint.py (from mermaid/).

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
skill = (MERMAID.parent / '.claude' / 'skills' / 'mermaid-diagram' / 'SKILL.md').read_text(encoding='utf-8')
report = skill[skill.index('### Lint-only report'):]
render_rules = {r for r in known if re.search(rf'^### {r}:[^\n]*\n\n\*\*\w+\*\* · Check: [^·\n]*render', standard, re.M)}
missing = sorted(r for r in render_rules if r not in report)
check(render_rules and not missing, f'the skill\'s lint-only report names all {len(render_rules)} rules checked by rendering'
      + (f': missing {missing}' if missing else ''))

print(f'\n{len(failures)} failure(s)')
sys.exit(1 if failures else 0)
