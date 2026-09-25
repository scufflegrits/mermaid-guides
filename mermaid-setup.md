# Mermaid CLI setup

This guide installs Mermaid CLI (`mmdc`) through npm and configures the headless browser it needs to validate and render the project’s `architecture-*.md` diagrams.

Mermaid CLI uses Puppeteer and a Chromium-family browser. Installing the npm package alone may provide `mmdc` without downloading the browser, which produces an error such as:

```text
Error: Could not find chrome-headless-shell (...)
```

## 1. Install Node.js and npm

Check whether they are already installed:

```bash
node --version
npm --version
```

On Debian, install the distribution packages if needed:

```bash
sudo apt-get update
sudo apt-get install -y nodejs npm
```

Confirm the versions again after installation. If Mermaid CLI rejects Debian’s Node.js version, install a currently supported Node.js release using the organization’s approved package source or version manager rather than mixing unreviewed repositories into a production control node.

## 2. Install Mermaid CLI with npm

### Option A: global installation

This makes `mmdc` available system-wide:

```bash
sudo npm install --global @mermaid-js/mermaid-cli
```

Verify it:

```bash
command -v mmdc
mmdc --version
```

The current installation on this control node is under:

```text
/usr/local/lib/node_modules/@mermaid-js/mermaid-cli
```

### Option B: project-local installation

Use this when the project should pin its own Mermaid CLI version instead of relying on global state:

```bash
npm install --save-dev @mermaid-js/mermaid-cli
npx mmdc --version
```

This creates or updates `package.json`, `package-lock.json`, and `node_modules/`. Commit the package manifest and lock file if Mermaid is intended to be a reproducible project dependency; normally do not commit `node_modules/`.

Use `npx mmdc` instead of `mmdc` for the project-local installation in the examples below.

## 3. Install Puppeteer’s compatible headless browser

The preferred approach is to let the Puppeteer version bundled with Mermaid CLI install the exact Chrome Headless Shell release it expects.

For the global installation used on this machine:

```bash
/usr/local/lib/node_modules/@mermaid-js/mermaid-cli/node_modules/.bin/puppeteer \
  browsers install chrome-headless-shell
```

For a project-local installation:

```bash
./node_modules/.bin/puppeteer browsers install chrome-headless-shell
```

Important:

- Run the browser-install command as the same unprivileged account that will run `mmdc`.
- Do not run this command with `sudo`. Puppeteer normally stores its browser in the invoking user’s cache, such as `/home/sysadmin/.cache/puppeteer`; a browser downloaded into root’s cache will not resolve the original user’s error.
- The download requires internet access and is large. Use an approved network path and account for the cache in backup/cleanup policies.
- If the Mermaid CLI package is upgraded and Puppeteer requests a different browser version, run the browser-install command again as the Mermaid user.

List installed Puppeteer browsers:

```bash
/usr/local/lib/node_modules/@mermaid-js/mermaid-cli/node_modules/.bin/puppeteer \
  browsers list
```

### Debian 13 browser runtime libraries

Chrome Headless Shell is a downloaded executable, but it still relies on
shared libraries supplied by Debian. On a minimal Debian 13 control node,
install the required runtime packages with:

```bash
sudo apt-get update
sudo apt-get install -y \
  libnspr4 \
  libnss3 \
  libatk1.0-0t64 \
  libatk-bridge2.0-0t64 \
  libatspi2.0-0t64 \
  libxdamage1 \
  libxkbcommon0 \
  libasound2t64
```

The `t64` package names are the Debian 13 names. Older Debian or Ubuntu
releases may use names without the `t64` suffix.

Confirm that the browser has no unresolved libraries:

```bash
browser_path=/home/sysadmin/.cache/puppeteer/chrome-headless-shell/linux-152.0.7977.54/chrome-headless-shell-linux64/chrome-headless-shell
ldd "${browser_path}" | awk '/not found/ {print}'
```

No output from the `awk` command means every directly linked shared library
was resolved. The browser version embedded in this example changes when
Puppeteer is upgraded; use the path printed by the browser-install command
or `puppeteer browsers list` rather than assuming this exact version forever.

## 4. Test Mermaid rendering

Create a small test definition:

```bash
printf '%s\n' 'flowchart LR' '    A[Source] --> B[Rendered diagram]' > /tmp/mermaid-test.mmd
mmdc -i /tmp/mermaid-test.mmd -o /tmp/mermaid-test.svg
test -s /tmp/mermaid-test.svg
```

Render a project Markdown document. Mermaid CLI extracts every fenced `mermaid` block and rewrites the output Markdown to reference generated diagram artifacts:

```bash
mkdir -p /tmp/mermaid-render
mmdc \
  -i architecture-inventory-group-hierarchy.md \
  -o /tmp/mermaid-render/architecture-inventory-group-hierarchy.md
```

Validate all architecture documents without writing generated assets into the repository:

```bash
render_dir=$(mktemp -d /tmp/ansible-mermaid-check.XXXXXX)

for source_file in architecture-*.md; do
  echo "Rendering ${source_file}"
  mmdc \
    -i "${source_file}" \
    -o "${render_dir}/${source_file}"
done

echo "Rendered output: ${render_dir}"
```

Any Mermaid parse error causes `mmdc` to return a nonzero status and identify the failing diagram.

## System administrator verification procedure

Use this procedure to verify Markdown documents containing fenced Mermaid
code without modifying the source files or leaving generated artifacts in the
repository.

### 1. Confirm the tooling and browser

```bash
command -v node
command -v npm
command -v mmdc
mmdc --version

/usr/local/lib/node_modules/@mermaid-js/mermaid-cli/node_modules/.bin/puppeteer \
  browsers list
```

Confirm that `mmdc` reports a version and that Puppeteer lists an installed
`chrome-headless-shell` browser.

### 2. Confirm that browser libraries resolve

Copy the current browser path from `puppeteer browsers list`, then check it
with `ldd`:

```bash
browser_path=/home/sysadmin/.cache/puppeteer/chrome-headless-shell/linux-152.0.7977.54/chrome-headless-shell-linux64/chrome-headless-shell

ldd "${browser_path}" | awk '/not found/ {print}'
```

The command should produce no output. If it lists missing libraries, install
the corresponding Debian packages before continuing. The versioned browser
path above is only an example; use the path installed on the system being
checked.

### 3. Identify Markdown files containing Mermaid

From the repository root:

```bash
rg -l '^```mermaid$' --glob '*.md' . | sort
```

This avoids treating ordinary Markdown documents as diagram inputs. If `rg`
is unavailable, use:

```bash
find . -type f -name '*.md' -exec grep -l '^```mermaid$' {} + | sort
```

### 4. Verify one Markdown file

Create a temporary output directory and compile the file:

```bash
verify_dir=$(mktemp -d /tmp/mermaid-verify.XXXXXX)

mmdc \
  -i architecture-inventory-group-hierarchy.md \
  -o "${verify_dir}/architecture-inventory-group-hierarchy.md"

echo "Rendered output: ${verify_dir}"
```

Success criteria:

- `mmdc` exits with status 0.
- The output Markdown exists.
- One generated image exists for each Mermaid block in the source document.
- No parse, browser, or resource-loading errors appear on stderr.

Inspect the exit status immediately when scripting interactively:

```bash
echo $?
```

A value of `0` means the preceding command succeeded. Any other value means
the document was not successfully verified.

### 5. Verify every Mermaid Markdown file

The following script discovers Mermaid-bearing Markdown files, renders each
one into a temporary directory, reports every result, and returns a nonzero
status if any file fails:

```bash
verify_dir=$(mktemp -d /tmp/mermaid-verify.XXXXXX)
verification_failed=0

while IFS= read -r source_file; do
  relative_file=${source_file#./}
  output_file="${verify_dir}/${relative_file}"
  output_parent=${output_file%/*}
  error_file="${verify_dir}/${relative_file//\//_}.error.log"

  mkdir -p "${output_parent}"

  if mmdc -q -i "${source_file}" -o "${output_file}" 2>"${error_file}"; then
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
```

Run the block in a dedicated shell or script because its final `exit` closes
the current shell. To keep an interactive shell open, replace the final line
with:

```bash
test "${verification_failed}" -eq 0
```

### 6. Review generated output

Compilation proves that Mermaid accepted the syntax, but it does not prove
that the result is easy to read or architecturally correct. Review the
generated SVG or PNG artifacts for:

- clipped or overlapping labels;
- excessively dense edge crossings;
- unreadable colors in light and dark viewers;
- unexpected subgraph placement;
- missing nodes or misleading edge direction;
- secret values or sensitive infrastructure details that should not be
  published.

Also compare the diagram against the referenced configuration, inventory,
playbooks, and scripts. A syntactically valid diagram can still describe the
system incorrectly.

### 7. Clean up verification artifacts

After reviewing the generated files, remove the specific temporary directory
printed by the verification command:

```bash
rm -r -- /tmp/mermaid-verify.REPLACE_WITH_ACTUAL_SUFFIX
```

Resolve and inspect the exact path before running the cleanup command. Do not
use a broad wildcard or recursively remove `/tmp` itself.

### Restricted or sandboxed environments

Chrome Headless Shell may fail inside a restricted container or automation
sandbox with an error similar to:

```text
FATAL: content/browser/sandbox_host_linux.cc:41
shutdown: Operation not permitted
```

This can occur even when all libraries and the browser are installed. Prefer
running `mmdc` as an ordinary user in a host environment where Chrome's
sandbox can operate normally. If an automation platform offers a reviewed
mechanism to run the renderer outside its restricted command sandbox, use
that mechanism only for the rendering command.

Avoid permanently configuring `--no-sandbox`. If it is unavoidable in an
already isolated build container, document the risk, apply it only through a
temporary Puppeteer configuration, and never use that weakened browser to
process untrusted diagrams or web content.

## 5. Alternative: use an existing system Chromium

If downloading Puppeteer’s browser is not permitted, Mermaid CLI can be pointed at an already installed Chrome or Chromium executable. Puppeteer only guarantees compatibility with its expected bundled browser, so this is a fallback rather than the preferred configuration.

Install Chromium from the approved Debian repository:

```bash
sudo apt-get update
sudo apt-get install -y chromium
command -v chromium
```

Create a Puppeteer configuration file outside the repository unless the setting is intentionally project-wide:

```bash
printf '%s\n' \
  '{' \
  '  "executablePath": "/usr/bin/chromium"' \
  '}' > /tmp/mermaid-puppeteer-config.json
```

Use it when rendering:

```bash
mmdc \
  --puppeteerConfigFile /tmp/mermaid-puppeteer-config.json \
  -i architecture-inventory-group-hierarchy.md \
  -o /tmp/architecture-inventory-group-hierarchy.md
```

## Troubleshooting

### `Could not find chrome-headless-shell`

Install the browser with the Puppeteer executable bundled with the same Mermaid CLI installation, as shown in step 3. Confirm that the browser was installed under the cache of the user running `mmdc`.

### `mmdc: command not found`

Check npm’s global prefix and executable directory:

```bash
npm prefix --global
npm bin --global 2>/dev/null || true
```

For a local install, use:

```bash
npx mmdc --version
```

### Browser launches but reports missing shared libraries

Inspect the browser executable reported by Puppeteer and install the missing runtime libraries from the approved Debian repositories. Avoid copying libraries from another distribution or bypassing dependency checks.

### Browser sandbox error

Run `mmdc` as an ordinary user. Do not disable Chromium’s sandbox as the first fix. A `--no-sandbox` Puppeteer configuration weakens isolation and should only be used in a separately constrained environment after documenting and accepting the risk.

### Rendering works for `.mmd` but fails for Markdown

Ensure each diagram uses an exact fenced block:

````markdown
```mermaid
flowchart LR
    A --> B
```
````

Also confirm the output filename ends in `.md` when the input is Markdown.

### Upgrade leaves the browser incompatible

Check the installed versions and reinstall the browser expected by the upgraded package:

```bash
mmdc --version
node -p "require('/usr/local/lib/node_modules/@mermaid-js/mermaid-cli/node_modules/puppeteer/package.json').version"

/usr/local/lib/node_modules/@mermaid-js/mermaid-cli/node_modules/.bin/puppeteer \
  browsers install chrome-headless-shell
```

## Security and maintenance notes

- Treat npm packages and browser binaries as executable supply-chain artifacts. Pin versions where reproducibility matters and review package-lock changes.
- Avoid running Mermaid rendering as root.
- Generated SVG can contain links or other active content. Treat diagrams from untrusted repositories as untrusted input and review them before publishing.
- Keep rendered output in a temporary directory when the goal is syntax validation, preventing generated images and rewritten Markdown from cluttering the repository.
- Re-run diagram validation whenever architecture Markdown or Mermaid CLI is upgraded.

## References

- [Mermaid CLI repository and npm usage](https://github.com/mermaid-js/mermaid-cli)
- [Mermaid CLI with an existing Chromium installation](https://github.com/mermaid-js/mermaid-cli/blob/master/docs/already-installed-chromium.md)
- [Puppeteer installation and browser downloads](https://pptr.dev/guides/installation)
- [Puppeteer configuration](https://pptr.dev/guides/configuration)
