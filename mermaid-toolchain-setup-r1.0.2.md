# Toolchain setup: Debian 13 and Windows 11

This document installs everything the repository's tools need: Python with
mdformat and Playwright, a Chromium-based browser, Node.js and npm, and the
pinned Mermaid copies under `mermaid/node_modules`. Each step is given for Debian
13 (Bash) and Windows 11 (PowerShell 7 or Windows PowerShell 5.1).

For the Mermaid CLI (`mmdc`) and its Puppeteer browser, use the
[Mermaid installation guide](mermaid-install-r1.0.1.md); this document does not
repeat it.

## Contents

- [What needs what](#what-needs-what)
- [Debian 13](#debian-13)
- [Windows 11 (PowerShell)](#windows-11-powershell)
- [Verify the setup](#verify-the-setup)
- [Using the standard from another project](#using-the-standard-from-another-project)
- [Troubleshooting](#troubleshooting)
- [Updating](#updating)
- [Verification status](#verification-status)

## What needs what

| Tool | Needs |
| -- | -- |
| `tools/check_anchors.py`, `check_xlinks.py`, `gen_toc.py`, and the other repository checks | Python 3 only (standard library) |
| `mermaid/tools/lint_mermaid.py`, `mermaid/tools/tests/test_lint.py`, `mermaid/eval/matrix/*.py` | Python 3 only |
| `mdformat` (run after every Markdown edit) | `mdformat`, `mdformat-gfm`, `mdformat-frontmatter` |
| `mermaid/tools/render_check.py` | Playwright, a Chromium-based browser, and `npm ci` in `mermaid/` |
| `mermaid/tools/eval/evaluate.py` and the rest of `mermaid/tools/eval/` | Playwright, a browser set in `BROWSER`, and `npm ci` in `mermaid/` |
| `mermaid/scripts/audit_mermaid.py` | Playwright and PyYAML |
| `mmdc` | Node.js, npm, Puppeteer; see the [Mermaid installation guide](mermaid-install-r1.0.1.md) |

Version floors: Python 3.10 or later (3.13 tested); Node.js 22.12 or later (the
Mermaid 12 packages refuse older versions; 24 tested).

The render tools need no network once installed: `npm ci` puts Mermaid 12.2.0,
12.3.0, and 11.16.1 under `mermaid/node_modules` (see
[Pinned Mermaid versions](tools/README.md#pinned-mermaid-versions)).

Python packages go in one virtual environment at `~/.venv`, the path the
repository's `CLAUDE.md` uses. Use either the standard `venv` module with `pip`,
or `uv`; both give the same result.

## Debian 13

### 1. System packages

```bash
sudo apt update
sudo apt install git python3 python3-venv curl ca-certificates
```

Debian 13 ships Python 3.13. Do not install `nodejs` from apt: Debian 13's is
20.19, older than the 22.12 that Mermaid 12 requires. Step 4 installs Node.js
with `nvm` instead.

### 2. Python packages

**With `venv` and `pip`:**

```bash
python3 -m venv ~/.venv
~/.venv/bin/python -m pip install --upgrade pip
~/.venv/bin/python -m pip install mdformat mdformat-gfm mdformat-frontmatter playwright pyyaml
```

**Or with `uv`** (not packaged in Debian 13; the installer puts `uv` in
`~/.local/bin`):

```bash
curl -LsSf https://astral.sh/uv/install.sh -o /tmp/uv-install.sh
less /tmp/uv-install.sh     # read it before running it
sh /tmp/uv-install.sh
uv venv ~/.venv --python 3.13
VIRTUAL_ENV=~/.venv uv pip install mdformat mdformat-gfm mdformat-frontmatter playwright pyyaml
```

Either way, call the tools by path (`~/.venv/bin/python`, `~/.venv/bin/mdformat`);
activating the environment is optional.

### 3. A browser for Playwright

Pick one.

- **Debian's Chromium (simplest):** `sudo apt install chromium`. It installs to
  `/usr/bin/chromium` and pulls in every library a headless browser needs.
  `render_check.py` finds it there by itself.
- **An existing Brave install** at `/opt/brave.com/brave/brave`: both tools find
  it by default.
- **Playwright's own Chromium:** `~/.venv/bin/python -m playwright install chromium`.
  It downloads to `~/.cache/ms-playwright/` (a few hundred MB). If it then fails to
  start with missing shared libraries, install Debian's `chromium` package
  (above), which brings them in.

`evaluate.py` uses `BROWSER`, defaulting to the Brave path. For any other
browser, set it, for example in `~/.bashrc`:

```bash
export BROWSER=/usr/bin/chromium
```

### 4. Node.js and npm

Install `nvm`, then a current Node.js LTS release. The
[Mermaid installation guide](mermaid-install-r1.0.1.md#2-install-nodejs-with-nvm)
has the full steps and troubleshooting; in short:

```bash
curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.8/install.sh -o /tmp/nvm-install.sh
less /tmp/nvm-install.sh     # read it before running it
bash /tmp/nvm-install.sh
# open a new shell, then:
nvm install --lts
node --version               # 22.12 or later
```

### 5. The repository's Node packages

From the repository root:

```bash
cd mermaid
npm ci
```

`npm ci` installs exactly what `package-lock.json` lists, including the pinned
Mermaid copies. npm may warn that Puppeteer's install script was blocked; that
script downloads Puppeteer's own browser for `mmdc`, which the Python tools do
not use. Allow it only if you need `mmdc` (see the
[Mermaid installation guide](mermaid-install-r1.0.1.md#npm-reports-a-blocked-puppeteer-install-script)).

## Windows 11 (PowerShell)

Run these in a normal (not elevated) PowerShell window unless a step says
otherwise. `winget` is built into Windows 11.

### 1. Git, with LF line endings

```powershell
winget install --id Git.Git -e
```

Open a new PowerShell window so `git` is on `PATH`. The repository's files use
LF line endings, and `mdformat` writes LF. Git for Windows sets
`core.autocrlf=true` for the whole system, which converts them to CRLF in your
working copy; override it for your account:

```powershell
git config --global core.autocrlf false
git config --global core.eol lf
```

Set these before cloning. For an existing clone, set them, then run
`git rm --cached -r . -q; git reset --hard` in it to re-check out the files
(this discards uncommitted changes).

### 2. Python packages

Install Python from winget (not the Microsoft Store alias):

```powershell
winget install --id Python.Python.3.13 -e
```

Open a new window, then **with `venv` and `pip`:**

```powershell
py -3.13 -m venv $HOME\.venv
& $HOME\.venv\Scripts\python.exe -m pip install --upgrade pip
& $HOME\.venv\Scripts\python.exe -m pip install mdformat mdformat-gfm mdformat-frontmatter playwright pyyaml
```

**Or with `uv`:**

```powershell
winget install --id astral-sh.uv -e
# open a new window, then:
uv venv $HOME\.venv --python 3.13
$env:VIRTUAL_ENV = "$HOME\.venv"; uv pip install mdformat mdformat-gfm mdformat-frontmatter playwright pyyaml
```

Call the tools by path (`$HOME\.venv\Scripts\python.exe`,
`$HOME\.venv\Scripts\mdformat.exe`). To use `activate` instead, PowerShell must
allow local scripts; see [Troubleshooting](#troubleshooting).

### 3. A browser for Playwright

Microsoft Edge is part of Windows 11 and is Chromium-based, so the simplest
choice is to point the tools at it. `evaluate.py` always needs `BROWSER`, since
its default is a Linux path:

```powershell
[Environment]::SetEnvironmentVariable('BROWSER', 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', 'User')
```

Open a new window for it to take effect. Alternatively, download Playwright's
own Chromium (to `%LOCALAPPDATA%\ms-playwright`):

```powershell
& $HOME\.venv\Scripts\python.exe -m playwright install chromium
```

`render_check.py` uses Playwright's Chromium when `BROWSER` is not set and no
Linux browser path exists; `evaluate.py` still needs `BROWSER`, set to that
Chromium's `chrome.exe`:

```powershell
Get-ChildItem "$env:LOCALAPPDATA\ms-playwright" -Recurse -Filter chrome.exe | Select-Object -First 1 -ExpandProperty FullName
```

### 4. Node.js and npm

```powershell
winget install --id OpenJS.NodeJS.LTS -e
```

On a fresh Windows 11, PowerShell's default execution policy blocks `npm`, which
runs through a script (`npm.ps1`), with "running scripts is disabled on this
system". Allow locally created scripts for your account (it asks to confirm; add
`-Force` to skip that):

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Open a new window, then:

```powershell
node --version     # 22.12 or later
npm --version
```

To switch between Node.js versions, `nvm-windows` (`winget install --id CoreyButler.NVMforWindows -e`)
works like `nvm` on Linux; it is optional.

### 5. The repository's Node packages

From the repository root:

```powershell
Set-Location mermaid
npm ci
```

The note on Puppeteer's blocked install script under Debian applies here too.

## Verify the setup

Run from the repository root. On Windows, replace `~/.venv/bin/python` with
`$HOME\.venv\Scripts\python.exe` and `~/.venv/bin/mdformat` with
`$HOME\.venv\Scripts\mdformat.exe`, and `/` in repository paths with `\` if you
prefer.

```bash
~/.venv/bin/mdformat --version
```

Expect both plugins listed, for example
`mdformat 1.0.0 (mdformat_frontmatter 2.2.0, mdformat-gfm 1.0.0)`. If either is
missing, `mdformat` damages tables and front matter; do not use it until both
are there.

```bash
~/.venv/bin/mdformat --check mermaid/README.md
~/.venv/bin/python tools/check_anchors.py mermaid/README.md
~/.venv/bin/python mermaid/tools/tests/test_lint.py
~/.venv/bin/python mermaid/tools/render_check.py --out OUT_DIR mermaid/templates/flowchart.md
```

Expect: no output from the `mdformat` check; `OK` from the anchor check;
`0 failure(s)` from the linter tests; and two `clean` lines from the render check,
which says `rendered with Mermaid 12.3.0`. `OUT_DIR` is any scratch folder; the
screenshots go there.

Run `mdformat` from inside the repository: its `.mdformat.toml` (compact tables)
applies only to files under the repository root, so a copy formatted elsewhere
comes out different.

Optionally, the harness on one test, from `mermaid/eval/`:

```bash
mkdir -p renders
~/.venv/bin/python ../tools/eval/evaluate.py renders tests/04-ssh-cert-sequence.md > renders/metrics.jsonl
```

Each of its four lines names a renderer (`m12 v12.2.0` twice, `m12-github v12.3.0`,
`m11-noelk v11.16.1`) with no `error`. A warning that a pinned version was not
found means `npm ci` has not been run in `mermaid/`.

## Using the standard from another project

Inside this repository, Claude Code finds the `mermaid-diagram` skill on its
own: it is tracked in `.claude/skills/mermaid-diagram/`, so every clone has it.
In another project on the same machine it does not, because Claude Code loads
project skills only from the project it was started in. To use the standard
there, add a personal skill that points to the clone. It points rather than
copies, so a `git pull` in the clone updates every project, and it names no
standard version, so a version bump does not break it.

Create `~/.claude/skills/mermaid-standard/SKILL.md` (Windows:
`$HOME\.claude\skills\mermaid-standard\SKILL.md`), replacing
`/path/to/guides` with the clone's path:

```markdown
---
name: mermaid-standard
description: Create, edit, or review a Mermaid diagram in a Markdown file outside the guides repository by its Mermaid standard. Use whenever a task adds or changes a mermaid block or .mmd file.
---

The Mermaid standard lives in the guides clone at /path/to/guides (GUIDES).
Read GUIDES/.claude/skills/mermaid-diagram/SKILL.md and follow it, with these
changes:

- Its paths are relative to GUIDES. Run its tools from this project, on this
  project's files:
  python3 GUIDES/mermaid/tools/lint_mermaid.py FILE
  ~/.venv/bin/python GUIDES/mermaid/tools/render_check.py --out "$(mktemp -d)" FILE
- Find the current standard and templates through GUIDES/mermaid/README.md,
  not a version number written here.
- Format Markdown the way this project does; the guides repository's
  mdformat settings apply only inside it.
- Do not change anything in GUIDES: it is the reference, not the work.
```

On Windows, write the tool lines as `python GUIDES\mermaid\tools\lint_mermaid.py FILE`
and `$HOME\.venv\Scripts\python.exe GUIDES\mermaid\tools\render_check.py --out OUT_DIR FILE`,
with `OUT_DIR` a scratch folder such as one from `New-Item -ItemType Directory`
under `$env:TEMP`.

The skill is named `mermaid-standard`, not `mermaid-diagram`, so it never
competes with the repository's own skill when Claude Code runs inside the
clone. The tools find the standard, the templates, and `mermaid/node_modules`
from their own location, so they need no copy in the other project; the setup
above (`~/.venv`, a browser, `npm ci` in the clone's `mermaid/`) is all they
need.

Before diagram work in another project, update the clone and check it:

```bash
git -C /path/to/guides pull
~/.venv/bin/python /path/to/guides/mermaid/tools/tests/test_lint.py
```

If the clone is behind, the agent follows an older standard without knowing it.

## Troubleshooting

### `Python Playwright is not installed`

The command ran with a Python that lacks Playwright, usually the system
`python3`. Run it with `~/.venv/bin/python` (Windows:
`$HOME\.venv\Scripts\python.exe`).

### `Executable doesn't exist` or the browser fails to start

`BROWSER` names a path that does not exist, or the browser lacks libraries. Check
the path (`ls "$BROWSER"`, or `Test-Path $env:BROWSER`). On Debian, installing
the `chromium` package brings in the libraries any Chromium needs.

### `node_modules/mermaid-12.3.0 ... not found; loading Mermaid 12.3.0 from jsDelivr`

`npm ci` has not been run in `mermaid/`, so the tool fell back to downloading
Mermaid. Run it; the tools then work offline.

### npm or `activate` fails with "running scripts is disabled on this system" (Windows)

PowerShell's execution policy blocks `npm.ps1` and `Activate.ps1` (Windows step 4
sets it). Allow locally created scripts for your account:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Or call `npm.cmd` instead of `npm`, and the venv's executables by path instead of
activating.

### `python` opens the Microsoft Store (Windows)

That is the Store's app-execution alias. Use `py -3.13`, or turn off the
`python.exe` and `python3.exe` aliases in Settings > Apps > Advanced app settings >
App execution aliases.

### npm warns about the Node.js version (`EBADENGINE`)

Node.js is older than 22.12. On Debian, check that `nvm`'s Node.js comes first on
`PATH` (`command -v node` should point under `~/.nvm/`), not Debian's
`/usr/bin/node`. On Windows, upgrade with
`winget upgrade --id OpenJS.NodeJS.LTS -e`.

## Updating

```bash
~/.venv/bin/python -m pip install --upgrade mdformat mdformat-gfm mdformat-frontmatter playwright pyyaml
~/.venv/bin/python -m playwright install chromium   # only if you use Playwright's Chromium
```

With `uv`: `VIRTUAL_ENV=~/.venv uv pip install --upgrade ...` (Windows:
set `$env:VIRTUAL_ENV` first). After a `git pull` that changes
`mermaid/package-lock.json`, run `npm ci` in `mermaid/` again. To move the pinned
Mermaid versions, see
[Pinned Mermaid versions](tools/README.md#pinned-mermaid-versions).

## Verification status

Verified on Debian 13.7 on 2026-12-04, in a scratch folder: a new `venv` and a
new `uv` environment (Python 3.13.5; mdformat 1.0.0 with both plugins,
Playwright 1.65.3, PyYAML 6.0.4), Playwright's own Chromium download, and
`npm ci` with Node.js 24.22.1 and npm 12.2.2 (all three Mermaid copies
installed). In a fresh clone using those, the linter, the render check, and the
harness ran with no network, using Playwright's Chromium through `BROWSER`.

Verified on Windows 11 Enterprise LTSC (build 26100) on 2026-12-04, on a fresh
VM over SSH, in Windows PowerShell 5.1: every Windows step as written, in order.
winget installed Git 2.56.1, Python 3.13.17, uv 0.13.13, and Node.js 26.14.0 with
npm 11.21.3. Both the `venv` and the `uv` route installed the Python packages. A
clone checked out with LF endings and a clean status. `npm` was blocked until
the execution policy was set, so that is now part of step 4. The verification
commands all passed with Edge as `BROWSER`, and with Playwright's own Chromium
(`render_check.py` with `BROWSER` unset, and `evaluate.py` with `BROWSER` set by
the `chrome.exe` lookup). Test 01 measured as on Debian. The test found two
problems in `mermaid/eval/matrix/record.py`, fixed on the same day: it could not
read a metrics file written by a PowerShell 5.1 `>` redirect (UTF-16), and it
and `gen.py` wrote CRLF line endings on Windows.

On Debian 13 on 2026-12-06, the linter and the render check were run from a
folder outside the repository on a copy of the flowchart template: lint clean,
both renders `clean` with Mermaid 12.3.0 from the clone's `node_modules`.

Not verified: the personal skill in [Using the standard from another
project](#using-the-standard-from-another-project) being picked up by Claude
Code on another machine, and its Windows tool lines; PowerShell 7 on Windows, Debian's `chromium` package as the browser
(Brave and Playwright's Chromium were tested), and the `nvm` installer (taken
from the Mermaid installation guide).
