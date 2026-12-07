# Mermaid project

For Mermaid diagram work, follow `.claude/skills/mermaid-diagram/SKILL.md`.
The current rules are in `mermaid-standard-r2.5.1.md`; use a template in
`templates/`, check meaning, lint and render as the skill directs.

Run `python3 tools/tests/test_lint.py` and
`~/.venv/bin/python tools/tests/test_render.py` after changing the standard,
templates or tools. Keep private review material in `private/` and generated
renders in `eval/renders/`; both are ignored.
