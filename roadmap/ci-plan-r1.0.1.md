# Plan: continuous integration for the Mermaid standard (r1.0.1)

Status: not pursued, 2026-12-10. The value was judged too small for a repository
this quiet: its main gap, Markdown edits outside the standard, templates and tools
going unchecked, is closed instead by a rule in `CLAUDE.md` to run
`test_lint.py` after changing any Markdown file. Kept for reference if pushes
become frequent or other people start contributing.

Changes from r1.0.0: two jobs instead of three. The render-expect job (every
test, variant and template rendered against `eval/expected.json`) is deferred:
it depends on the runner's fonts and needed a trial period, a code change and
screenshot uploads. See [Deferred](#deferred-render-expect).

## Goal

Run the repository's checks that do not depend on fonts on every push and pull
request, so problems are caught before merge instead of at the next manual
run: a broken path or link, a linter that disagrees with the standard or the
templates, the render-check page drifting from the guide, or a broken
render-check measure.

The repository is public on GitHub (`scufflegrits/mermaid-guides`), so GitHub
Actions minutes on standard runners are free.

## Jobs

Both are required. Neither depends on fonts or label widths, so a run on GitHub
should pass exactly when a local run passes.

| Job | Runs | Checks | Needs |
|---|---|---|---|
| **lint** | `python3 tools/tests/test_lint.py` | rule IDs and required theme variables agree across the standard, the linter and the templates; `tools/render-check.html` matches the guide's appendix; the skill's lint-only report covers every rule checked by rendering; section 7: no old `mermaid/` layout, relative links resolve, cited paths exist, template files named by `render_check.py` exist | Python 3 standard library; git with the full file list (`git ls-files`) |
| **render-unit** | `python tools/tests/test_render.py --part svg --part hints` | `svg`: the render check's measures on hand-drawn SVGs (shared ends against crossings, border touch, shallow clip, deep hit, end names from edge IDs); `hints`: state transitions and named flowchart edges read from the source | Python Playwright and Chromium; Mermaid 12.3.0 in `node_modules` (see below) |

**Why render-unit needs `npm ci`:** `hints` uses no browser. `svg` measures
prepared SVGs without rendering any diagram, but `render_check.open_page`
still loads Mermaid 12.3.0 into the page. That copy comes from
`node_modules/mermaid-12.3.0`, or from jsDelivr if it is missing. Run
`npm ci` so the job uses the pinned copy from `package-lock.json` and needs no
fetch from jsDelivr. Set `PUPPETEER_SKIP_DOWNLOAD=true`: `npm ci` also installs
`@mermaid-js/mermaid-cli` and `puppeteer`, whose Chrome download the tests do
not use.

## Workflow

One file, `.github/workflows/checks.yml` (`.gitignore` already re-includes
`.github/workflows/*.yml`):

- **Triggers:** `push` to `main` and `pull_request` to `main`.
- **lint:** `actions/checkout`, `actions/setup-python` with Python 3.13, then
  `python3 tools/tests/test_lint.py`. No other installs.
- **render-unit:** `actions/checkout`; `actions/setup-python` with Python 3.13
  and pip caching; `pip install playwright==1.64.0` (the version in use
  locally); `python -m playwright install --with-deps chromium`;
  `actions/setup-node` with Node 24 and `cache: npm`; `npm ci` with
  `PUPPETEER_SKIP_DOWNLOAD=true`; then
  `python tools/tests/test_render.py --part svg --part hints`.
- Pin actions to a major version. The jobs run in parallel.

Expected time: lint under a minute; render-unit one to two minutes, mostly
the browser install.

No code changes are needed first. `render_check.open_page` falls back to
Playwright's own Chromium when none of its hard-coded browser paths exist;
confirm that on the first run.

## Steps

1. Branch and add `.github/workflows/checks.yml`.
2. Push and open a pull request. Both jobs must pass on it. If render-unit
   fails, check the browser fallback and the Mermaid path first.
3. Break one check on purpose in a throwaway commit on the branch (for
   example, a link to a missing file). Confirm lint fails and names it, then
   drop the commit.
4. Merge. Optionally, turn on branch protection for `main` with both checks
   required. That is a GitHub setting, not a file in the repository.
5. Update `HANDOFF.md` ("Working rules") and `tools/README.md`, and
   `CLAUDE.md` with the user's approval, to say CI runs these two parts. Running
   both full suites locally before pushing stays the rule: CI does not run
   `--part expect`.

## Deferred: render-expect

Rendering every test, variant and template against `eval/expected.json` stays
a local step (`~/.venv/bin/python tools/tests/test_render.py`, as `CLAUDE.md`
requires).

It was left out because of fonts. The known results were recorded on Debian 13
with Noto Sans; an Ubuntu runner's default fonts can make labels a few pixels
wider or narrower, which adds or removes crossings and reports results that
come from the runner, not from the change.

If it is wanted later:
- add it as a job that runs only when started by hand from the Actions tab
  (`workflow_dispatch`), so ordinary pushes do not wait for it;
- install Noto Sans (`fonts-noto-core`) and make it the default `sans-serif`
  with a fontconfig file;
- add `--out DIR` to `test_render.py` so the job can upload screenshots;
- compare its output with a local run of the same commit before trusting it.

Never update `eval/expected.json` from CI.

## Out of scope

- GitHub-hosted rendering checks (secret gists) and VS Code checks stay
  manual: they need authorization and a person looking.
- `tools/eval/evaluate.py` and the model runs in `eval/models/` stay manual.
- Looking at screenshots (MMD-VER-04) stays a person's job.
