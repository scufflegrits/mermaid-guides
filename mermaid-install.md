# Mermaid Installation Guide

This guide installs the tools needed to validate and export Mermaid diagrams on Linux. It is
standalone: no other document in this repository is required.

Mermaid diagrams embedded in GitHub-flavored Markdown do not require a local installation when
viewed on GitHub. Install the tools below when you need local syntax checks or SVG, PNG, and PDF
exports.

## What gets installed

- Node.js and npm, managed per user with `nvm`
- Mermaid CLI (`mmdc`) for rendering diagrams
- Optionally, `@mermaid-lint/cli` for parser-based validation
- Optionally, an emoji font for diagrams that contain Unicode icons

The commands in this guide assume Bash on Debian or Ubuntu. Run npm as your normal user when using
`nvm`; do not prefix npm commands with `sudo`.

## 1. Check for an existing installation

```bash
node --version
npm --version
mmdc --version
```

If all three commands succeed and Node.js is version 22 or newer, skip to
[Verify the installation](#4-verify-the-installation). Node.js 24 LTS is recommended for the CLI
and linter described here.

## 2. Install Node.js with nvm

Install basic download tools if needed:

```bash
sudo apt update
sudo apt install curl ca-certificates
```

Download the official `nvm` installer to a temporary file so it can be reviewed before it runs:

```bash
curl -o /tmp/nvm-install.sh \
  https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.6/install.sh
less /tmp/nvm-install.sh
bash /tmp/nvm-install.sh
```

Open a new shell, or load `nvm` into the current Bash session:

```bash
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
```

Verify that the shell function is available. Use `command -v`, because `nvm` is not a standalone
executable:

```bash
command -v nvm
```

Install and select Node.js 24, then make it the default for new shells:

```bash
nvm install 24
nvm alias default 24
nvm use 24
```

Confirm the active runtime and its location:

```bash
node --version
npm --version
command -v node
```

The `node` path should normally be below `$NVM_DIR/versions/node/`. If `nvm` is already installed,
the shorter `nvm install 24` command installs or selects the newest available Node.js 24 release.

## 3. Install Mermaid CLI

Install the official Mermaid CLI package globally for the active `nvm` Node.js version:

```bash
npm install --global @mermaid-js/mermaid-cli
```

Confirm that the executable is available:

```bash
mmdc --version
mmdc --help
```

Global npm packages belong to the active Node.js version. If `mmdc` disappears after changing
versions with `nvm`, select the intended version and install the package again.

### Optional project-local installation

For automation or a shared repository, pinning Mermaid CLI as a development dependency gives more
repeatable builds than relying on each user's global package:

```bash
npm install --save-dev @mermaid-js/mermaid-cli
npx mmdc --version
```

Commit the resulting `package.json` and lock file when the repository intentionally uses this
method. Do not run this command merely to render a one-off diagram, because it changes the current
project.

### Install Puppeteer's compatible browser if needed

Mermaid CLI uses Puppeteer and a compatible Chrome Headless Shell. The npm installation normally
provides the required browser, but some installations omit the download and later report
`Could not find chrome-headless-shell`.

For a global installation under the active `nvm` Node.js version, locate the bundled Puppeteer
executable and install the browser it expects:

```bash
puppeteer_bin="$(npm root --global)/@mermaid-js/mermaid-cli/node_modules/.bin/puppeteer"
"${puppeteer_bin}" browsers install chrome-headless-shell
"${puppeteer_bin}" browsers list
```

For a project-local installation:

```bash
./node_modules/.bin/puppeteer browsers install chrome-headless-shell
./node_modules/.bin/puppeteer browsers list
```

Run these commands as the same unprivileged account that runs `mmdc`; do not use `sudo`. Puppeteer
stores the browser in that user's cache, and a browser downloaded into root's cache will not fix a
missing browser for the normal user. The download requires network access and may be large. Repeat
it after an upgrade if Puppeteer requests a different browser release.

### Install browser runtime libraries on minimal Debian systems

Chrome Headless Shell still depends on operating-system libraries. On a minimal Debian 13 system,
install the common runtime dependencies with:

```bash
sudo apt update
sudo apt install \
  libnspr4 \
  libnss3 \
  libatk1.0-0t64 \
  libatk-bridge2.0-0t64 \
  libatspi2.0-0t64 \
  libxdamage1 \
  libxkbcommon0 \
  libasound2t64
```

The `t64` names apply to Debian 13; older Debian and Ubuntu releases may use package names without
that suffix. Copy the current executable path from `puppeteer browsers list`, then check for
unresolved libraries:

```bash
browser_path=/path/reported/by/puppeteer/chrome-headless-shell
ldd "${browser_path}" | awk '/not found/ {print}'
```

No output means all directly linked libraries were resolved. Do not hard-code the versioned cache
path in automation because it changes when Puppeteer is upgraded.

## 4. Verify the installation

Create a small standalone Mermaid source in a temporary directory:

```bash
mkdir -p /tmp/mermaid-smoke-test
printf '%s\n' 'flowchart LR' '    A[Source] --> B[Rendered output]' \
  > /tmp/mermaid-smoke-test/test.mmd
```

Render it to SVG:

```bash
mmdc \
  --input /tmp/mermaid-smoke-test/test.mmd \
  --output /tmp/mermaid-smoke-test/test.svg
```

Verify that the output exists and is nonempty:

```bash
test -s /tmp/mermaid-smoke-test/test.svg \
  && echo "Mermaid CLI installation succeeded"
```

For normal work, render a standalone `.mmd` file like this:

```bash
mmdc --input architecture.mmd --output architecture.svg
```

Mermaid CLI can also extract and render fenced `mermaid` blocks from Markdown:

```bash
mkdir -p exports
mmdc \
  --input architecture.md \
  --output exports/architecture-rendered.md \
  --artefacts exports \
  --outputFormat svg
```

### Verify every Mermaid-bearing Markdown file

For a repository-wide check, discover only Markdown files containing Mermaid fences and render
them into a temporary directory. Run this block in a dedicated shell or script because its final
`exit` returns the combined result:

````bash
verify_dir=$(mktemp -d /tmp/mermaid-verify.XXXXXX)
verification_failed=0

while IFS= read -r source_file; do
  relative_file=${source_file#./}
  output_file="${verify_dir}/${relative_file}"
  error_file="${verify_dir}/${relative_file//\//_}.error.log"

  mkdir -p "${output_file%/*}"
  if mmdc --quiet --input "${source_file}" --output "${output_file}" 2>"${error_file}"; then
    printf 'PASS %s\n' "${source_file}"
    rm -f "${error_file}"
  else
    printf 'FAIL %s\n' "${source_file}" >&2
    sed -n '1,200p' "${error_file}" >&2
    verification_failed=1
  fi
done < <(rg -l '^```mermaid$' --glob '*.md' . | sort)

printf 'Rendered output: %s\n' "${verify_dir}"
exit "${verification_failed}"
````

If `rg` is unavailable, use this discovery command in place of the process substitution above:

````bash
find . -type f -name '*.md' -exec grep -l '^```mermaid$' {} + | sort
````

Inspect the printed temporary directory, then remove that exact directory when it is no longer
needed. Resolve the path before removing it; do not use a broad wildcard or recursively remove
`/tmp` itself.

## 5. Install and run the optional linter

The linter checks Mermaid syntax without launching Chromium. Select the published scoped package
explicitly with `npx`:

```bash
npx --yes --package @mermaid-lint/cli mermaid-lint architecture.md
```

A successful check exits with status zero.

For repeatable offline or CI use, install it in the project and invoke the locked version:

```bash
npm install --save-dev @mermaid-lint/cli
npx mermaid-lint architecture.md
```

Linting checks source structure, not visual layout. Render important diagrams as well to inspect
text wrapping, link placement, fonts, colors, and clipping.

## 6. Optional emoji-font support

Mermaid CLI renders through a Chromium-based browser. Install an emoji font if exported diagrams
show empty boxes in place of Unicode icons:

```bash
sudo apt update
sudo apt install fonts-noto-color-emoji fontconfig
fc-cache -f -v
```

Confirm that Fontconfig can find it:

```bash
fc-match 'Noto Color Emoji'
fc-match -s emoji | head
```

Restart any persistent Chromium or Mermaid CLI process and render the diagram again. Emoji style
can still differ across operating systems and browser versions.

## Troubleshooting

### `nvm: command not found`

Open a new terminal. If the problem remains, load `nvm` explicitly:

```bash
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
```

Then run `command -v nvm`. Check that the installer added equivalent lines to the Bash startup
file used by the account.

### `mmdc: command not found`

Confirm the expected Node.js version is active, then reinstall the global package for that version:

```bash
nvm use 24
npm install --global @mermaid-js/mermaid-cli
command -v mmdc
```

### Chromium fails to start

Mermaid CLI depends on Puppeteer and a Chromium-based browser. Read the full error first; missing
shared libraries, a blocked browser download, and an operating-system sandbox failure require
different fixes.

In a trusted, isolated environment only, a Puppeteer configuration can disable the Chromium
sandbox:

```json
{
  "args": ["--no-sandbox", "--disable-setuid-sandbox"]
}
```

Save that JSON as `puppeteer-config.json`, then run:

```bash
mmdc \
  --input architecture.mmd \
  --output architecture.svg \
  --puppeteerConfigFile puppeteer-config.json
```

Disabling Chromium's sandbox reduces process isolation. Do not make this the default on a shared or
Internet-facing system, and render only trusted Mermaid source with this workaround.

If the error says `Could not find chrome-headless-shell`, install Puppeteer's compatible browser as
described above. If the browser exists but reports a missing shared library, use `ldd` on the
executable and install the corresponding packages from the operating system's approved
repositories. A sandbox error such as `Operation not permitted` is different: prefer rendering as
an ordinary user on a host where Chromium's sandbox can operate, or use the reviewed escape
mechanism supplied by the surrounding automation platform.

### Use an existing system Chromium as a fallback

If downloading Puppeteer's browser is prohibited, install Chromium from the approved operating
system repository and point Puppeteer to it:

```bash
sudo apt update
sudo apt install chromium
command -v chromium
```

Create a configuration containing the path returned by `command -v`:

```json
{
  "executablePath": "/usr/bin/chromium"
}
```

Then pass it to Mermaid CLI:

```bash
mmdc \
  --input architecture.mmd \
  --output exports/architecture.svg \
  --puppeteerConfigFile puppeteer-config.json
```

Puppeteer guarantees compatibility with its expected bundled browser, so a system Chromium is a
fallback rather than the preferred configuration.

### Rendering works for `.mmd` but fails for Markdown

Ensure each embedded diagram uses an exact Mermaid fence and that Markdown input produces a
Markdown output filename:

````markdown
```mermaid
flowchart LR
    A --> B
```
````

```bash
mmdc --input architecture.md --output /tmp/architecture-rendered.md
```

### An upgrade leaves the browser incompatible

After upgrading Mermaid CLI, inspect the installed versions and reinstall the browser expected by
the bundled Puppeteer release:

```bash
mmdc --version
node -p "require('$(npm root --global)/@mermaid-js/mermaid-cli/node_modules/puppeteer/package.json').version"

puppeteer_bin="$(npm root --global)/@mermaid-js/mermaid-cli/node_modules/.bin/puppeteer"
"${puppeteer_bin}" browsers install chrome-headless-shell
```

### npm reports permissions errors

Do not work around permissions errors with `sudo npm`. Confirm that the `node` and `npm` commands
come from the active `nvm` installation:

```bash
command -v node
command -v npm
nvm current
```

Reload `nvm`, select Node.js 24, and retry the install as the normal user.

## Updating or removing the tools

Update the globally installed CLI for the active Node.js version:

```bash
npm update --global @mermaid-js/mermaid-cli
```

Remove it:

```bash
npm uninstall --global @mermaid-js/mermaid-cli
```

List installed Node.js versions or temporarily return to the operating system's Node.js:

```bash
nvm ls
nvm use system
```

## Security and maintenance

- Run Mermaid CLI and Puppeteer's browser installer as an unprivileged user.
- Treat npm packages and downloaded browser binaries as executable supply-chain dependencies. Pin
  versions and review lock-file changes when reproducibility matters.
- Use temporary output directories for validation so generated images and rewritten Markdown do
  not clutter the repository.
- Treat Mermaid source and generated SVG from untrusted repositories as untrusted content. SVG can
  contain links or other active content; review it before publishing or opening it in a privileged
  context.
- Re-run linting and visual rendering whenever diagram source or the Mermaid CLI version changes.

## Further reading

- [Mermaid CLI repository and usage](https://github.com/mermaid-js/mermaid-cli)
- [nvm installation and usage](https://github.com/nvm-sh/nvm)
- [Mermaid documentation](https://mermaid.js.org/)
- [Diagram authoring and export reference](mermaid-reference.md)
