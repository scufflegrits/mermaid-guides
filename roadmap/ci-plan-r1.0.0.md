# Plan: continuous integration for the Mermaid standard (r1.0.0)

Status: proposed, 2026-12-10. Nothing here is built yet.

## Goal

Run the repository's own checks on every push and pull request, so a broken
path, a linter that disagrees with the standard, or a render-check regression is
caught before merge instead of at the next manual run. The checks are the two
that `CLAUDE.md` already requires after changing the standard, templates or
tools:

- `python3 tools/tests/test_lint.py`
- `~/.venv/bin/python tools/tests/test_render.py`

The repository is public on GitHub (`scufflegrits/mermaid-guides`), so GitHub
Actions minutes on standard runners are free.

## What each check needs

| Check | Needs | Run time here | CI risk |
|---|---|---|---|
| `test_lint.py` | Python 3 standard library and git (section 7 runs `git ls-files`) | about a second | none: no browser or network |
| `test_render.py --part svg` and `--part hints` | Python Playwright, Chromium, `node_modules/mermaid-12.3.0` | seconds | low: hand-drawn SVGs and source parsing do not depend on fonts |
| `test_render.py --part expect` | the above plus `mermaid-11.16.1` | a few minutes (90 renders) | **fonts**: see below |

`npm ci` installs `@mermaid-js/mermaid-cli` and `puppeteer`, which download
their own Chrome. The tests do not use them, so set
`PUPPETEER_SKIP_DOWNLOAD=true` to skip that download.

## The font risk

`expect` compares each render's counts (crossings, label overlaps, text
outside the card, and so on) with `eval/expected.json`. Mermaid sizes every
label from the font the browser finds. The known results were recorded on
Debian 13, where `sans-serif` resolves to Noto Sans. An Ubuntu runner has
different default fonts, so labels can come out a few pixels wider or
narrower. Then a crossing can appear or vanish, and the run reports a `NEW` or
`CHANGED` result that comes from the runner, not from the change.

Mitigation, in order:

1. Install Noto Sans on the runner (`fonts-noto-core`) and make it the
   default `sans-serif` with a small fontconfig file in the workflow, to match
   the machine that recorded the known results.
2. Run `expect` as a separate job that is allowed to fail
   (`continue-on-error: true`) until it has matched local results on at least
   three pushes. Then make it required.
3. If it still differs, record what differs in FINDINGS, and either keep the
   job advisory or add a CI-only expected file. Do not change
   `eval/expected.json` to suit the runner.

## Workflow

One file, `.github/workflows/checks.yml` (`.gitignore` already re-includes
`.github/workflows/*.yml`), triggered on `push` and `pull_request` to `main`,
with three jobs:

1. **lint** (required): checkout with full history (section 7 runs
   `git ls-files`), `actions/setup-python` with Python 3.13, then
   `python3 tools/tests/test_lint.py`.
2. **render-unit** (required): Python 3.13 with `pip install playwright==1.64.0`
   (the version in use locally) and `python -m playwright install --with-deps
   chromium`; Node 24 with `npm ci` and `PUPPETEER_SKIP_DOWNLOAD=true`; then
   `python tools/tests/test_render.py --part svg` and `--part hints`.
3. **render-expect** (advisory at first): the same setup plus the Noto Sans
   fontconfig, then `python tools/tests/test_render.py --part expect`. On
   failure, upload the screenshot folder as an artifact so the result can be
   checked by eye (MMD-VER-04) without re-running locally.

Cache npm (`actions/setup-node` with `cache: npm`) and pip. Pin actions to a
major version.

## Code changes needed first

- `render_check.open_page` and `tools/diag/_page.py` already fall back to
  Playwright's own Chromium when none of the hard-coded browser paths exist,
  so no change is expected. Confirm this on the first run.
- `test_render.py --part expect` writes screenshots to a temporary folder.
  Add an `--out DIR` option, or print the folder, so the workflow can upload
  it.
- Exit codes: `expect` exits 3 for `CHANGED` only. Decide whether CI treats
  3 as a failure. Recommendation: yes, since a changed known result needs a
  person to look and then run `--update`.

## Steps

1. Branch, add `--out` to `test_render.py`, and run both suites locally.
2. Add the workflow with all three jobs; `render-expect` advisory.
3. Push; compare the runner's `expect` output with a local run of the same
   commit. Fix fonts until they agree, or record the difference.
4. After three matching runs, make `render-expect` required, and add the
   checks to branch protection for `main`.
5. Update `HANDOFF.md` ("Working rules"), `tools/README.md` and `CLAUDE.md`
   (with the user's approval) to say CI runs the suites. The local runs stay
   the rule before pushing.

## Out of scope

- GitHub-hosted rendering checks (secret gists) and VS Code checks stay
  manual: they need authorization and a person looking.
- `tools/eval/evaluate.py` and the model runs in `eval/models/` stay
  manual.
- No auto-update of `eval/expected.json` from CI.
