# Mermaid code conventions

Use these conventions for new diagrams in this collection, whether written by hand
or generated with assistance. They are authoring conventions, not additional Mermaid
syntax rules. Existing diagrams and historical lessons may use older names and older
formatting; preserve them unless a rename or reformat is part of the requested change.

## For AI agents: verify before you deliver

This guide is also given to AI agents that create or edit Mermaid diagrams. If you
are one, follow the rest of the guide as written, and add these steps. You may be
running in a chat on a web page, in a desktop app on Windows, macOS, or Linux, or in
a terminal, so first work out what you can actually run. Nothing in this guide
requires `mmdc` (mermaid-cli); it is one optional renderer among several.

### 1. Find out what you can run

| Where you are | What you can do |
| -- | -- |
| Chat or web page with no code execution | Nothing renders. Check the source by hand against [review before sharing](#review-before-sharing), deliver it, and say it is unrendered. Suggest the reader paste it into the [render-check page](#appendix-portable-render-check-page) or the Mermaid Live Editor. |
| Interface that previews Mermaid for you | The preview is one renderer with its own Mermaid version. Look at it, and report it by name and the version an `info` block shows. |
| Anything with a browser (desktop, or a headless browser you can drive) | Open the [render-check page](#appendix-portable-render-check-page) and check every changed block, under both layouts when the diagram sets one. |
| Shell with Node.js or Docker | Optionally render PNG files with mermaid-cli without installing it; see [optional: mermaid-cli](#optional-mermaid-cli-mmdc). |
| Sandbox that runs code but has no browser or network | Use a renderer that is already present; otherwise [parse and say so](#4-if-you-cannot-render-parse-and-say-so). |

A browser and network access to `cdn.jsdelivr.net` are enough for the render-check
page. `mmdc` is optional: if you want it, check with `mmdc --version` (npm installs
`mmdc.cmd` on Windows), or run it without installing through `npx` or Docker.

A diagram you have not rendered is unverified, however correct the source looks.
Record which renderer ran and its Mermaid version; see
[renderer identity and evidence](#renderer-identity-and-evidence).

### 2. Render every block you changed

Use the first of these you can run, and name it in your report:

1. **[Render-check page](#appendix-portable-render-check-page).** A single HTML
   file that loads a pinned Mermaid from jsDelivr. It parses and renders every
   `mermaid` block of a pasted or opened Markdown file, can re-render each block
   with its own `layout` set to `elk` and to `dagre`, shows parse errors, counts
   edge crossings, edges through nodes, and edges through subgraph titles, and
   offers each SVG for download. Open it with `?github=1` to load the Mermaid
   version GitHub ran when this guide was tested (12.3.0, with ELK). Any current browser on any operating system will
   do; nothing is installed.
1. **[Mermaid Live Editor](https://mermaid.live).** Paste one block. It runs a
   current Mermaid; render `info` to record which one. The diagram is encoded in
   the page URL, so do not paste anything sensitive.
1. **The target viewer:** VS Code 1.121 or later (its built-in Markdown preview
   renders Mermaid; older versions need the `bierner.markdown-mermaid`
   extension), GitHub, or GitLab. Always do this last for the copy you deliver,
   and record its `info` version. GitHub drew `layout: elk` with ELK in
   December 2026 (see [layout engine](#layout-engine-elk-or-dagre)).
1. **[mermaid-cli](#optional-mermaid-cli-mmdc)**, when you need PNG files without
   a browser window.

#### Lint only, by choice

Rendering is the costly part of the workflow for an agent: a browser, a render
per engine, and screenshots to read. Some users would rather spend those
tokens themselves, by looking at the diagram in the viewer they will use. The
standard allows that as lint-only mode (MMD-VER-01): the agent still writes from
the template, lints until no MUST finding is left, and reviews meaning against
the source of truth, which together cover most rules (35 of 65 are checked by
the linter alone, and 20 by review). What it cannot know is how the drawing
came out: crossings, edges through nodes or titles, labels off the card or
over each other, and collapsed or detached self-loops. Those go to the user as
a checklist, and the report says first that nothing was rendered. The same mode
covers a machine with no browser, where no Mermaid parser can run either.

#### Errors that exit 0

`mmdc` 12.0.0 (Mermaid 12.2.0) rendered a state diagram under ELK, printed
`Error: <rect> attribute height: A negative value is not valid. ("-30")`, wrote the
PNG, and exited 0. The image looked plausible but one composite state's box was
missing and its states floated loose. The render-check page flags the same symptom
(a negative `width` or `height` attribute in the SVG) as `CHECK`; the mmdc script
below counts any printed line containing `error` as a failure. In a browser, also
glance at the developer console, where such errors are printed rather than thrown.
Open the drawing of every block marked `CHECK`; never accept a render because a
file exists or an exit code is 0.

Render on the canvas color the reader will see: `white` for the default light
palette, and also `#0d1117` (GitHub dark) for any diagram that may be read on a
dark page. Use a dark color such as `#0b1120` only for a diagram that uses the
[dark opt-in palette](#choosing-a-palette). The render-check page has a Canvas
field for this; with mmdc use `-b`. If you can view images, look at each drawing;
reading the SVG text is not a visual check. If you cannot view images, say that
the layout was not inspected.

If a diagram contains emoji, the drawing uses the fonts of the machine that
renders it. Check that an emoji font is present first: `fc-list | grep -i emoji`
on Linux; Windows 11 (Segoe UI Emoji) and macOS (Apple Color Emoji) ship one.
Without a font, report the emoji as unverified: the drawing will show fallback
symbols or empty boxes that most readers will not see.

**SVG for checks, PNG for looking.** Each format has a job:

| Format | Use it for |
| -- | -- |
| SVG | Text checks: edge styles, `themeCSS` rules, canvas color, measured positions. Also a deliverable for browser-based destinations. |
| PNG or screenshot | Looking at the drawing. Most agent image viewers accept PNG, not SVG. Also the deliverable for destinations that are not browsers (Word, slides, some wikis). |

The Markdown block is the deliverable; rendered files are review artifacts unless
the user asked for an image. For a requested image, deliver an SVG to web pages
(the render-check page's SVG link, the Live Editor's export, or mmdc). Deliver a
PNG made by a browser-based renderer to everything else: the Live Editor's PNG
export, a browser screenshot, or mmdc at `-s 2` to `-s 4`.

**Never convert the SVG to PNG with a non-browser tool.** Mermaid draws labels as
HTML inside `<foreignObject>` elements and lays them out using a browser's font
measurements. Converting the starter template's SVG with `cairosvg` produced every
box and line but none of the 19 labels, and lost the canvas color; ImageMagick 6
refused the file. Turning off `htmlLabels` brought the text back as SVG `<text>`,
but the words overlapped and spilled out of their boxes. Treat `rsvg-convert`,
Inkscape, ImageMagick, and other non-browser converters as unreliable for Mermaid
output, and the same for previewing an SVG in a tool that is not a browser.

**Every Mermaid render is a browser render.** mmdc drives Chromium through
Puppeteer, and the Live Editor, the render-check page, and the VS Code and GitHub
previews all run Mermaid in a browser. Results differ by Mermaid version, fonts,
and host CSS, not by whether a CLI was used, so report each renderer by name and
Mermaid version. Screenshotting a browser-rendered SVG is fine; converting it with
a non-browser tool is not.

#### Optional: mermaid-cli (mmdc)

mermaid-cli is not required. Without installing it, run it through `npx` (needs
Node.js; Mermaid 12 needs Node.js 22.12 or newer):

```text
npx -p @mermaid-js/mermaid-cli@12.2.0 mmdc -i block-1.mmd -o block-1.png -s 2 -b white
```

or through Docker, which brings its own browser:

```text
docker run --rm -u "$(id -u):$(id -g)" -v "$PWD:/data" minlag/mermaid-cli -i block-1.mmd -o block-1.png -s 2 -b white
```

With Podman, use `--userns keep-id --user ${UID}` and add `:z` to the volume. Pin
the CLI version and record the Mermaid version it resolves to. To drive a local
`mmdc` over a whole Markdown file, save this script and run it with Python 3
(`python3` on Linux and macOS, `py` on Windows). It extracts each Mermaid block into
its own `.mmd` file, so every output maps to one block, then renders an SVG for the
checks in [verifying a render](#verify-a-render) and a PNG to look at:

````python
"""Render every mermaid block in a Markdown file with mmdc (optional tool).

Usage: python render_blocks.py diagram.md [background] [puppeteer-config.json]
Needs mmdc on PATH. Works on Linux, macOS, and Windows.
Prints the output folder and one line per block.
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

source = Path(sys.argv[1])
background = sys.argv[2] if len(sys.argv) > 2 else 'white'
puppeteer = sys.argv[3] if len(sys.argv) > 3 else None

mmdc = shutil.which('mmdc')  # finds mmdc.cmd on Windows too
if not mmdc:
    sys.exit('mmdc not found: use the render-check page, npx, or Docker instead')

out = Path(tempfile.mkdtemp(prefix='mermaid-review-'))
version = subprocess.run([mmdc, '--version'], capture_output=True, text=True).stdout.strip()
print(f'mmdc {version}; output in {out}')

text = source.read_text(encoding='utf-8')
blocks = re.findall(r'^```mermaid\n(.*?)^```', text, re.S | re.M)
if not blocks:
    sys.exit('No Mermaid blocks found')
failures = 0
for i, block in enumerate(blocks, 1):
    mmd = out / f'block-{i}.mmd'
    mmd.write_text(block, encoding='utf-8')
    for ext, extra in (('svg', []), ('png', ['-s', '2'])):
        cmd = [mmdc, '-i', str(mmd), '-o', str(mmd.with_suffix('.' + ext)), '-b', background, *extra]
        if puppeteer:
            cmd += ['-p', puppeteer]
        result = subprocess.run(cmd, capture_output=True, text=True)
        # An exit code of 0 is not enough: mmdc can print a browser error,
        # write the image, and still exit 0 (see "Errors that exit 0" above).
        errors = [line for line in (result.stdout + result.stderr).splitlines() if 'error' in line.lower()]
        if result.returncode != 0:
            status = 'FAILED: ' + (errors or result.stderr.strip().splitlines() or ['no output'])[0]
        elif errors:
            status = 'CHECK, exit 0 but printed: ' + errors[0]
        else:
            status = 'ok'
        print(f'block {i} {ext}: {status}')
        failures += result.returncode != 0 or bool(errors)
sys.exit(1 if failures else 0)
````

### 3. If mmdc is installed but will not start

You do not need to fix it: use the [render-check page](#appendix-portable-render-check-page)
or the Docker image instead. Do not stop at a parse check while a browser is
available. If you do want a local `mmdc`, it drives a headless Chrome that it may
also need to download (`npx puppeteer browsers install chrome-headless-shell`).
Common failures:

- **Chrome refuses to start as root** (Linux containers). Pass a Puppeteer config,
  the script's third argument, containing `{"args": ["--no-sandbox"]}`.
- **The browser download is blocked, but a browser is installed.** Point the same
  config at it with `"executablePath": "<path to chrome, chromium, msedge, or brave>"`,
  for example `/usr/bin/chromium` on Debian or
  `C:\Program Files\Google\Chrome\Application\chrome.exe` on Windows.
- **Several `mmdc` versions are present.** A global install and a project install
  can differ by a major version. Record the one you actually ran and the Mermaid
  library it resolved to (`node_modules/mermaid/package.json` inside the CLI's
  install folder); in the r1.0.9 tests, `mmdc` 12.0.0 resolved to Mermaid 12.2.0.
- **`-w` / `--width` is rejected.** `mmdc` 12.0.0 reports `unknown option '-w'`.
  Use `-s` (scale) for a sharper PNG, or `--size` for a maximum width or height.

### 4. If you cannot render, parse and say so

If no browser and no renderer can run, check syntax only. The render-check page
already reports parse failures in its `FAILED` line. Without a browser, Mermaid's
own parser also runs in Node.js (22.12 or newer for Mermaid 12). It catches syntax
errors and returns the configuration it read, which exposes a dropped setting such
as an unquoted hex color. After `npm install mermaid@12.2.0 jsdom`, save this as
`parse.mjs` and run `node parse.mjs block-1.mmd block-2.mmd`:

```javascript
import { JSDOM } from 'jsdom';
import fs from 'fs';
const dom = new JSDOM('<!doctype html><body></body>');
globalThis.window = dom.window;
globalThis.document = dom.window.document;
const mermaid = (await import('mermaid')).default;
mermaid.initialize({ startOnLoad: false });
let failed = false;
for (const f of process.argv.slice(2)) {
  try {
    const r = await mermaid.parse(fs.readFileSync(f, 'utf8'));
    console.log(f, 'PARSED', JSON.stringify(r?.config ?? {}));
  } catch (e) {
    failed = true;
    console.log(f, 'FAILED', e.message.split('\n').slice(0, 3).join(' | '));
  }
}
process.exitCode = failed ? 1 : 0;
```

A parse proves only that the syntax was accepted. It does not check layout,
containment, styles, or contrast, so never report it as a render. (This script was
written for Mermaid 11; it has not been re-run against Mermaid 12 with jsdom.)

### 5. Report what you verified

End with what ran, which blocks were rendered, previewed, parsed, or only read,
which checks passed, and what you could not check. For example: "Rendered both
blocks on the render-check page with Mermaid 12.2.0 and in GitHub mode, as written
(ELK) and forced to dagre, with no crossings or title hits, and looked at each drawing on white and on
`#0d1117`; edge styles confirmed in the downloaded SVG; not checked in the GitHub
preview itself."

### 6. Do not widen the change

Apply these conventions to what you create or were asked to edit. Leave older class
names, init directives, and formatting in untouched diagrams alone, and mention them
instead of converting them.

## Naming

Mermaid IDs are references to drawing elements, not program variables. Keep the ID
stable when changing a displayed label, device model, address, or course title.

**Use descriptive, stable IDs instead of numeric or position-based references.**
Name nodes, subgraphs, and explicitly referenced edges for their role or meaning,
not their declaration order. Prefer `VALIDATE_REQUEST` over `1` or `node1`, and
`edge_api_database_query` over `edge1`. Keep references tied to those IDs when
reordering or inserting elements. Meaningful numbers remain valid, such as
`SITE_A_SW_01` for one of several switches; this is not a ban on digits in IDs or
numbers in displayed labels. Apply this convention wherever the diagram type
supports explicit IDs.

For flowchart edge styling, assign a descriptive edge ID and apply a named class
to it instead of using a numeric `linkStyle` index. For example, declare
`API edge_api_database_query@--> DATABASE`, then apply
`class edge_api_database_query edgeData` with a corresponding `classDef edgeData`.
Numeric `linkStyle` indexes refer to edge declaration order, so inserting or
reordering edges can silently move a style to the wrong connection.
`linkStyle default` remains appropriate for a shared baseline. If the target
renderer does not support edge IDs, document that compatibility constraint and
verify any required numeric indexes after every edge insertion, deletion, or
reorder. Edge IDs need Mermaid 11.5.0 or later: in r1.1.3 tests, 11.0.0 through
11.4.0 and 10.9.6 rejected the whole diagram with a parse error, and 11.5.0
applied the edge class. Check an unfamiliar viewer's version with an `info`
block. Some online editors keep showing the last diagram that rendered after a
parse error, so a stale drawing can look like a successful render; look for the
error message, not just a picture. See the official [flowchart edge ID syntax](https://mermaid.js.org/syntax/flowchart.html#attaching-an-id-to-edges).

| Element | Convention | Example |
| -- | -- | -- |
| Node ID | Uppercase words separated by underscores; scope, role, then optional number | `SITE_A_SW_01`, `SITE_A_RTR_01`, `TRAINING_COURSE_01` |
| Annotation node ID | Uppercase purpose prefix, then the item it describes | `LEGEND_WILD_CARD`, `RULE_TIEBREAKERS` |
| Subgraph ID | `SG_` followed by an uppercase descriptive scope | `SG_SITE_A`, `SG_TRAINING`, `SG_LEGEND` |
| Edge ID | `edge_` followed by lowercase endpoint roles and optional purpose | `edge_site_a_sw_rtr_data` |
| Invisible layout edge | `layout_` followed by its endpoint roles | `layout_course_01_03` |
| Node role class | `node` followed by a descriptive role in camelCase | `nodeNetwork`, `nodeServer`, `nodeNote` |
| Node status class | `state` followed by a status in camelCase | `statePending`, `stateUnavailable` |
| Edge class | `edge` followed by the connection meaning in camelCase | `edgeData`, `edgeManagement`, `edgeEncrypted` |
| Subgraph class | `group` followed by the grouping role in camelCase | `groupSite`, `groupStage`, `groupWrapper` |
| Layout class | Use `layoutOnly` for invisible layout helpers | `class layout_course_01_03 layoutOnly` |

Use ASCII letters, digits, and underscores for IDs, beginning with a letter.
Avoid bare `end` and punctuation-heavy IDs even where a particular parser accepts
them. Put spaces, Unicode symbols, addresses, and human-readable punctuation in
quoted labels. These conservative choices make IDs easier to search and rename.
They also keep edge IDs valid in Mermaid 12.3.0 and later, which rejects
`[ ] ( ) { } |` in them.

- Keep node, subgraph, and edge IDs distinct within a Mermaid block. Class names
  use their own prefixes so their purpose is obvious during review.
- Reuse the same ID for the same entity across related views when practical;
  each block still needs its own declarations and styles.
- Prefer meaningful scope names over unexplained abbreviations. Familiar roles
  such as `SW`, `RTR`, and `FW` are fine when the displayed labels explain them.
- Add a purpose suffix when two connections share endpoints, such as `_data`
  and `_management`. Use `_01`, `_02` for repeated peers consistently.
- Name edges that need styling or another explicit reference. Ordinary edges
  need not acquire IDs merely to satisfy the naming table.
- Give legend swatches and rules or note cards a purpose prefix (`LEGEND_`,
  `RULE_`, `NOTE_`) so they are never mistaken for entities in the drawing.
- Rename an ID with a script that skips quoted labels, not with a plain
  find-and-replace, which can also rewrite label and title text. See
  [renaming an ID](#rename-an-id).

## Source organization

Use this order within each Mermaid block:

1. YAML front matter with the diagram's configuration. It must be the first line.
1. A header comment saying what the diagram shows and, for a diagram that is
   edited repeatedly, how to update it (for example, how to record a result).
1. The diagram declaration and direction. Use `flowchart TB` unless the diagram
   is a short linear chain; see [direction](#direction-top-to-bottom-by-default).
1. Subgraphs and node declarations, with each node's full label defined once.
1. Meaningful connections, grouped by workflow or traffic path.
1. Layout-only connections, clearly commented and placed in their intended group.
1. `classDef` declarations, grouped by node role, status, edge role, and group style.
1. `class` assignments, grouped to match those definitions.

### Formatting

- **Indent two spaces per level,** in both the front matter and the diagram body.
  YAML requires spaces and two is its usual convention; using the same width below
  the front matter gives the whole block one rule. Mermaid ignores body indentation,
  so this is for readers, and two spaces keeps deeply nested subgraphs narrow.
  Never use tabs: they are invalid in YAML.
- **Omit statement semicolons.** Mermaid treats them as optional terminators. Do not
  mix styles within a block. Quoting every label (see below) prevents a `;` in label
  text from ending a statement early.
- **Never put `;` in sequence-diagram message text.** Message text cannot be quoted,
  so `A->>B: strip team suns; refuse if changed` ends the statement at the `;` and
  fails with `Parse error on line 4: ... Expecting '()', 'SOLID_OPEN_ARROW', ...`
  (`mmdc` 12.0.0, exit 1, no image). The parser reads the rest of the line as a new
  statement, so the reported token (`','` or `'NEWLINE'` in the tests) depends on
  what follows the `;`. Use a comma or "then" instead.
- Put each declaration, connection, and style statement on its own line. Prefer a
  single connection per line when it has a name, label, or special style.
- `A & B --> C & D` is fine for unnamed, unlabeled structural edges. It draws an
  arrow from every node on the left to every node on the right (four here), so add
  a comment when that fan-out is not obvious. Short invisible chains remain useful
  for list layout.

### Comments

- Use `%%` comments on their own lines to explain a layout constraint or unusual
  relationship. Comments should explain intent rather than repeat the syntax.
- **Never leave a bare `%%` line.** A line containing only `%%` breaks parsing when it
  appears before the diagram declaration, with an error such as "Parse error on
  line 1". Inside the diagram body it is currently harmless, but use `%% ---` as a
  separator everywhere so the rule needs no exceptions (recorded in the archived
  formatting lessons r1.0.6).
- **No `%%` comment of any kind may appear above front matter's opening `---`.**
  That is a parse error too.
- Inside front matter, comments use `#`. Put a `#` comment above each setting that
  explains why it is there.

## Configuration

Keep each diagram self-contained. Its palette, layout engine, and spacing belong in
its own front matter, so the diagram looks the same when copied or previewed
without an external `--configFile` or theme JSON file.

### Front matter

Configure every new diagram with YAML front matter: a `config:` block between two
`---` lines at the very top of the diagram.

```text
---
# Comments inside front matter start with #.
config:
  # The only built-in theme meant to be customized.
  theme: base
  # ELK is the default; see "Layout engine: ELK or dagre".
  layout: elk
  look: classic
  themeVariables:
    # Quote hex colors: an unquoted # starts a YAML comment.
    # Light default; see "Choosing a palette".
    background: "#ffffff"
---
%% Mermaid comments go after the closing ---.
flowchart TB
```

Rules:

- **It must be the diagram's first line.** Nothing goes above the opening `---`,
  not even a `%%` comment.
- **Indent nested settings two spaces** under their parent, with spaces only.
- **Use quoted hex for color-related `themeVariables`.** Prefer readable CSS named
  colors only in CSS-consuming contexts; see the color/background decision table.
- **Quote hex colors.** `background: #ffffff` parses as an empty value followed by a
  comment. A named color can be valid YAML while outside the supported theme-color contract.
- **YAML front matter requires Mermaid 10.5 or newer.** Older hosts can ignore or
  reject it. This minimum does not guarantee the newer named-edge, ER grouping,
  selector, or layout behavior used below; test the actual viewer version.
- **Set `theme`, `look`, and `layout` explicitly.** Mermaid 12.0.0 changed all
  three defaults (ELK layout for most diagram types, and a new default theme and
  `neo` look for several), so an unset value renders differently on Mermaid 11 and
  12 hosts.
- **Set every theme variable the diagram relies on.** Some hosts pass their own
  colors: VS Code's built-in Mermaid support (1.121 and later) initializes Mermaid
  with `theme: base` and variables taken from the editor theme, such as `mainBkg`,
  `nodeBorder`, `clusterBkg`, `textColor`, `titleColor`, and `edgeLabelBackground`.
  Front matter overrides only the keys it names, so a diagram that sets
  `primaryColor` but not `mainBkg` or `textColor` can get dark boxes or light text
  from a dark editor theme. The [starter template](#starter-template) lists a
  complete light set; `classDef` colors are not affected.
- Use one configuration form per diagram, never both.

Add settings to solve a demonstrated problem, and record the intended renderer when
relying on version-specific features. To see which Mermaid version a viewer runs,
render a block containing only `info`. These settings come up often:

| Setting | Use it when |
| -- | -- |
| `htmlLabels` | Labels use `<b>`, `<br/>`, or other HTML. Set it to `true`. Mermaid 12 deprecates `flowchart.htmlLabels` in favor of this top-level key; keep `flowchart.htmlLabels` only for hosts older than Mermaid 12. |
| `flowchart.wrappingWidth` | Long node-label lines wrap at the default width (120 px in Mermaid 12.2.0; older releases differ). Raise it (for example 400). It does not widen edge labels, whose space is set by the calculated edge, and it is not a minimum box width. |
| `flowchart.subGraphTitleMargin` | A subgraph title crowds the first node. It takes `top` and `bottom` values. Prefer it to padding the title with blank HTML. |
| `markdownAutoWrap` | Deliberate line breaks in Markdown String labels wrap again. Set it to `false`. It is a top-level key, not under `flowchart`. |

A label is part of the layout: changing its text or line breaks changes its size and
can move nearby nodes and arrows. Fix label content before reaching for these settings.

### Fallback: the init directive

Before front matter, configuration went in a JSON comment placed before the diagram
declaration: `%%{init: { "theme": "base", "layout": "elk" }}%%`. Mermaid has marked
it deprecated since v10.5.0, but it still works, including on GitHub. Use it only for a diagram that
must render in a viewer older than Mermaid 10.5. Converting an existing diagram is
not required, but do it when the diagram is being substantially edited; the MLB
bracket's conversion changed nothing in its render.

### Layout engine: ELK or dagre

**Recommendation:** set `layout: elk` by default for flowchart, class, and
state diagrams, and `layout: dagre` for ER diagrams (see
[ER diagrams: dagre by default](#er-diagrams-dagre-by-default)); author and
check the diagram under its engine. Also render a dagre copy and make sure it still reads: a host
running Mermaid 11 without an ELK loader, or a build without ELK, draws a
flowchart, class, or ER diagram with dagre without a warning. The usual way a
flowchart breaks there is a hub whose replies and failures are drawn as nodes;
see [hubs under dagre](#hubs-under-dagre-outcomes-on-edges). **A state diagram
is the exception: on such a host, `layout: elk` fails to render at all** (see
[state diagrams](#state-diagrams)). Use `layout: dagre` instead when dagre
draws a diagram better after rendering both, or when the diagram depends on a
subgraph's `direction`, which ELK ignores; put the reason in a front-matter
comment (see [when dagre is worth keeping](#when-dagre-is-worth-keeping)).
Preserve the author's TB/LR orientation. Neither engine guarantees against
overlapping labels or escaped groups.

On GitHub (Mermaid 12.3.0, December 4, 2026), the r1.1.3 test diagrams measured:

| Problem | dagre | ELK |
| -- | -- | -- |
| Edge crossings | 1 in a network, 1 in a state diagram | 0 |
| Edges through a node | 1 in the state diagram, 1 in a backup topology | 0 |
| Edges through a group title | 1 in a pipeline | 2 in the pipeline, 4 in the backup topology |
| Total edge length |  | 1.1 to 2 times dagre's |

ELK's remaining problem, edges entering a group through its centered title, has
fixes that work under both engines ([layout](#layout), step 1). Dagre's needed
the diagram restructured: a state composite split out and a node regrouped. The
r1.1.2 evaluation found the same pattern locally: ELK drew 0 crossings where
dagre drew 1 to 3, with routes 1.6 to 1.9 times longer.

Per the [official layout documentation](https://mermaid.js.org/intro/syntax-reference.html#selecting-layout-algorithms),
Mermaid 12.0.0 and later bundle ELK in the full build and make it the default for
flowchart, state, class, ER, requirement, and use-case diagrams; the tiny build
omits ELK and falls back to dagre. Mermaid 11 hosts need `@mermaid-js/layout-elk`
registered. Without it, plain Mermaid 11.4.0 through 11.17.2 drew flowchart,
class, and ER diagrams with dagre, but rejected a state diagram with
`Unknown layout algorithm: elk`, through front matter or the init directive.

Because the unset default differs between hosts, always set `layout`
explicitly, and do not infer availability from an `mmdc` major version. Sequence diagrams
use their own renderer, not this flowchart engine choice. ER also supports layout
selection in the audited release; check its native documentation and version.

VS Code's built-in Mermaid preview loads ELK in every release that has one.
Releases 1.121 through 1.145 bundle Mermaid 11 and register
`@mermaid-js/layout-elk` (checked in the 1.145.0 source); 1.147 through 1.149
(December 2026) bundle Mermaid 12.2.0, which includes ELK (checked in the 1.149.0
build). The preview initializes Mermaid with `layout: "dagre"` for each diagram
type, and a diagram's front-matter `layout` overrides it. In the previews of VS
Code 1.149.0 (its `info` block showed Mermaid 12.2.0) and 1.144.0 (Mermaid
11.17.2), the r1.1.4 flowchart, state, class, and ER test diagrams with
`layout: elk` were all drawn by ELK with no crossings, edges through nodes, or
edges through titles. In 1.149.0 the state diagram matched Mermaid 12's ELK
drawing on GitHub; 1.144.0's Mermaid 11 ELK drew it bottom to top, so render in
the target viewer.

In the locally installed Mermaid 12.2.0 full build, both engines were actually
loaded and rendered. This does not establish a GitHub/VS Code installation's
capabilities. GitHub's official diagram documentation does not promise ELK support.
A community `info` check reported GitHub running Mermaid 11.16.1 in August 2026,
which drew `layout: elk` diagrams with dagre. On December 4, 2026, an `info` block
on GitHub reported 12.3.0, and a copy of a test diagram set to `layout: elk` was
drawn by ELK, with a different shape and routes from its dagre copy. GitHub can
change its version without notice; confirm with an `info` block and a test
diagram whose two engines draw it differently.

When you choose an engine, test copies with **both** front-matter settings. Change the
copy's own `layout` value rather than relying on a CLI config override. Preserve nodes, labels, edges,
and direction; render both copies and inspect dimensions, containment, title
clearance, and named-edge geometry. Record warnings/fallbacks. Identical output
or a requested configuration string alone does not prove that an engine executed.
The audit runner records loaded Dagre/ELK module evidence and node geometry.

**Inherited local observations:** older bracket renders ignored local subgraph
direction under ELK; Dagre's documented flowchart limitation applies when group
members connect outside their group. Treat these as reasons to test, not universal
proof that a particular drawing silently switched engines. In the audited ELK
routes, `flowchart.curve` did not determine the orthogonal route shape. Dagre offers
`basis`, `linear`, `monotoneX`, and `step` options; inspect their actual bends and
arrowheads. The inherited `elk.mrtree` cross-group crash was a versioned observation;
when ELK is used, this collection uses plain `elk`, without certifying other variants.

## Labels and relationships

Quote displayed node and subgraph labels. Use consistent capitalization and
terminology, and use Markdown Strings or HTML (`<b>`, `<br/>`, with `htmlLabels`
enabled) for intentional multiline or bold labels when the target renderer supports
them.

Choose arrows by meaning: `-->` for directional flow, `<-->` for bidirectional
communication, and `---` for an association with no claimed direction. Explain
special line patterns in a legend. An invisible link is a placement aid and must
not replace a real prerequisite or network relationship.

Keep details near what they describe: device-specific information belongs in node
labels; shared link information belongs on connections. Move long explanations
into prose below the drawing. Prefer `SG_` IDs for group references, but decide
whether a connection really targets a whole group or an individual member.

A subgraph ID used as an edge endpoint denotes a group-level relationship.
It does not imply fan-out to every member, bonded physical links, or access policy.
That subgraph is then structural, not decoration: removing its `subgraph`/`end`
wrapper orphans every node that was inside it, because the edge pointed at the
group rather than at any member.

### One edge per relationship

**Merge a pair of opposite arrows into one two-way edge** when both directions are
the same relationship, such as a client reporting status to a control server and
the server sending the network map back. Two arrows double the lines and labels
the layout has to place and invite a reader to look for a difference between
them. Put both directions in one label:

```text
CLIENT_NODE edge_client_control_control@<-.->|"Control: status in,<br/>network map out"| TS_CONTROL
```

`<-.->` (dotted, both ends) and `<-->` (solid, both ends) accept an edge ID and a
label, and the named edge takes a `class` like any other; tested with `mmdc`
12.0.0 under both engines. Keep two edges when the directions differ in meaning,
timing, or protocol, and give them `_request`/`_response` style suffixes.

### Alternative paths

**Draw alternatives as parallel routes between the same hops.** If a connection can
go direct, through a relay, or through a fallback relay, every route still crosses
whatever sits on both ends, such as each side's NAT or firewall. Drawing one route
through the NATs and another straight from host to relay claims the relayed
traffic skips the NATs. Put the shared hops on the outside and fan out only where
the routes actually differ:

```text
CLIENT_NAT edge_client_nat_direct@<-->|"1 preferred"| DIRECT_PATH
CLIENT_NAT edge_client_nat_peer_relay@<-->|"2 if configured"| PEER_RELAY
CLIENT_NAT edge_client_nat_derp@<-->|"3 last resort"| DERP_RELAY
DIRECT_PATH edge_direct_host_nat@<--> HOST_NAT
PEER_RELAY edge_peer_relay_host_nat@<--> HOST_NAT
DERP_RELAY edge_derp_host_nat@<--> HOST_NAT
```

**Number the labels when the order matters.** `1 preferred`, `2 if configured`,
`3 last resort` states precedence in text; layout position does not, because the
engine may stack the routes in any order. Label only the first hop of each route;
the return hop needs no repeat. A subgraph around the alternatives (`SG_PATHS`
in the [worked example](#worked-example-network-overlay)) says they are one choice.

### Direction of configuration and dependency

**Point an arrow from what is consumed to what consumes it.** A policy file, a
template, or a configuration source flows into the service that loads it:
`POLICY --> SERVER`, labelled with what flows (`"Access rules"`), not
`SERVER --> POLICY` labelled with what the server does with it. The reversed form
reads as the server writing the policy. Check administrative chains the same way:
`ADMIN --> POLICY --> CONTROL`, where each arrow is an edit or a load.

### Labels must stay true

A label is a claim. **Do not call a component optional when only its form is
optional.** A relay that is always available, whether a public one or one you
run, is not optional; say which forms exist (`"DERP relay<br/>public map or self-hosted"`). Reserve `optional` for a component the reader can leave out
entirely, and state the condition in the label or the prose
(`"Subnet route, optional"`).

### Do not repeat a label on neighboring edges

Two edges with the same label in the same rank collide: under dagre, two
`IPsec site-to-site` labels from one firewall were drawn side by side where their
edges crossed, so a reader could not tell which label belonged to which line.
Make each label say what differs (`"IPsec to branch"`, `"IPsec to VPC"`), or label
one edge and explain the pattern in the legend.

## Emoji in labels

An emoji can make a diagram faster to scan: a server, a database, or a warning is
recognized before its label is read. Use one when it adds that, and leave it out when
it only decorates. Unlike prose, a diagram is drawn with the fonts of whichever
machine renders it, so emoji need more care here than in text.

### Rules

- **Labels only.** Never put an emoji in a node, subgraph, or edge ID or a class
  name; those stay ASCII (see [naming](#naming)).
- **One emoji, at the start, with text that says the same thing.** Write
  `"🗄️ Application database"`, not `"🗄️"` alone and not `"🗄️ DB"`. A reader
  without emoji fonts, or using a screen reader, still gets the meaning.
- **Use the [emoji vocabulary](#appendix-emoji-vocabulary-for-diagrams), one meaning
  per emoji.** If a diagram gives an emoji a project-specific meaning, put it in the
  diagram's legend.
- **Status still needs its text and its status class.** `"🚧 Backup server - PLANNED"`
  can add a cue to the `PLANNED` label and the `statePending` dashed border; it
  cannot replace either.
- **Be sparing.** Mark node roles or statuses, not every node, and keep emoji off
  edge labels unless the edge's meaning is the point.
- **Do not use arrow emoji** (such as ➡️ or ↔️). Mermaid already draws direction,
  and a second arrow inside a label competes with the real one.

### Characters that break

- **Keep the variation selector.** Some emoji are two code points: the symbol plus
  an invisible U+FE0F that requests the color form. Without it, ⚠ (`U+26A0` alone) rendered as a
  black text symbol even on a machine with an emoji font. The vocabulary lists which
  entries need it; copying the glyph from there keeps it.
- **Avoid multi-part emoji.** Sequences joined with a zero-width joiner, such as
  ❤️‍🩹 (health check), rendered as two empty boxes without an emoji font. Every
  vocabulary entry is a single symbol.
- **Shortcodes do not work.** `:rocket:` stays literal text inside a Mermaid label.
  Shortcodes are a GitHub Markdown feature; use the Unicode character.

### Whose fonts decide

| Output | Emoji drawn with |
| -- | -- |
| PNG or screenshot from any renderer | The rendering machine's fonts, baked in |
| SVG, or a diagram viewed live (GitHub, VS Code) | Each reader's fonts, so it can vary |

Rendered with `mmdc 11.16.0` and the Noto Color Emoji font, every vocabulary entry
drew in color. With that font hidden, the same source drew monochrome symbols and box
widths shifted slightly. Before rendering a diagram with emoji, check for an emoji
font (see [step 2](#2-render-every-block-you-changed)); if there is none, the PNG shows what a
reader without emoji fonts sees, not what most readers see. Emoji change label
width, so re-render after adding or removing one.

## Layout

Render the complete diagram before adding any layout aid. Cross-boundary links can
override local subgraph direction; do not assume that adding `direction TB` will
force a group's internal arrangement.

Neither engine lets you set sibling order directly. Both rank nodes along the
edges' direction, then reorder each rank to reduce crossings across the whole
diagram. Changing one sibling's size can reorder the others, and a change that
works on a small test graph often stops working in the full drawing. When
placement is wrong, try these in order and re-render after each:

1. **Write each edge from inside a group toward the shared node, and from source
   to sink.** The engines rank an edge's first node above (TB) or before (LR) its
   second. Writing `HQ_FW_01 <--> INTERNET` instead of `INTERNET <--> HQ_FW_01`
   keeps the shared node below the sites, so uplinks leave through the bottom of
   each site box instead of through its centered title. In the r1.1.2 evaluation,
   this alone cut edges through subgraph titles from 5 (ELK) and 3 (dagre) to 0,
   and dagre's crossings from 3 to 1. A two-way arrow (`<-->`) still ranks by the
   written order, so this applies to it too.

   It does not help an edge that enters a group from the rank above, which is
   the normal case in a TB pipeline. Such an edge often runs through the group's
   centered title, more often under ELK, which runs entering edges straight down
   into the top of a group. On GitHub, the r1.1.3 tests had 1 such title in a TB
   pipeline under dagre, and 2 in the pipeline and 4 in a backup topology under
   ELK, with no lever above removing them. Check that the title text stays
   legible where the line passes behind it. If it does not, there are two fixes.
   Both removed every hit in the pipeline under both engines, on GitHub and
   locally:

   - **Leave the group untitled** (`SG_DEPLOY[" "]`) and name it in the legend or
     in its first node's label. This is the portable fix.
   - **Pad the title on one side** with Mermaid's `#nbsp;` entity. The padded
     label stays centered, so the visible text moves to the other side:
     `SG_DEPLOY["Deploy#nbsp;#nbsp;...#nbsp;"]` (20 to 24 entities) moves "Deploy"
     left of an edge that enters at the center. Plain Mermaid 11.16.1, 11.17.2,
     and 12.3.0 handled it, but one online editor (mermaid-drawing.com) showed
     every `&nbsp;` as literal text across a widened group, so check each host.
     Raw non-breaking space characters (U+00A0) were stripped and changed
     nothing. Padding works only when every entering edge arrives on one side of
     the title; where edges fan in from both sides, as in the backup topology
     under dagre, padding either way moved the title into another edge.

1. **Put every node in the group that owns it.** A node outside every group is
   placed in whatever gap the groups leave, often between them, where long edges
   pass. In the r1.1.3 backup topology, an ungrouped "Monitoring - PLANNED" node
   landed between the two sites, and under 12.2.0 the off-site sync line ran
   through it. Moving it into the on-site group, which owns it, removed the clip
   and left no crossings in both versions. Declaring it first, or declaring the
   sync edge after it, changed nothing. Under ELK the node was not clipped either
   way, and grouping it cut edges through titles from 4 to 2. Group a node only where the group's
   meaning is true for that node: a site box claims ownership, not isolation.

1. **Merge nodes that always travel together.** When two entities share every
   connection, one node with a two-line label removes edges and crossings, as in
   `AL_SEED_04_05` for two seeds that play each other.

1. **Reduce the number of siblings.** Wrapping some siblings in a new parent subgraph
   gives the crossing pass a simpler problem. This was the lever that reliably fixed
   a cluttered row of host groups. Add a wrapper only when the grouping also makes
   sense to a reader.

1. **Add a pass-through node for a skipped stage.** An edge that jumps a column
   can cross the edges inside it. A dashed placeholder in that column, declared in
   order with its neighbors, lets the engine route it with them; a `bye` node in a
   bracket's Wild Card column removed every crossing to its right. Give it a
   visible label and a status-style dashed border so it is not mistaken for a
   real stage.

1. **Add invisible links.** Use `~~~` within the owning group, name it `layout_*`,
   and assign `class layout_* layoutOnly` (`classDef layoutOnly opacity:0`) if global
   strokes make it visible. A hidden link still constrains ranks and spacing.

1. **Try declaration order last.** Declaring related nodes next to each other
   helped in small or bracket-shaped drawings, but it is the weakest lever. In the
   r1.1.2 evaluation, reversing every node and subgraph declaration in a pipeline,
   and reordering the sites in a network, changed nothing in either engine; in the
   MLB bracket, reordering four sibling subgraphs twice gave two different wrong
   orders.

Under ELK, a chain of invisible links tends to become a stacked column, not a row.
That is useful for a tidy list inside one group, but chaining sibling subgraphs to
force a horizontal row turns the row into a staircase. Under dagre, results for
an edge-free legend in the starter template varied with small changes: a
`direction TB` legend with a chain stretched across every rank of the drawing,
`direction LR` with a chain made a wide row, and with no chain the swatches packed
compactly (a row in the r1.1.3 template). Under ELK, the same chain-free legend
formed a short column with one swatch beside it. Render and look; prefer no chain.

### Direction: top to bottom by default

Use `flowchart TB` for most diagrams. A page scrolls vertically, so a TB drawing
stays at a readable size where a wide LR drawing is scaled down to fit the column
(the r1.1.2 evaluation pipeline drew 2,728 px wide in LR). Labels also read
better when ranks are stacked than when they are squeezed between columns. Use
`flowchart LR` only for a short linear chain of a few steps, or where the subject
itself runs left to right (a timeline, a bracket). State diagrams are TB by
default; keep them that way. Whatever the direction, give every wrapper subgraph
the same `direction` (see [page-level patterns](#page-level-patterns)).

If exact placement still matters after these steps, the drawing may need a
different tool. Layout aids must never change what the diagram means.

### When a graph has too many edges

No engine makes a dense dependency graph readable. A module diagram with 38 nodes
and 79 edges (no `layout` setting) rendered without errors and was still unusable: a mesh of crossing lines that no reader could follow. Neither reordering
nor invisible links fixes that. Split the content instead:

- **The diagram shows the shape:** one node per layer or group, with the edges
  between groups (seven boxes and about twenty arrows in the tested replacement).
- **A table lists the detail:** one row per module, naming what it uses. A table is
  searchable, diffs cleanly, and can be checked by a script; an 80-edge drawing is
  none of those.

State in the prose which of the two is authoritative when they disagree.

### When dagre is worth keeping

ELK is the default, but the engine that suits one diagram can be wrong for the
next one in the same document. Two diagrams in one plan, rendered with `mmdc`
12.0.0 (Mermaid 12.2.0):

| Diagram | ELK | dagre | Kept |
| -- | -- | -- | -- |
| `flowchart TB`, six layer subgraphs, edges aimed at subgraph IDs | Kept the top-to-bottom layering | Laid the layers out left to right and ran lines through unrelated nodes | ELK |
| `stateDiagram-v2`, four concurrent regions | Put one region under the other three and crowded its edge labels | Kept the regions side by side in declared order, labels beside their arrows | dagre |

Before comparing, give every wrapper subgraph the flowchart's `direction`. Without
it, dagre draws the diagram turned 90° and you end up judging the rotated layout;
see [page-level patterns](#page-level-patterns). The
[worked example](#worked-example-network-overlay) is a third case: dagre kept its
numbered routes 1, 2, 3 from left to right, while ELK drew them 3, 2, 1. Keep
`layout: dagre` when dagre draws a diagram better, as in these, or when the
diagram relies on a subgraph's `direction`, which ELK ignores.

Record the choice and the reason in a front-matter comment, so the next editor
does not switch it back:

```text
---
config:
  # Rendered under both engines: dagre keeps the four regions side by side;
  # elk put one underneath and crowded its labels.
  layout: dagre
---
```

### ER diagrams: dagre by default

Under ELK, an ER relationship label sits at the middle of a short line and
covers the bar of the cardinality marker at one end, so `}|` (one or more) reads
as `}` and `|o` as `o`. The render check measures each marker's reach along its
line (`markerWidth` and `refX`, times the stroke width) and reports a label over
it as `LOOK`. Measured with Mermaid 12.3.0 (`mermaid/eval/FINDINGS.md`, "ER
markers and labels on the card edge"):

| Diagram | ELK | dagre, card without `direction` | dagre, card with `direction TB` |
| -- | -- | -- | -- |
| ER template, 6 entities, 5 relationships | 5 markers covered | Clean, 1788 × 626, left to right | Clean, 723 × 1352, top to bottom |
| Eval test 05 (same schema) | 5 covered | Clean, left to right | Clean, top to bottom |
| Eval test 15, 6 entities, both ends optional on one line | 2 covered (15b) | Clean, left to right | Clean, 803 × 1548, top to bottom |

None of these moved a label off a marker under ELK: `er.rankSpacing: 90`, a
top-level `rankSpacing`, `flowchart.rankSpacing`, an `elk.nodePlacementStrategy`,
a larger `er.entityPadding` or `er.minEntityHeight`, or `direction LR` (4 and 5
covered). Dagre spaces the line to fit its label, so the markers stay clear at
its default spacing and at `er.rankSpacing` 60 and 85.

Dagre lays the ER card out across the diagram's direction, as it does a
flowchart wrapper (see [page-level patterns](#page-level-patterns)): give
`SG_CARD` the line `direction TB`, or the ER diagram's own `direction`, or the
drawing turns 90°.

### Class self-relationships: dagre for a diamond

A class that relates to itself, such as a route that owns child routes, draws
as a loop. Under ELK, when the relationship has a diamond (composition or
aggregation), the diamond's end of the loop points away from the class: the
line stops short of the box, as every marker end does, but heads back toward
the box instead of away from it, so the marker sits on the far side of the gap.
The loop looks unattached, and in one case the composition diamond was not
drawn at all. The render check measures the direction of the line at each
marker end and reports a marker that points away from its own class as `LOOK`.

r2.4.0 required dagre for every class self-relationship, from five diagrams.
All five had a diamond. Outside review 03 then drew a directed association with
itself (a device's uplink to another device) under ELK, and it was attached.
Measured again with Mermaid 12.3.0 (`mermaid/eval/FINDINGS.md`, "outside review
03"), each kind on the class template and on test 16:

| Self-relationship | Diagrams | ELK |
| -- | -- | -- |
| Composition, `*--` or `--*` | 3 earlier, plus 2 kinds × 2 | Unattached, 7 of 7 |
| Aggregation, `o--` or `--o` | 2 earlier, plus 2 kinds × 2 | Unattached, 6 of 6 |
| Association `--`, `-->`, `<--`, `<-->` | 4 kinds × 2, plus review 03's uplink | Attached, 9 of 9 |
| Link `..`, dependency `..>` | 2 kinds × 2 | Attached, 4 of 4 |

The earlier five, before the kinds were separated:

| Diagram | ELK | dagre, 12.3.0 | Mermaid 11.16.1 (dagre) |
| -- | -- | -- | -- |
| Review 02's alert routing model (test 21), a route composing routes | Unattached (21b) | Clean | A loop segment through EmailReceiver and Alert |
| Class template plus a job composing jobs | Unattached, no diamond | Clean | 1 label overlap |
| Class template plus a snapshot aggregating snapshots | Unattached | Clean | Clean |
| Test 16 plus a check composing checks | Unattached | 1 crossing, 1 label overlap | A loop segment through Result |
| Test 16 plus a scheduler aggregating schedulers | Unattached | Clean | A loop segment through Result |

So a class diagram with a composition or aggregation with itself uses
`layout: dagre`, with the reason in a front-matter comment (MMD-LAYOUT-13). Any
other self-relationship can use ELK, but attachment does not guarantee a
legible loop: review 04 found a directed Host loop compressed to a stub. The
render check reports collapsed loops even without markers. Try dagre if a loop
collapses, inspect both results, and retain and report the best legible drawing.
In the plain-link drawings the near
end's multiplicity sat about 50 px above where the loop leaves the class; check
that each multiplicity can be matched to its end.

Mermaid 11 draws the loop as three segments through two hidden points, the
same route for every kind, which can run around or through other classes; the
render check names each one `X -- X (self-loop segment)`. Run it with
`--version 11.16.1` for such a diagram. A segment through a class is `CHECK`;
one that cuts a class's corner by 1 to 3 px is a shallow clip, `LOOK`. Review
03's agent cleared a deep hit by writing the Credential association first and
the enumeration first, and the shallow clip it left is test 25's known result.
No relationship order that keeps every Mermaid 11 loop clear was found.

### State self-transitions: left to right

A state that transitions to itself, such as a certificate renewal that fails
and retries, draws as a loop beside the state. Under ELK the loop's size
depends on the direction of the block that holds the state: its composite, or
the diagram's top level. Measured with Mermaid 12.3.0 (`mermaid/eval/FINDINGS.md`,
"outside review 03"):

| Where the self-transition is | Placements | ELK |
| -- | -- | -- |
| A block laid out top to bottom (the default) | 4 states of the template, 2 of test 18, a bare diagram | A stub, 11 × 5 px, in 7 of 7 |
| A block with its own `direction LR` | 3 in `SG_BODY` (review 03's lifecycle, the template, test 18), 1 composite, a bare diagram | A loop above the state in 5 of 5 |
| `direction LR` on an outer block only | Test 18's Maintenance composite | A stub |
| A parallel region, any direction | The template's Running composite, 3 ways | A stub in 3 of 3 |

Dagre drew a visible loop below the state in every placement, on 12.3.0 and
11.16.1. So a state self-transition under ELK needs `direction LR` in the block
that holds it, and one inside a parallel region needs dagre (MMD-LAYOUT-14). The
render check measures each self-loop and reports one under 40 px long or 20 px
across as collapsed (`LOOK`); every visible loop measured was at least 46 px
long and 32 px across.

Left to right changes the whole block's shape: the template's body went from
1025 × 1015 to 1565 × 679. Review 03's certificate lifecycle (test 26) is laid
out that way, and still has one crossing that no direction, order, or ELK
setting its agent tried removed; MMD-VER-02 says how to report it.

### Hubs under dagre: outcomes on edges

A hub is one node that exchanges with three or more nodes in another group: a
recursive resolver and the public DNS servers, Prometheus and the hosts it
scrapes, a backup server and its clients. Under ELK a hub draws cleanly however
its outcomes are drawn. Under dagre, which hosts without ELK use (Mermaid 11
without the ELK loader, such as the open-source SharePoint Mermaid web parts, which
load Mermaid 11.12 and 11.15 or later without ELK), it depends on one choice: whether the replies and failures that
end a path are nodes or edges.

Two matched pairs, each differing only in that choice (`mermaid/eval/`, tests
09 and 10, variants 09b and 10b, December 4, 2026):

| Diagram | Outcomes drawn as | 12.3.0 as written | 12.2.0 ELK | 12.2.0 dagre | 11.16.1 without ELK |
| -- | -- | -- | -- | -- | -- |
| DNS resolution | Edges | Clean | Clean | Clean | Clean |
| DNS resolution | Nodes | Clean | Clean | 1 crossing, 2 edges through nodes | 1 crossing |
| Monitoring | Edges | Clean | Clean | Clean | Clean |
| Monitoring | Nodes | Clean | Clean | 1 crossing, 2 edges through nodes | 1 crossing, 1 edge through a node |

Agents drawing the DNS hub in a model comparison showed the same split: all
eight that drew the outcomes as nodes had edges through nodes under dagre, and
the two that drew them as edges were clean everywhere
(`mermaid/eval/FINDINGS.md`, "hubs under the dagre fallback").

**Why:** dagre ranks the outcome nodes between the hub and the group it talks to,
so it places that group beside the hub's group, in a row, instead of below it.
The hub's edges then run sideways, and each one to a farther node crosses the
nearer ones. With the outcomes on edges, the group sits below the hub and every
edge drops straight to its node.

**Do this:** draw a reply or failure that ends a path as a labelled edge back to
the node that receives it, in the failure edge class, with the meaning in the
label:

```text
LAB_PIHOLE_01 edge_pihole_client_blocked@-->|"blocked: 0.0.0.0, not forwarded"| LAB_CLIENT_01
LAB_UNBOUND_01 edge_unbound_pihole_servfail@-->|"SERVFAIL after upstream timeout"| LAB_PIHOLE_01
```

not as a node (`LAB_SERVFAIL_01["SERVFAIL"]`) between them. Then check the
render check's dagre copy: it should show no edges through nodes. Crossings
where edges meet at a shared end are acceptable, as under ELK.

**The spokes on one side of the hub, everything else on the other.** An outcome
node is one way to put something on the spokes' rank. Any other neighbour of the
hub does the same if the edges' order ranks it there. The first node of an edge
ranks above the second (MMD-LAYOUT-07). So writing every exchange hub first
(`PBS_SERVER_01 <--> PVE_NODE_01`) puts the spokes below the hub, next to the
hub's datastore. Written spoke first, the spokes sit above the hub and the
datastore below it. A backup hub (`mermaid/eval/`, test 11 and variants 11b
and 11c, December 5, 2026), with three clients, a datastore, and a datastore-full
failure edge:

| Diagram | 12.3.0 as written | 12.2.0 ELK | 12.2.0 dagre | 11.16.1 without ELK |
| -- | -- | -- | -- | -- |
| Exchanges written client first (11) | Clean | Clean | Clean | Clean |
| Written server first (11b) | 1 edge through a title | 1 edge through a title | 2 edges through nodes | 1 edge through a node |
| Client first, plus an error edge from the server to one client (11c) | Clean | Clean | Clean | 2 label overlaps |

Scratch copies of 11b settled what causes what. Declaring the server's group
before the clients' changed nothing. Without the datastore, writing the
exchanges server first left no edges through nodes, only the title hit. With
the clients' group untitled, the title hit went but the edges through nodes
stayed. Tests 09 and 10 write their exchanges hub first and are clean, because
their spokes' group is untitled (MMD-LAYOUT-09) and the hub's other neighbours
(Pi-hole, Grafana) sit on the far side of the hub, above it. Two agents in a
model comparison wrote 11's exchanges server first. Both blamed the datastore's
group and moved it, which changed nothing.

The error edge in 11c runs from the server back to one client, against the
order the exchanges set. On Mermaid 11 without ELK, dagre then ranks that client
below the server, out of its row, and its labels land on the datastore's. The
12.3.0 dagre copy does not show this; render with Mermaid 11.16.1 to see it.

**Do this:** in a hub, write every exchange with the spokes on the same side,
spoke first or hub first, and put the hub's other neighbours on the other side.
If the edges enter the spokes' group from above, leave that group untitled.
Carry a reply to one spoke on that spoke's exchange
(`"pve1 starts vzdump, uploads over HTTPS :8007 / finished or error"`), and say in the legend
that an error returns to the client that sent the backup. Do not give it an
edge of its own. Check a hub with
`render_check.py --version 11.16.1` as well, which draws it without ELK: it
should show no edges through nodes and no label overlaps (`LOOK`).

### Two columns for a long list

One invisible chain stacks a long list into a tall column, and no chain spreads it
into one wide row. Two alternating chains give two columns, read across the rows:

```text
subgraph SG_PROGRAM["Program training"]
  PROGRAM_COURSE_01["Course 1"]
  ...
  PROGRAM_COURSE_08["Course 8"]

  %% Layout only; courses may be completed in any order.
  PROGRAM_COURSE_01 layout_course_01_03@~~~ PROGRAM_COURSE_03 layout_course_03_05@~~~ PROGRAM_COURSE_05 layout_course_05_07@~~~ PROGRAM_COURSE_07
  PROGRAM_COURSE_02 layout_course_02_04@~~~ PROGRAM_COURSE_04 layout_course_04_06@~~~ PROGRAM_COURSE_06 layout_course_06_08@~~~ PROGRAM_COURSE_08
end

classDef layoutOnly opacity:0
class layout_course_01_03,layout_course_03_05,layout_course_05_07 layoutOnly
class layout_course_02_04,layout_course_04_06,layout_course_06_08 layoutOnly
```

For eight courses in the orientation guide, one chain measured 314 × 891 px, no
chain 1,749 × 147 px, and two chains 485 × 471 px (measured in the archived
formatting lessons r1.0.6).
The result is compact, not a rigid grid: columns need not be equal width and rows
need not align. Keep real prerequisite arrows separate from the chains, and try
realistic label lengths before trusting the shape.

### Page-level patterns

Two patterns, both checked under dagre in the MLB bracket:

- **Invisible wrapper subgraph.** A subgraph whose label is a single space shows no
  title. A `groupWrapper` class with `stroke:none` and a fill matching the canvas
  hides the box while giving its contents a solid background. Every new diagram
  in the default light palette uses one (see [choosing a palette](#choosing-a-palette)).

  ```text
  subgraph SG_BRACKET[" "]
    direction LR
    ...
  end
  classDef groupWrapper fill:white,stroke:none
  class SG_BRACKET groupWrapper
  ```

  **Always give a wrapper its own `direction`, the same as the flowchart's.** Under
  dagre, a subgraph that declares no direction and has no edges leaving it is laid
  out across the diagram's direction, not along it. A wrapper that holds every
  node has no edges leaving it, so the whole drawing turns 90°. ELK ignores
  subgraph direction and is unaffected, so a diagram checked only under ELK looks
  right and then renders turned on any host that falls back to dagre, such as
  Mermaid 11 without an ELK loader (as GitHub ran until late 2026). Measured
  with `mmdc` 12.0.0 (Mermaid 12.2.0), three nodes in a chain:

  | Source | dagre | ELK |
  | -- | -- | -- |
  | `flowchart LR`, no wrapper | 572 × 61, left to right | 552 × 61, left to right |
  | `flowchart LR`, wrapper without `direction` | **238 × 376, top to bottom** | 568 × 109, left to right |
  | `flowchart LR`, wrapper with `direction LR` | 697 × 131, left to right | 568 × 109, left to right |
  | `flowchart TB`, wrapper without `direction` | **697 × 131, left to right** | 216 × 247, top to bottom |
  | `flowchart TB`, wrapper with `direction TB` | 238 × 376, top to bottom | 216 × 247, top to bottom |

  The r1.0.9 [light-card flowchart example](#flowchart-actual-white-backing-shape)
  omitted the wrapper's `direction` and rendered 266 × 298, top to bottom, under
  dagre; adding `direction LR` restored 586 × 140, left to right. Add the line
  before you [compare engines](#when-dagre-is-worth-keeping):
  without it, the dagre render you are judging is the rotated one.

- **A body wrapper inside the card.** An edge routed around the outside of the
  drawing can put its label on the card's edge, half on a dark page: test 07's
  `Web UI` label under ELK, and the state template's `stopped` and
  `reset-failed`. The render check reports that as text outside the card
  (`LOOK`). A second untitled wrapper, `SG_BODY`, inside the card and with the
  same class moved those labels in from the card's edge; all three then sat on
  white, under ELK and dagre, on 12.3.0 and 11.16.1 (07). It does not always
  contain an exterior label: review 04's rollout needed a shorter label too.
  In a flowchart,
  repeat the `direction` in it too. Card spacing settings did not help: a state
  diagram's `state.padding`, `nodeSpacing`, and `rankSpacing` left both labels
  where they were.

- **Stacking blocks.** Invisible links between subgraphs order whole sections, such
  as a drawing, a rules strip, and a legend: `SG_BRACKET ~~~ SG_RULES ~~~ SG_LEGEND`.
  These links connect groups rather than nodes and are usually left unnamed;
  comment them.

## State diagrams

The conventions above apply to `stateDiagram-v2` too, with these additions. All
observations are from `mmdc` 12.0.0 bundling Mermaid 12.2.0, Chrome for Testing 156.

- **Give states descriptive IDs and readable labels** with `state "Edit mode, idle" as MODE_EDIT_IDLE`. Transitions then use the ID, and the label can change freely.

- **Name composite states like subgraphs:** `state "Menu" as SG_MENU { ... }`.

- **`classDef` and `class` work on states.** A `classDef stateTerminal stroke-dasharray:6 4` drew a dashed border on the assigned state under both
  engines.

- **Check where the start lands.** In the rendered diagram at reading size,
  confirm the reader can find the filled start dot and follow its arrow. In
  test renders with Mermaid 12.3.0, ELK put the outer start on the first row
  of every lifecycle tried, including ones with many return paths. Dagre once
  put it in a top corner, with a return path crossing its arrow. If the entry
  is hard to spot, compare ELK and dagre on the target host. Labeling the
  start transition with its actual trigger, as in `[*] --> Idle: power on`,
  is optional. Whether it helps readers find the entry is untested.

- **Several labelled starts in one region are fine:** `[*] --> VIEW_GALAXY: start-up`
  and `[*] --> VIEW_ERROR: links could not load` both drew.

- **Wrap the whole diagram in a white composite.** A state diagram has no
  subgraph, and its canvas stays transparent on a dark page; without a card, the
  r1.1.2 evaluation found the mid-tone lines and white labels readable on
  `#0d1117` but the outer start dot weak. A top-level `state " " as SG_CARD`
  composite styled `fill:#ffffff,stroke:none` gives the white surface instead;
  see [a white card for every diagram type](#a-white-card-for-every-diagram-type).

- **`layout: elk` fails on Mermaid 11 without ELK.** On Mermaid 11.4.0 through
  11.17.2 with no ELK loader, a state diagram with `layout: elk` does not fall
  back to dagre as other diagram types do: it fails with
  `Unknown layout algorithm: elk`, or "Syntax error in text" in an editor
  (mermaid-drawing.com, 11.17.2). GitHub (12.3.0) and VS Code's built-in
  preview load ELK, so keep `layout: elk` for them. For a state diagram that must
  also render on a Mermaid 11 host without ELK, use `layout: dagre`, and split
  out any composite a transition runs through, as described next. Check with the
  render-check page's `?v=11.16.1&noelk=1` mode, where the ELK version reports
  `FAILED`.

- **Watch for transitions through composites under dagre.** ELK, the default,
  did not do this: on GitHub it routed the transition below around the composite,
  with no crossings. In the same service lifecycle under dagre,
  `FAILED --> INACTIVE` was routed through the `Running` composite.
  No change to the source order fixed it. These variants all left the route
  through the composite in both 12.2.0 and 11.16.1:

  - six reorderings of the transitions and state declarations;
  - `direction LR`, for the diagram or inside the composite;
  - removing the composite's parallel regions.

  What worked under dagre was splitting the diagram. Draw the lifecycle with `Running` as a
  simple state labelled `Running<br/>(see detail diagram)`, and draw its regions
  in a second diagram. The overview had no transition through a state, and it was
  about half the width (605 against 1135 px). Check the render-check page's
  "through nodes" count; when it is not 0 because of a composite, try ELK first,
  and split the composite out if the diagram must stay on dagre.

### Parallel regions

The `--` separator divides a composite state into regions that run at the same
time. Put the regions inside one composite. Composite states drawn side by side at
the top level, without `--`, mean the opposite: the machine is in **one** of them.
Both versions render without errors (tested), so this mistake is invisible unless
you check the meaning.

```text
stateDiagram-v2
  [*] --> SG_APP
  state "App" as SG_APP {
    state "View" as SG_VIEW {
      [*] --> VIEW_HOME
    }
    --
    state "Mode" as SG_MODE {
      [*] --> MODE_BROWSING
    }
  }
```

### Arrows into a nested composite move its states out

A transition from outside a nested composite to a state **inside** it draws that
state outside the box. In a minimal test, `IDLE --> INNER_B: shortcut` (with
`INNER_B` declared inside `SG_INNER`) drew `INNER_B` below the box under both ELK
and dagre, with exit code 0 and no error. The drawing then says the state is not
part of the composite. Two fixes keep the meaning:

1. **Aim the arrow at the composite** (`IDLE --> SG_INNER`) and let the composite's
   own `[*]` choose the entry state, when that is what really happens.

1. **Flatten the composite** when outside arrows really do enter different inner
   states. Prefix the labels so the grouping survives in words, and give each
   former member its own exit transition:

   ```text
   state "Menu: no panel selected" as MENU_NO_PANEL
   state "Menu: link editor" as MENU_EDITOR
   OVERLAY_NONE --> MENU_NO_PANEL: cog
   OVERLAY_NONE --> MENU_EDITOR: editor shortcut
   MENU_NO_PANEL --> OVERLAY_NONE: close
   MENU_EDITOR --> OVERLAY_NONE: close
   ```

### Nested composites inside parallel regions are fragile

A composite nested inside a region of another composite failed in ways that changed
with small edits:

| Variant | ELK | dagre |
| -- | -- | -- |
| Nested composite, no `[*]` inside, in a parallel region, plus arrows into it (a real 40-state diagram) | Exit 0, printed `<rect> attribute height: A negative value is not valid`, box missing | Exit 1, `No such shape: roundedWithTitle` |
| Same real diagram with `[*]` added inside the nested composite | Rendered without errors, but the box was drawn empty because arrows entered its states ([previous section](#arrows-into-a-nested-composite-move-its-states-out)) | Same as ELK |
| Minimal: nested composite in a parallel region, no arrows into it, no `[*]` | Exit 0, no errors (image not inspected) | Exit 1, `Cannot set properties of undefined (setting 'rank')` |
| Same minimal diagram with `[*]` added | Exit 0, no errors (image not inspected) | Still exit 1, same error |
| Minimal, no `[*]`, plus one arrow into an inner state | Exit 0, no errors (image not inspected) | Exit 0, no errors (image not inspected) |

No single rule explains these results, so adding `[*]` is not a reliable fix.
Prefer flat states with prefixed labels inside parallel regions. If you keep a
nested composite there, render under both engines, watch for a `CHECK` status
from the render-check page or the mmdc script, and open the image.

## Styles

Name classes by role or meaning, such as `edgeEncrypted`, rather than by paint
such as `redLine`. Use a small palette and define each class once per block.

### Assign classes with `class` statements

Assign every class with a `class` statement at the bottom of the block. Inline
`:::` is valid Mermaid, but this collection does not use it in new diagrams:

- **Nodes gain classes as diagrams grow.** A node that starts with one role later
  picks up a status. Inline `:::` cannot hold two classes, so assignments would end
  up split between the declaration and the bottom.
- **`class` is the only way to style subgraphs and named edges.** One mechanism for
  everything is easier to review than two.
- **One place to audit.** Every element with a class is listed on one line that can
  be read, searched, and checked against the `classDef` list. Inline `:::` can also
  hide inside edge lines (`A:::c --> B`).
- **Status changes are one-line edits.** Commissioning a server means removing it
  from the `statePending` line without touching its declaration.
- **Cleaner diffs.** Label edits and style edits land on different lines.
- **Shorter declarations.** Labels with HTML are long enough already.

The cost is keeping assignments in sync when an element is renamed or deleted; the
[review checklist](#review-before-sharing) covers that.

Historical flowchart class-syntax checks, verified with Mermaid 12.1:

| Syntax | Result |
| -- | -- |
| `subgraph G["Group"]:::groupStage` | Parse error. Use `class G groupStage`. |
| `A:::c1:::c2` | Parse error. Use two `class` statements. |
| `class B c1,c2` | No error, no style: `c1,c2` is read as one class name that matches nothing. |

For this collection's flowcharts, give an element two classes with two statements,
`class B c1` and `class B c2`; comma-separated IDs go before the class name.
ER has a separate documented multi-class syntax, so the historical flowchart table
above must not be treated as an ER grammar rule.

### Role and status

Keep role and status distinct. For example, `nodeServer` can define fill and text,
while `statePending` defines a dashed border. Avoid overlapping properties between
classes on the same element; if overlap is intentional, inspect the resolved style.
Include a visible status label such as `TBD` so color is not the only signal.

Use descriptive edge IDs with named edge classes for selected connections instead
of numeric `linkStyle` indexes; see the [reference convention](#naming) and its
renderer compatibility exception. `linkStyle default` is useful for a shared baseline, but
check that layout helpers remain invisible afterward.

### Choosing a palette

Use quoted hex colors in `themeVariables`; prefer readable CSS named colors in
`classDef` where they provide the intended appearance. Retain precise hex colors
for the starter's custom palette. Export backgrounds are an explicit rendering
choice, separate from palette calculation; see the color/background decision table.

Hard-coded fills and text colors must remain readable together on the page the
reader actually has. A theme switch does not automatically redesign explicit
`classDef` colors, and many hosts (GitHub in dark mode, VS Code with a dark theme)
show the diagram on a dark page with a transparent canvas. **Use the light palette
by default;** use the dark one only on request.

**Default: light card** (the [starter template](#starter-template)).

- Set `darkMode: false` and `background: "#ffffff"`, pale fills with dark text,
  and mid-tone strokes and lines.
- Put every node and edge inside a borderless white wrapper subgraph that repeats
  the flowchart's `direction` (see [page-level patterns](#page-level-patterns)).
  The `background` variable alone did not reliably paint the canvas in the MLB
  bracket; the wrapper and a white export canvas do.
- Choose line, border, and status colors with at least 3:1 contrast against both
  `#ffffff` and `#0d1117`, so the parts outside the card still show on a dark page.
  Light grays fail this: `dimgray` edges nearly disappeared on a dark page, and the
  r1.1.1 dark-palette edges scored only 1.7 to 2.6 on white.
- Keep text at least 4.5:1 against its own fill, and give edge labels the white
  `edgeLabelBackground`, so text contrast does not depend on the host page.
- Set every theme variable the diagram relies on, not just a few. Hosts such as
  VS Code pass their own theme colors as `themeVariables`, and front matter
  overrides only the keys it names; see [front matter](#front-matter).

The default palette, with WCAG 2 contrast ratios measured for r1.1.2:

| Use | Fill | Stroke / line | Text | Text on fill | Stroke on white / on `#0d1117` |
| -- | -- | -- | -- | -- | -- |
| Theme defaults | `#eff6ff` | `#2563eb` (border), `#64748b` (lines) | `#0f172a` | 16.40 | 5.17 / 3.66; 4.76 / 3.98 |
| Cluster / site | `#f8fafc` | `#64748b` | `#0f172a` | 17.06 | 4.76 / 3.98 |
| Note | `#fefce8` | `#a16207` | `#0f172a` | 17.26 | 4.76 on its fill |
| `nodeNetwork` | `#eff6ff` | `#2563eb` | `#1e3a8a` | 9.52 | 5.17 / 3.66 |
| `nodeServer` | `#f0fdfa` | `#0f766e` | `#134e4a` | 9.09 | 5.47 / 3.46 |
| `nodeStorage` | `#f5f3ff` | `#7c3aed` | `#4c1d95` | 9.99 | 5.70 / 3.32 |
| `nodeOperator` | `#ecfeff` | `#0e7490` | `#164e63` | 8.76 | 5.36 / 3.53 |
| `nodeExternal` | `#f1f5f9` | `#64748b` | `#1e293b` | 13.35 | 4.76 / 3.98 |
| `edgeData` |  | `#64748b` |  |  | 4.76 / 3.98 |
| `edgeManagement` |  | `#0e7490` |  |  | 5.36 / 3.53 |
| `edgePlanned` (dashed) |  | `#b45309` |  |  | 5.02 / 3.77 |

Optional status classes, when a diagram needs them (keep a visible status word too):

```text
classDef stateOk fill:#f0fdf4,stroke:#15803d,color:#14532d
classDef stateWarning fill:#fefce8,stroke:#a16207,color:#713f12
classDef stateError fill:#fef2f2,stroke:#dc2626,color:#7f1d1d
```

Their text-on-fill ratios are 8.70, 8.38, and 9.16. Named CSS colors work as well
when they meet the same thresholds: the [worked example](#worked-example-network-overlay)
uses `midnightblue` on `aliceblue` (13.84) and `steelblue` edges (4.11 on white,
4.61 on `#0d1117`).

**Opt-in: dark canvas.** Use it only for a known dark host or an opaque dark
export, never for a diagram that may be shown on a light page: its edge colors
score 2.56 (`#94a3b8`), 1.81 (`#22d3ee`), and 1.67 (`#fbbf24`) on white. Start from
the starter template and change:

- Theme variables: `darkMode: true`, `background` `"#0b1120"`, `primaryColor` and
  `mainBkg` `"#17243b"`, `primaryTextColor`, `textColor`, and `titleColor`
  `"#e6edf7"`, `primaryBorderColor`/`nodeBorder` `"#60a5fa"`, `lineColor`
  `"#94a3b8"`, `edgeLabelBackground` and `clusterBkg` `"#111827"`, `clusterBorder`
  `"#475569"`.
- Role classes (fill / stroke / text): `nodeNetwork` `#172b46` / `#60a5fa` /
  `#eff6ff`, `nodeServer` `#113832` / `#2dd4bf` / `#f0fdfa`, `nodeStorage`
  `#29213f` / `#a78bfa` / `#f5f3ff`, `nodeOperator` `#12313d` / `#22d3ee` /
  `#ecfeff`, `nodeExternal` `#202b3d` / `#94a3b8` / `#e2e8f0` (text on fill 11.55
  to 13.84).
- Edges: `edgeData` `#94a3b8`, `edgeManagement` `#22d3ee`, `edgePlanned` `#fbbf24`;
  `groupSite` and `groupLegend` `fill:#111827,stroke:#475569`; `groupCard`
  `fill:#0b1120,stroke:none`. Optionally set `secondaryColor`/`tertiaryColor` to
  `"#111827"` and the note colors to a dark fill with light text.
- Export on `#0b1120` (text on it 15.98).

These conventions standardize names and structure; historical diagram palettes can
remain different where their legends require it.

### Legends

When a diagram uses more than three or four node classes, build the legend inside
the diagram: one swatch node per class, assigned the same class as the nodes it
describes, in a `SG_LEGEND` subgraph with a compact layout verified in the chosen
engine. Do not assume an invisible chain makes a row under ELK. Because
the swatch and the nodes share a `classDef`, the legend cannot drift from the
drawing. Edge meanings, which a node swatch cannot show, still go in a prose legend
below the diagram.

### Subgraph title size

A `classDef` font size does not change a subgraph title. To resize a title, assign
the subgraph a `group` class and target it from `themeCSS` with a descendant
(space) selector:

```text
---
config:
  themeCSS: ".groupTitleLarge .cluster-label { font-size: 28px; }"
---
...
class SG_SITE_A groupTitleLarge
```

Convention: avoid the `>` child combinator in this collection. With the init directive it caused the whole
`themeCSS` value to be dropped without an error; avoid it in front matter too.

A title that looks larger does not prove the rule applied, because outer subgraph
titles are already larger by default. Check the rendered SVG as described in
[verifying a render](#verify-a-render).

### Older class names

Diagrams written before these conventions use shorter class names. Keep them unless a
rename is part of the change; when it is, use these equivalents.

| Older name | Convention | Note |
| -- | -- | -- |
| `host` | `nodeServer` |  |
| `network` | `nodeNetwork` |  |
| `note` | `nodeNote` | Used for legend and annotation nodes |
| `pending` | `statePending` plus a role class | The older class also set fill and text colors |
| `confirmed` | A role class, plus a status class only if verification is shown | The older class mixed device role with verification status |
| `encryptedPath` | `edgeEncrypted` |  |
| `ipsecTunnel` | `edgeIpsecTunnel` |  |
| `titlebig`, `titlemed`, `titlesm` | `groupTitleLarge`, `groupTitleMedium`, `groupTitleSmall` | Update the matching `themeCSS` selectors too |

## Color formats and background decisions

**Official behavior:** Mermaid's [theme documentation](https://mermaid.js.org/config/theming.html#color-and-color-calculation)
limits its color-calculation contract to hex values. **Convention:** use quoted
six-digit `"#RRGGBB"` values for color-related `themeVariables`. YAML accepting
`white` only proves valid YAML; it does not prove Mermaid can derive the intended
palette. Named inputs may happen to work in a tested release without being a
portable theming contract. Non-color settings such as `darkMode` remain booleans.

**CSS convention:** prefer readable named colors in `themeCSS`, or supported
`classDef` properties. Keep exact hex shades where needed.
These values are consumed as CSS, unlike theme color calculations. CSS hex values
are unquoted. For `classDef`, the tested subset is named CSS colors and 3/6-digit
hex. An unescaped `fill:rgb(240,248,255)` control was rejected by the 12.2.0 parser
at the function syntax; normal browser CSS support does not establish support in
Mermaid's `classDef` grammar. Escaped/function variants remain unverified here.

| Context / intention | Choice | Reason / verification |
| -- | -- | -- |
| Color-related `themeVariables` | Quoted `"#RRGGBB"` | Official color-calculation contract; YAML validity alone is insufficient |
| Embedded `themeCSS` rules | Named CSS color, or unquoted hex for precision | Consumed as CSS, not by Mermaid's color calculation |
| `classDef` color | Named CSS color or unquoted hex | Keep semantic role/status classes; test other color-function syntax before use |
| Export canvas | `white` (default); `#0b1120` only for the dark variant | Set by the exporter (render-check page Canvas field, Live Editor, mmdc `-b`), not by the diagram; inspect the output |
| Source-only light flowchart on dark UI | White-filled wrapper containing all nodes and edges | An actual SVG shape backs the content; outside margin may remain transparent |
| Class diagram cardinalities on dark UI | Opaque label backing and dark label text via `themeCSS` | The selector depends on the renderer. Check cardinalities and relationship markers on both host colors |
| Light ER on dark UI | Opaque entities, mid-tone lines, and the `.labelBkg` rule for relationship labels | A white `subgraph SG_CARD` card; it needs Mermaid 11.17.0 or later and failed to render on 11.16.1 |
| Light sequence on dark UI | Light actors plus a native white `rect` message region | Protect messages and notes; check lifelines and arrows outside the region |
| Portable opaque SVG asset | Add a viewBox-sized background rectangle | Actual SVG paint survives inline and image embedding; inspect the resulting asset |
| Transparent SVG / PNG | Explicit transparent export plus light/dark composites | Host background will show through; it is not an opaque light card |

### What paints the background

`themeVariables.background` participates in palette derivation. It does **not**
guarantee a painted root SVG canvas. SVG shapes (`rect`, node/entity backgrounds)
paint their own areas; CSS `background-color` paints the element it actually matches.
The host editor's page background is a separate surface visible through transparent
parts of an inline SVG or transparent image. An SVG can have an opaque content card
and transparent outer margins. PNG may also retain alpha: it is opaque only when
rendered/composited onto an opaque background, not merely because it is PNG.

**Local finding, Mermaid 12.2.0/classic:** `themeCSS`'s `svg { background-color: white; }`
is scoped to `#diagram-id svg`, which does not match the root SVG. The rule can be
present in the SVG while doing nothing. Neither `:root` nor `&` solved root paint
in the audited build. Do not prescribe these as cross-renderer fixes. Match the
compiled selector and check the root's computed background, then inspect pixels.

For exported images, render on `white` and inspect SVG plus PNG. For a portable
SVG, add `<rect width="100%" height="100%" fill="white"/>` as the SVG's first child,
a real background rectangle first in paint order, without changing diagram source.
In this repository, `scripts/opaque_svg.py input.svg --output output-opaque.svg --color white`
does it for you.
Broad host CSS can still affect an inline SVG; embedding the opaque asset with
Markdown image syntax isolates it from the page's selectors. This is the fallback
when a host cannot render the source-only light-card example correctly.

### A white card for every diagram type

The light palette needs a white surface on dark pages, and the canvas cannot
give it. Mermaid sets no background on the root `<svg>`, and it prefixes every
`themeCSS` selector with the diagram's ID as a descendant: `&` becomes
`#id #id`, which matches nothing, so no rule reaches the root. Tested with
Mermaid 12.2.0, 12.3.0, and 11.17.2: `&`, `& `, `&:not(#x)`, `:scope`, `svg`,
`&.statediagram`, `[aria-roledescription]`, and `&[aria-roledescription]` all
left the canvas transparent.

A white shape inside the diagram works instead. Each type has one, measured on
GitHub (12.3.0), in the VS Code 1.149.0 preview, and locally under ELK
(`mermaid/eval/FINDINGS.md`, the r2.0.0 section):

| Type | Card | Layout under ELK | Notes |
| -- | -- | -- | -- |
| Flowchart | `subgraph SG_CARD[" "]` with `fill:#ffffff,stroke:none` | Clean | Repeat the flowchart's `direction` in it |
| State | A wrapper composite `state " " as SG_CARD`, with an untitled body composite `SG_BODY` inside it, both with the same class | Clean | Each composite draws an `outer` rect with a border and a title strip; `themeCSS: ".groupCard rect.outer { stroke: none; fill: #ffffff; }"` hides them (r1.1.7) |
| Class | `namespace SG_CARD`, filled white and untitled through `themeCSS` (`.cluster rect`, `.cluster-label`) | Clean | Renders on Mermaid 11.16.1 too |
| ER | `subgraph SG_CARD[" "]` with the card class and `direction TB` | Labels cover markers; use dagre (r1.1.7) | Fails on Mermaid 11.16.1 ("svg element not in render tree"); needs 11.17.0 or later |
| Sequence | `box rgb(255,255,255)` around all participants, plus the white message `rect` | Not laid out by ELK | A long self-message on the rightmost participant stretched the frames past the box and left a dark notch; a shorter label removed it |

Earlier revisions gave only flowcharts a card, so the other four types drew
their boxes straight on the host's dark page: readable, but without the white
surface the palette assumes.

### Renderer identity and evidence

Distinguish **official documentation**, **versioned local observations**, **actual
editor-extension observations**, **authoring conventions**, and **unverified claims**.
A name such as `mmdc` or its version string does not establish which JavaScript
library or browser ran.

Record renderer and version for every check:

- Render-check page: the Mermaid version it loaded and the browser.
- Mermaid Live Editor: the version an `info` block shows.
- VS Code: its version (built-in Mermaid from 1.121) or the extension ID and version.
- GitHub or GitLab: the version an `info` block shows.
- mmdc: its version and the Mermaid library it resolved to.

Also record requested and observed layout evidence. This guide's own measurements
were made with Mermaid 12.2.0 (through `mmdc` 12.0.0 and a local Playwright
Chromium build); they are evidence, not requirements. Browser dark/light host
simulations are useful regression checks, not certification of those hosts.

## Reusable audit workflow

This is optional, repository-specific tooling; nothing else in this guide needs
it. The [render-check page](#appendix-portable-render-check-page) covers parse,
render, both engines, GitHub mode, and layout counts on any system. This
repository also keeps a regression set in `mermaid/eval/` (test diagrams kept
current with the standard, and every evaluation's findings), run with the harness
in `mermaid/tools/eval/` (`evaluate.py`, a page-driving test, and a GitHub gist
harness) and summarized across revisions in `mermaid/eval/matrix/TEST-MATRIX.md`;
re-run it when the guide
or the local Mermaid changes, or when an `info` block shows GitHub on a new
version. From this repository's `mermaid/`
directory, with Python Playwright, PyYAML, Chromium, and a local full Mermaid
install available:

```bash
python3 -B scripts/audit_mermaid.py GUIDE.md [MORE.md ...] \
  --mermaid-dist node_modules/mermaid/dist \
  --output "$(mktemp -d)" --engines
```

Add `--no-sandbox` only where Chromium's sandbox cannot start, such as some
containers. The runner reads local assets through intercepted requests and blocks
external network requests. It extracts every fenced block with front matter,
records block number and enclosing document section, invokes Mermaid's parser,
renders SVG and transparent/light/dark PNGs at natural dimensions, and writes
`audit.json` plus `audit.md`. Its metadata identifies the local library and browser;
its results separately record CLI/editor checks as untested unless actually run.

The statuses are **PASS**, **FAIL**, **NOT TESTED**, and **NOT SUPPORTED**. Do not
collapse an absent preview or an unmatched optional selector into PASS. The scanner
flags color-format violations, duplicate flowchart declarations, invalid/missing
class references, and unbalanced subgraphs. These are deterministic conservative
checks for this collection's syntax, not a general Mermaid grammar. The actual
Mermaid parser remains authoritative for syntax acceptance.

CSS checks examine retained rules, the **compiled/scoped** selector matches, and
computed declarations. Check the root background independently of node fills.
Unknown configuration keys are compared with this build's defaults and reported
as unsupported/unverified, not silently accepted. Recognized settings can still be
ignored by a diagram type or host; inspect requested versus effective appearance.
The contrast check estimates foreground/background pairs from computed leaf text,
HTML backgrounds, and covering shapes in both host modes. Its 4.5:1 threshold is
a conservative text screening convention, not a full accessibility certification.
Gradients, opacity, nested graphics, and geometry-based background choices require
manual review. Absence of a flagged sample does not prove the drawing is accessible.

Open each changed PNG, including full-resolution wide/tall diagrams. Record visual
review separately: automation leaves it **NOT TESTED**. Do not declare a diagram
visually correct from parsing, CSS retention, selector counts, or contrast estimates
alone. Browser host simulations do not reproduce an unknown extension's CSS.

## Diagram-type styling and minimal light examples

The following examples were rendered with Mermaid 12.2.0 in Chromium. They are
source-level light cards/regions on simulated white and dark hosts, not claims
about GitHub's current build. In a simulated VS Code dark theme, the r1.1.1
versions of the class and ER examples picked up dark boxes or light text from the
editor's theme variables; r1.1.2 sets the variables those examples rely on, which
has not yet been re-checked in VS Code itself. All color-related theme variables
use quoted hex. Export on `white`, or add an actual SVG background rectangle, when
the **whole canvas** must be opaque.

| Type | Configuration and contrast controls | Background and compatibility |
| -- | -- | -- |
| Flowchart | `theme: base`, classic shapes, `layout: elk`, `TB`; role fill/text and edge color | White-filled wrapper contains nodes and edges; verify label/title clearance |
| Class | Opaque class fills, visible connectors, and `themeCSS` for cardinality labels | The tested selector paints the label text area. The surrounding canvas remains transparent |
| ER | Native `erDiagram`, entity/attribute palettes, opaque relationship labels via `themeCSS`, cardinality markers | A white `subgraph SG_CARD` card, which needs Mermaid 11.17.0 or later (it failed on 11.16.1, GitHub's version in Aug. 2026). Entities are opaque; lines stay mid-tone |
| Sequence | Actor, signal, note and lifeline palette; native `sequence` options | A white `box` around all participants plus the white message `rect`; ELK and dagre do not lay out sequences |
| State | Full light theme-variable set, mid-tone `lineColor`, white `edgeLabelBackground` | A top-level white composite `state " " as SG_CARD`. See [state diagrams](#state-diagrams) |

The [flowchart](https://mermaid.js.org/syntax/flowchart.html),
[ER](https://mermaid.js.org/syntax/entityRelationshipDiagram.html), and
[sequence](https://mermaid.js.org/syntax/sequenceDiagram.html) syntax references
have different grammars and controls. A flowchart class recipe is not a sequence
actor-styling API. In particular, ER supports its own classes in current versions;
older renderers may not support the same class/subgraph syntax.

### Flowchart: actual white backing shape

The wrapper is intentionally presentational. Its label is a space, all semantic
connections stay inside it, and its white fill is real SVG paint. It does not
represent ownership or network isolation. The wrapper repeats `direction TB`;
without it, dagre lays the contents out left to right (see
[page-level patterns](#page-level-patterns)).

```mermaid
---
config:
  theme: base
  look: classic
  layout: elk
  # Hex values participate in Mermaid's color calculations.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#f0f8ff"
    mainBkg: "#f0f8ff"
    primaryTextColor: "#191970"
    textColor: "#191970"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
---
%% A source-only light card; wrapper has no domain meaning.
flowchart TB
  subgraph SG_LIGHT[" "]
    %% Repeat the flowchart's direction: dagre turns a wrapper without one.
    direction TB
    CLIENT_APP["Client"]
    SERVICE_API["API"]
    CLIENT_APP -->|"Request"| SERVICE_API
  end
  classDef nodeService fill:aliceblue,stroke:steelblue,color:midnightblue
  classDef groupLight fill:white,stroke:none
  class CLIENT_APP,SERVICE_API nodeService
  class SG_LIGHT groupLight
```

### Class diagrams: cardinality labels on dark pages

A class box can stay readable on a dark page while the `1` and `0..*` labels
beside its relationships fade into the page. In the Orbit example below, the
Mermaid 12.2.0 renderer places each cardinality inside an SVG `<foreignObject>`
under `.edgeTerminals`. The `.edgeTerminals .edgeLabel p` selector gives the text
an opaque white backing and dark ink. Its scope leaves ordinary relationship
labels and class boxes alone. The relationship lines and markers still sit on
the surrounding canvas, so inspect those on both page colors.

This exact block was rendered to SVG and transparent PNG with the npm Mermaid
CLI (`mmdc` 12.0.0, Mermaid 12.2.0) using Puppeteer and Chromium 156.0.8078.79 on
Linux. The SVG retained the scoped rule and six cardinality elements. The PNG
previews showed readable labels on white and `#0d1117` backgrounds. GitHub and
VS Code preview compatibility remains unverified.

When using a different renderer or Mermaid version, check that the selector
matches the rendered cardinality labels and that the foreground and backing
colors take effect. For an opaque export, use a white export background and
inspect the result in the destination viewer.

```mermaid
---
config:
  # Keep class boxes and relationships readable on light or dark pages.
  theme: base
  look: classic
  # Both engines rendered it cleanly.
  layout: elk
  # Give cardinalities an opaque background on dark pages.
  themeCSS: ".edgeTerminals .edgeLabel p { background-color: white; color: midnightblue; }"
  themeVariables:
    # Provide opaque class fills and visible connectors.
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eef2ff"
    mainBkg: "#eef2ff"
    nodeBorder: "#64748b"
    primaryTextColor: "#0f172a"
    textColor: "#0f172a"
    lineColor: "#64748b"
---
%% Show the validated map shape and its workspace context.
classDiagram
  class WORKSPACE["Workspace"]
  class PERSONAL_MAP["Personal map"]
  class SUN["Sun"]
  class PLANET["Planet"]
  class DESTINATION_PLANET["Destination planet"]
  class GROUP_PLANET["Group planet"]
  class MOON["Moon"]
  class ROUTINE["Routine"]
  class RDP_PRESET["RDP preset"]

  WORKSPACE --> "1" PERSONAL_MAP : active map
  PERSONAL_MAP *-- "0..*" SUN
  PERSONAL_MAP *-- "0..*" ROUTINE
  PERSONAL_MAP *-- "0..*" RDP_PRESET
  SUN *-- "0..*" PLANET
  PLANET <|-- DESTINATION_PLANET
  PLANET <|-- GROUP_PLANET
  PLANET *-- "0..*" MOON
```

### ER: headers, compartments, relationships, and markers

Do not reuse `.node .label-container` or old `.er.entityBox` recipes blindly.
The 12.2.0 classic ER renderer in this audit uses `.node .outer-path` for entity
outlines, `.row-rect-odd` / `.row-rect-even` for attributes, `.divider` for cell
boundaries, `.relationshipLine` for connectors, and `marker.er` for cardinalities.
The older `.er.entityBox`, `.er.attributeBoxEven`, `.er.relationshipLine`, and
`.er text` selectors matched nothing in the regression fixture. Accepted config
keys such as `er.fill`/`er.stroke` also did not establish that the requested
header/outline colors were actually used; inspect the rendered styles.

**Dark pages.** By default each relationship label sits on a translucent gray box
(`div.labelBkg`), and dark label text on it was unreadable on `#0d1117` in both
Mermaid 11.16.1 and 12.2.0. `edgeLabelBackground` does not change it; the
`themeCSS` rule in the example below does, in both versions. Do not thicken
`.relationshipLine` to make lines stand out: the crow's-foot markers scale with the
stroke width and covered the labels in the same test.

**No `subgraph` card by default.** An ER `subgraph` needs Mermaid 11.17.0 or later,
and on 11.16.1 (GitHub, Aug. 2026) the block failed to render at all ("svg element
not in render tree"). Use it only for a host you have checked with an `info`
block, or deliver an opaque export.

These are **versioned SVG observations**, not permanent Mermaid selector APIs.
Keep header and attribute fills distinguishable, pair text with each fill, and
check relationship labels, row dividers, crow's-foot paths, and open cardinality
circles independently. Theme defaults are useful even when CSS overrides are used.

```mermaid
---
config:
  theme: base
  look: classic
  layout: dagre
  # Opaque relationship labels for dark pages (the default is translucent gray).
  themeCSS: ".labelBkg, .edgeLabel { background-color: white; }"
  # Explicit header, attribute, text, and line palette.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#f0f8ff"
    primaryTextColor: "#191970"
    textColor: "#191970"
    mainBkg: "#f0f8ff"
    nodeBorder: "#4682b4"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    attributeBackgroundColorOdd: "#ffffff"
    attributeBackgroundColorEven: "#f1f5f9"
---
%% No subgraph card: ER subgraph needs Mermaid 11.17.0+ (GitHub ran 11.16.1 in Aug. 2026).
erDiagram
  ACCOUNT ||--o{ REQUEST : submits
  ACCOUNT {
    int account_id PK
    string name
  }
  REQUEST {
    int request_id PK
    int account_id FK
  }
  classDef nodeEntity stroke:steelblue,color:midnightblue
  class ACCOUNT,REQUEST nodeEntity
```

### Sequence: native controls and tested CSS

The native palette controls actor boxes/text, lifelines, signals, and notes.
In the audited build, `rect.actor` and `text.actor tspan` are distinct targets;
using a broad `.actor { fill: ... }` rule can accidentally affect text. The
[documented sequence classes](https://mermaid.js.org/syntax/sequenceDiagram.html#styling)
include `.actor-line`, `.messageLine0`, `.messageLine1`, `.messageText`, `.note`, and
`.noteText`; their matches and computed styles still need checking in the actual
renderer. Sequence messages and participant order are semantic, so do not change
them to imitate a flowchart orientation. Native `rect rgb(...)` syntax is a
sequence-region color, not a `themeVariables` value or a `classDef` declaration.

```mermaid
---
config:
  theme: base
  look: classic
  # Sequence uses its native renderer, not flowchart layout settings.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    actorBkg: "#f0f8ff"
    actorTextColor: "#191970"
    actorBorder: "#64748b"
    actorLineColor: "#64748b"
    signalColor: "#64748b"
    signalTextColor: "#191970"
    noteBkgColor: "#ffffff"
    noteTextColor: "#191970"
---
%% White backing for messages; actors have their own opaque fills.
sequenceDiagram
  participant CLIENT as Client
  participant API as API
  rect rgb(255,255,255)
    CLIENT->>API: Submit request
    API-->>CLIENT: Accepted
    Note over CLIENT,API: Messages have a white backing
  end
```

The flowchart and ER examples retain this edition's `classDef`/`class` conventions;
sequence styling uses its native supported palette and region syntax.

#### Sequence text over lifelines: a white halo

Mermaid draws message and fragment text with no background, so a lifeline that
a message passes on its way runs through the letters: in the sequence template,
through eight labels (outside review 03 saw it in a DHCP exchange through a
relay). The template gives that text a white halo, a stroke painted behind the
letters:

```yaml
themeCSS: ".messageText, .loopText, .loopText tspan { paint-order: stroke; stroke: #ffffff; stroke-width: 8px; stroke-linejoin: round; }"
```

`.loopText tspan` is needed because Mermaid's own stylesheet sets `stroke: none`
on a fragment label's tspan, which overrides a stroke inherited from
`.loopText`; review 03's rule without it left every fragment label crossed. The
width matters. Measured with `tools/diag/lifeline_text.py` (`mermaid/eval/FINDINGS.md`,
"outside review 03"), the line showed in 98% of the rows inside the template's
crossed labels with no halo and 5% with the 8 px halo on Mermaid 12.3.0, and in
19% of them in VS Code 1.149.0's drawing, whose font leaves wider gaps between
letters; a 4 px halo left about three times as much as 8 px. What remains sits
just above and below the letters and in gaps between them. GitHub (12.3.0) and
VS Code apply the rule. The render check does not measure sequence text, so
look at it.

## Starter template

The starter template uses the default light palette inside a white wrapper card, so
its nodes, labels, and edges stay readable on light and dark host pages. A
`background` theme variable alone does not paint the outer canvas; export on
`white` for an opaque image. For the dark variant, swap in the values from
[choosing a palette](#choosing-a-palette).

This example shows two sites, a carrier connection, a management path, and a planned
backup server. It demonstrates front matter, stable IDs, named edges, separate
role/status classes, and the shared light palette. Replace the example topology with
verified relationships; these connections do not specify firewall rules, VLANs,
redundancy, or actual capacity.

Named-edge syntax was checked with `mmdc 12.0.0`. The template's diagram was
rendered on GitHub (Mermaid 12.3.0) under ELK and dagre with no crossings, edges
through nodes, or edges through titles; also check the intended Markdown viewer. Copy the whole block so its configuration and style assignments travel with it.

```mermaid
---
# Explicit class colors at the bottom supplement the theme; changing only
# the theme will not recolor those classes. Light default: export on white.
# For the dark variant see "Choosing a palette".
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the selector/shape contract; Mermaid 12 defaults to neo.
  look: classic
  # ELK is the default; also check a dagre copy, which Mermaid 11 hosts
  # without ELK draw instead. No curve is set: ELK ignores it.
  layout: elk
  # Hex colors are quoted: an unquoted # starts a YAML comment.
  # Set every variable the diagram relies on: hosts such as VS Code pass their
  # own theme colors, and front matter overrides only the keys it names.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eff6ff"
    primaryTextColor: "#0f172a"
    primaryBorderColor: "#2563eb"
    secondaryColor: "#f1f5f9"
    tertiaryColor: "#f8fafc"
    mainBkg: "#eff6ff"
    nodeBorder: "#2563eb"
    textColor: "#0f172a"
    titleColor: "#0f172a"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    clusterBkg: "#f8fafc"
    clusterBorder: "#64748b"
    noteBkgColor: "#fefce8"
    noteTextColor: "#0f172a"
    noteBorderColor: "#a16207"
  flowchart:
    nodeSpacing: 35
    rankSpacing: 55
---
%% Two sites joined by a carrier network, with a management path and a
%% planned backup server. Replace with verified topology before use.
flowchart TB
  %% 0. White card behind everything, so the diagram reads on a dark page.
  %% Presentational only: it carries no ownership or network meaning.
  subgraph SG_CARD[" "]
    %% Repeat the flowchart's direction: dagre turns a wrapper without one.
    direction TB

    %% 1. Ownership: declare each full node label once inside its site.
    %% Change quoted labels freely; keep IDs stable for edges and class assignments.
    %% SG_ identifies a boundary, not another device or a security guarantee.
    subgraph SG_SITE_A["Site A - application services"]
      SITE_A_ADMIN_01["Admin workstation"]
      SITE_A_SW_01["Access switch"]
      SITE_A_FW_01["Edge firewall / router"]
      SITE_A_APP_01["Application server"]
      SITE_A_DB_01[("Application database")]
    end

    %% The carrier is outside both sites; its internal topology is out of scope.
    WAN_CARRIER["Carrier network"]

    subgraph SG_SITE_B["Site B - backup services"]
      SITE_B_FW_01["Edge firewall / router"]
      SITE_B_SW_01["Access switch"]
      SITE_B_BACKUP_01["Backup server - PLANNED"]
    end

    %% Legend swatches reuse the device role classes below. No invisible chain:
    %% under dagre a chain stretched the legend across every rank; without one
    %% the swatches packed compactly under both engines.
    subgraph SG_LEGEND["Node roles"]
      direction TB
      LEGEND_NETWORK["Network"]
      LEGEND_SERVER["Server"]
      LEGEND_STORAGE[("Storage")]
      LEGEND_OPERATOR["Operator"]
      LEGEND_EXTERNAL["External"]
    end

    %% 2. Data path: solid double arrows mean bidirectional connectivity.
    %% Labels describe link purpose, not measured speed or verified access policy.
    %% Name edges that share styles; names survive unrelated edge insertions.
    %% Each chain is written from inside a site toward the carrier, so both WAN
    %% links leave through the bottom of their site and never cross a site title.
    SITE_A_APP_01 edge_site_a_app_sw_data@<-->|"Service network"| SITE_A_SW_01
    SITE_A_DB_01 edge_site_a_db_sw_data@<-->|"Database network"| SITE_A_SW_01
    SITE_A_SW_01 edge_site_a_sw_fw_data@<-->|"LAN transit"| SITE_A_FW_01
    SITE_A_FW_01 edge_site_a_fw_carrier_data@<-->|"WAN uplink"| WAN_CARRIER
    SITE_B_FW_01 edge_site_b_fw_carrier_data@<-->|"WAN uplink"| WAN_CARRIER
    SITE_B_SW_01 edge_site_b_sw_fw_data@<-->|"LAN transit"| SITE_B_FW_01

    %% 3. Logical management path: dotted arrow identifies the initiating host.
    %% It does not imply a separate cable or the absence of return traffic.
    SITE_A_ADMIN_01 edge_site_a_admin_fw_management@-.->|"HTTPS / SSH management"| SITE_A_FW_01

    %% 4. Planned connection: the dashed line and label both indicate future work.
    %% Do not imply that backups already run merely because this node is present.
    SITE_B_BACKUP_01 edge_site_b_backup_sw_planned@---|"Planned attachment"| SITE_B_SW_01
  end

  %% 5. Layout helpers: none are needed here. Add them only after rendering.
  %% Keep any future ~~~ links in the owning group, name them layout_*, and
  %% assign classDef layoutOnly opacity:0 if global strokes make them visible.
  %% A layout link must never substitute for an actual prerequisite or data path.

  %% 6. Node roles: pale fill, dark text (8.7:1 or better), mid-tone border.
  %% Status is separate below; role classes deliberately leave dash patterns unset.
  classDef nodeNetwork fill:#eff6ff,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
  classDef nodeServer fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeStorage fill:#f5f3ff,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
  classDef nodeOperator fill:#ecfeff,stroke:#0e7490,color:#164e63,stroke-width:2px
  classDef nodeExternal fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:2px

  %% Status changes the border pattern without replacing the server's role colors.
  %% When commissioned, remove both this class assignment and the PLANNED label.
  classDef statePending stroke-dasharray:6 4

  %% Edge meaning: preserve labels and patterns so meaning does not rely on color.
  %% Mid-tone strokes stay 3:1 or better on white and on a #0d1117 dark page.
  classDef edgeData stroke:#64748b,stroke-width:2px
  classDef edgeManagement stroke:#0e7490,stroke-width:2px
  classDef edgePlanned stroke:#b45309,stroke-width:2px,stroke-dasharray:6 4
  classDef groupCard fill:#ffffff,stroke:none
  classDef groupSite fill:#f8fafc,stroke:#64748b,stroke-width:1px
  classDef groupLegend fill:#ffffff,stroke:#64748b,stroke-width:1px

  %% 7. Assignments: keep these synchronized when deleting or renaming elements.
  %% A node may have a role and a status, each in its own class statement.
  class SITE_A_SW_01,SITE_A_FW_01,SITE_B_FW_01,SITE_B_SW_01 nodeNetwork
  class SITE_A_APP_01,SITE_B_BACKUP_01 nodeServer
  class SITE_A_DB_01 nodeStorage
  class SITE_A_ADMIN_01 nodeOperator
  class WAN_CARRIER nodeExternal
  class SITE_B_BACKUP_01 statePending
  class SG_CARD groupCard
  class SG_SITE_A,SG_SITE_B groupSite
  class LEGEND_NETWORK nodeNetwork
  class LEGEND_SERVER nodeServer
  class LEGEND_STORAGE nodeStorage
  class LEGEND_OPERATOR nodeOperator
  class LEGEND_EXTERNAL nodeExternal
  class SG_LEGEND groupLegend

  class edge_site_a_app_sw_data,edge_site_a_db_sw_data,edge_site_a_sw_fw_data edgeData
  class edge_site_a_fw_carrier_data,edge_site_b_fw_carrier_data,edge_site_b_sw_fw_data edgeData
  class edge_site_a_admin_fw_management edgeManagement
  class edge_site_b_backup_sw_planned edgePlanned
```

**Legend:** solid double arrows show bidirectional data connectivity; the dotted
arrow shows management initiation; the dashed line shows a planned attachment. Line
patterns carry the meaning, so it survives without color. The backup server's dashed
border and `PLANNED` label describe its status, not its role. Site boxes group
ownership; they do not establish network isolation.

To adapt the template:

1. Replace site names, devices, and labels; add addresses or interfaces only when useful.
1. Update real connections and their labels before adjusting layout. A connection to
   a site box means something different from a connection to its firewall.
   Write each chain from inside the site toward the shared network so that uplinks
   leave through the bottom of the site box instead of crossing its centered title.
1. Keep every new node and edge inside `SG_CARD`, and add each new element to the
   appropriate class assignments. If a planned component becomes active, update its
   label, status assignment, and planned edge together.
1. Render the complete diagram, then follow [Layout](#layout) if placement is wrong.
1. Inspect labels, arrowheads, dashed status borders, and containment in the target
   viewer, on white and on a dark page color such as `#0d1117`. Export on `white`
   for an opaque image.

## Worked example: network overlay

This light-card flowchart is the transport view from the
[Tailscale on Debian 13 guide](../remote-access/tailscale-debian-13.md#transport-view),
reduced to what it teaches. Where the [starter template](#starter-template) shows
site boundaries and role classes, this one shows the patterns from
[labels and relationships](#labels-and-relationships) together:

- `flowchart TB` with a wrapper subgraph that repeats its `direction`
  ([page-level patterns](#page-level-patterns)).
- Shared hops (both NATs) on the outside and three
  [alternative routes](#alternative-paths) between them, numbered by precedence
  and grouped in `SG_PATHS`.
- [Two-way edges](#one-edge-per-relationship) (`<-->`) with IDs and classes.
- Role classes named for meaning (`nodeEndpoint`, `nodeBoundary`, `edgeRelay`) in
  pale fills with dark text, so it reads on a light or dark page.
- The engine choice and its reason in the front matter: this diagram keeps
  dagre, an exception to the ELK default.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  look: classic
  # dagre, chosen after rendering both: it keeps routes 1-2-3 left to right;
  # ELK drew them 3-2-1.
  layout: dagre
  # Light card: hex values participate in Mermaid's color calculations.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#f0f8ff"
    mainBkg: "#f0f8ff"
    primaryTextColor: "#191970"
    textColor: "#191970"
    titleColor: "#191970"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    clusterBkg: "#f8fafc"
    clusterBorder: "#64748b"
  # Top-level key in Mermaid 12; flowchart.htmlLabels kept for Mermaid 11 hosts.
  htmlLabels: true
  flowchart:
    htmlLabels: true
---
%% Data-plane paths only. Every path crosses both NATs; the three middle
%% routes are alternatives, tried in order: direct, peer relay, DERP.
flowchart TB
  subgraph SG_CARD[" "]
    %% Repeat the flowchart direction: dagre turns a wrapper without one.
    direction TB
    CLIENT_NODE["Client node"]
    CLIENT_NAT["Client NAT<br/>or firewall"]

    %% Untitled: the middle route entered through a centered title.
    subgraph SG_PATHS[" "]
      DIRECT_PATH["Direct UDP<br/>NAT traversal"]
      PEER_RELAY["Peer relay<br/>optional"]
      DERP_RELAY["DERP relay<br/>fallback"]
    end

    HOST_NAT["Host NAT<br/>or firewall"]
    DEBIAN_HOST["Debian node"]

    CLIENT_NODE edge_client_nat_wireguard@<-->|"WireGuard"| CLIENT_NAT

    CLIENT_NAT edge_client_nat_direct@<-->|"1 preferred"| DIRECT_PATH
    DIRECT_PATH edge_direct_host_nat@<--> HOST_NAT
    CLIENT_NAT edge_client_nat_peer_relay@<-->|"2 if configured"| PEER_RELAY
    PEER_RELAY edge_peer_relay_host_nat@<--> HOST_NAT
    CLIENT_NAT edge_client_nat_derp@<-->|"3 last resort"| DERP_RELAY
    DERP_RELAY edge_derp_host_nat@<--> HOST_NAT

    HOST_NAT edge_host_nat_host_wireguard@<-->|"WireGuard"| DEBIAN_HOST
  end

  classDef nodeEndpoint fill:aliceblue,stroke:steelblue,color:midnightblue,stroke-width:2px
  classDef nodeNetwork fill:honeydew,stroke:seagreen,color:darkgreen,stroke-width:2px
  classDef nodeBoundary fill:whitesmoke,stroke:dimgray,color:black,stroke-width:2px

  classDef edgeEncrypted stroke:steelblue,stroke-width:3px
  classDef edgeRelay stroke:seagreen,stroke-width:2px

  classDef groupCard fill:white,stroke:none
  classDef groupScope fill:#f8fafc,stroke:#64748b,stroke-width:1px

  class CLIENT_NODE,DEBIAN_HOST nodeEndpoint
  class DIRECT_PATH,PEER_RELAY,DERP_RELAY nodeNetwork
  class CLIENT_NAT,HOST_NAT nodeBoundary

  class edge_client_nat_wireguard,edge_host_nat_host_wireguard edgeEncrypted
  class edge_client_nat_direct,edge_direct_host_nat edgeEncrypted
  class edge_client_nat_peer_relay,edge_peer_relay_host_nat edgeRelay
  class edge_client_nat_derp,edge_derp_host_nat edgeRelay

  class SG_CARD groupCard
  class SG_PATHS groupScope
```

**Legend:** the shaded box holds the three alternative paths between the NATs,
tried in the numbered order. Blue paths carry WireGuard traffic directly between
the NATs; green paths go through a relay. All three carry the same end-to-end
encrypted packets.

Three node classes need no in-diagram legend ([legends](#legends)); edge meaning
goes in the prose line above because a node swatch cannot show a line style. The
same IDs (`CLIENT_NODE`, `DEBIAN_HOST`, `PEER_RELAY`, `DERP_RELAY`) appear in the
guide's other two diagrams, so a reader can match them across views.

## Review before sharing

**A clean render is not a correct diagram.** In the r1.0.9 tests, three diagrams
rendered without errors and were still wrong: arrows that contradicted the
document's own rules, a missing write step and missing failure paths in a sequence,
and states that a layout engine had moved out of their composite. Check meaning
separately from rendering:

- **Compare every arrow and transition with the source of truth** (the code, the
  configuration, or the system being drawn), not with your memory of it. Cite the
  source in the prose where you can.
- **Read the diagram against the surrounding prose.** If the text says only the store
  writes the map, no arrow may show a screen writing it.
- **Check what the layout did to grouping.** A node drawn outside its box, or a box
  drawn empty, changes what the diagram claims even when the source is right.
- **Show failure paths** in sequence and state diagrams when the reader will rely on
  them (`alt`, `opt`, error states), not only the happy path.
- **Check that alternative routes cross the same shared hops**, and that their
  labels state precedence. A route drawn around a hop claims it skips it; see
  [alternative paths](#alternative-paths).
- **Check each arrow's direction against what flows.** Configuration points into
  the service that loads it. Check every `optional` label against
  [labels must stay true](#labels-must-stay-true).

Then the mechanical checks:

- Confirm each node's label is defined once and all IDs are distinct.
- Use descriptive, stable IDs rather than numeric or order-based names. Reference
  styled edges by ID and named class; document any renderer compatibility exception
  requiring numeric `linkStyle` indexes and recheck those indexes after edge edits.
- Check that every class assignment names an existing element and defined class.
- Recheck assignments after removing or renaming an edge or node.
- Verify arrows, labels, and legends describe the real workflow or topology.
- Confirm the front matter is the block's first line and every hex color in it is quoted.
- Check emoji against [emoji in labels](#emoji-in-labels): labels only, each beside
  matching text, from the vocabulary, with no shortcodes or multi-part sequences.
- Check for bare `%%` comment lines: `grep -nE '^\s*%%\s*$' file.md` prints nothing.
- Check for inline class assignments in new diagrams: `grep -n ':::' file.md` prints
  nothing inside Mermaid blocks.
- Count `subgraph` and `end` lines; the two numbers must match. A misplaced `end`
  silently nests a sibling inside another subgraph, and inconsistent indentation
  hides it: `grep -cE '^\s*subgraph\b' file.md; grep -cE '^\s*end\s*$' file.md`.
- After moving a node to a different subgraph, search for its ID in every `~~~`
  chain. A stale chain can collapse a subgraph to a sliver or pull the node back
  into its old box.
- Render in the target viewer, and on the render-check page in GitHub mode
  (`?github=1`), and inspect wrapping, containment, arrowheads, and contrast.
- Check the page's layout counts. Aim for 0 edges through subgraph titles and 0
  through nodes; treat any crossing as a prompt to try the [layout levers](#layout),
  starting with edge direction.
- Check that the flowchart is `TB` unless it is a short linear chain; see
  [direction](#direction-top-to-bottom-by-default).
- Check that no two neighboring edges carry the same label; see
  [do not repeat a label](#do-not-repeat-a-label-on-neighboring-edges).
- Treat any flagged or printed error as a failure even when a drawing appears: `CHECK`
  on the render-check page, an `Error` line from mmdc, or a console error.
- Check that `layout` is `elk`, or that a `dagre` choice has its reason in the
  front matter. Render a dagre copy too (the render-check page's "as written +
  elk + dagre"), since hosts without ELK fall back to it. A state diagram that
  must render on a Mermaid 11 host without ELK needs `layout: dagre`; see
  [state diagrams](#state-diagrams).
- Check that every wrapper subgraph declares the same `direction` as the flowchart,
  then confirm the dagre render runs the declared way (wider than tall for `LR`).
  Without it, dagre turns the drawing 90°; see [page-level patterns](#page-level-patterns).
- Check that no two edges join the same pair of nodes in opposite directions with
  the same meaning; merge them into one [two-way edge](#one-edge-per-relationship).
- In sequence diagrams, search message text for `;`.
- In state diagrams, check that no arrow from outside a nested composite targets a
  state inside it, and that parallel regions use `--` inside one composite.
- Every diagram may be read on a dark page. Check it on a dark canvas such as
  `#0d1117`: set the render-check page's Canvas field, or export with mmdc
  `-b transparent` and composite the PNG over the dark color, for example
  `magick out.png -background '#0d1117' -flatten out-on-dark.png`
  (ImageMagick 6: `convert`). Without ImageMagick, Pillow does the same:
  `python3 -c "from PIL import Image; i=Image.open('out.png').convert('RGBA'); b=Image.new('RGBA',i.size,(13,17,23,255)); b.alpha_composite(i); b.convert('RGB').save('out-on-dark.png')"`.
  Check the parts outside any white backing: in a tested state diagram, the outer
  start dot and its arrow nearly vanished on the dark color.
- Check contrast: lines and borders at least 3:1 on both `#ffffff` and `#0d1117`,
  and text at least 4.5:1 on its own fill (see [choosing a palette](#choosing-a-palette)).
- Check that the front matter sets `theme`, `look`, `layout`, and every theme
  variable the diagram relies on, so host theme colors cannot leak in.
- For ER diagrams, check relationship labels on the dark canvas: without the
  `.labelBkg` rule they sit on translucent gray. Do not use the ER `subgraph` card
  where a host may run Mermaid older than 11.17.0.
- For class diagrams on both page themes, check cardinality labels and
  relationship markers on each background. Confirm that any `themeCSS` selector
  matches the cardinality labels in the intended viewer.
- Confirm styles and `themeCSS` rules in the rendered SVG rather than by eye; see
  [verifying a render](#verify-a-render).
- Record what was actually verified: source accuracy, a successful render, measured
  layout, and visual inspection are separate claims. Note the viewer and its Mermaid
  version.

See the [authoring reference](mermaid-reference.md) for fuller syntax examples.
Official references: [flowchart syntax, IDs, and classes](https://mermaid.js.org/syntax/flowchart.html),
[configuration](https://mermaid.js.org/config/configuration.html),
and [theme configuration](https://mermaid.js.org/config/theming.html).

## Appendix: Rename and verification procedures

### Rename an ID

A plain find-and-replace can rewrite label and title text as well as the ID; the
archived formatting lessons r1.0.6 record both cases. This script changes an ID only inside Mermaid blocks, only as a whole token,
and never inside a quoted label:

````bash
python3 - diagram.md SITE_B_SW_01 SITE_B_SW_02 <<'EOF'
import re, sys
path, old, new = sys.argv[1:]
token = re.compile(rf'(?<![\w-]){re.escape(old)}(?![\w-])')
lines, inside, count = [], False, 0
for line in open(path, encoding='utf-8'):
    if line.strip() == '```mermaid':
        inside = True
    elif inside and line.startswith('```'):
        inside = False
    elif inside:
        parts = re.split(r'("[^"]*")', line)
        for i in range(0, len(parts), 2):
            parts[i], n = token.subn(new, parts[i])
            count += n
        line = ''.join(parts)
    lines.append(line)
open(path, 'w', encoding='utf-8').writelines(lines)
print(f'{count} replacement(s) of {old} -> {new} outside quoted labels')
EOF
````

Then:

1. Compare the reported count with the declaration, connections, and `class` lines
   you expected to change.
1. Search for the old ID. Any remaining matches should be prose or labels that you
   intend to keep.
1. Search for the corrupted shape, not only the new ID: the new ID or a fragment of
   it inside a quoted label or subgraph title. Confirming that the new ID exists
   says nothing about a label three lines away.
1. Rename related edge IDs, such as `edge_site_b_sw_fw_data`, separately; the script
   does not match an ID embedded in a longer name.
1. Re-render and compare the drawing with the previous render. A damaged title is
   easy to miss in a source diff.

### Verify a render

A successful render proves the syntax was accepted. It does not prove that each
style reached the intended element, and a dropped configuration setting produces
no error.

Get the edited block's SVG from any browser-based renderer: the
[render-check page](#appendix-portable-render-check-page)'s SVG link, the Live
Editor's SVG export, or `mmdc -i diagram.mmd -o review.svg -b white`. Record the
renderer and its Mermaid version. If nothing can render, report the render as
unverified rather than relying on a syntax check.

In the tested class-based flowchart renders, edge class names were consumed and
styles resolved inline. Verify this in the actual renderer; it is not a permanent
SVG-class API.
List each named edge with the styles it received:

```bash
python3 - review.svg <<'EOF'
import re, sys
svg = open(sys.argv[1], encoding='utf-8').read()
for tag in re.findall(r'<path[^>]*\bdata-id="[^"]+"[^>]*>', svg):
    edge = re.search(r'data-id="([^"]+)"', tag).group(1)
    style = re.search(r'style="([^"]*)"', tag)
    applied = re.findall(r'stroke(?:-width|-dasharray)?:[^;\s][^;]*', style.group(1) if style else '')
    print(f'{edge}: {"; ".join(applied) or "(no class style)"}')
EOF
```

Without Python, paste this into the browser's developer console on the
render-check page after a check:

```javascript
[...document.querySelectorAll('path[data-id]')].map(p => `${p.dataset.id}: ${p.getAttribute('style') || '(no class style)'}`).join('\n')
```

For the starter template, every `_data` edge should report `stroke:#64748b`, the
management edge `stroke:#0e7490`, and the planned edge `stroke:#b45309` with
`stroke-dasharray:6 4`.

To confirm the front matter was read, check that the SVG uses the configured canvas
or theme colors rather than Mermaid's defaults; an ignored block renders with the
default theme and no error.

For `themeCSS`, search the SVG for the rule itself. Mermaid's CSS compiler removes
the spaces around braces and after colons, whatever the renderer, so search for
the compacted form:

```bash
grep -o '\.groupTitleLarge \.cluster-label{[^}]*}' review.svg
```

No output means this pattern did not find the rule; inspect the actual style text
before concluding it was dropped. Check punctuation and selector rewriting. Re-render after the last edit, then open the image in the
intended viewer. Neither check replaces looking at the drawing.

## Appendix: Portable render-check page

This page needs no install and runs in any current browser on Windows, macOS, or
Linux. Save it as `mermaid-check.html`, open it, paste a diagram or a whole Markdown
file (or open one), choose a layout mode, and press **Check**. For every `mermaid`
block it reports `rendered` with the diagram type and size, `CHECK` when the SVG has
a negative `width` or `height` (the [errors that exit 0](#errors-that-exit-0)
symptom), or `FAILED` with Mermaid's parse message. Beside each render it counts
edge crossings, edges through nodes that are not their endpoints, and edges
through subgraph titles, and marks any non-zero count. Each render has an SVG
download link, and the **Canvas** field sets the color behind the drawings: check
on `white`, then on `#0d1117`.

- **Version.** It loads Mermaid 12.2.0, the version this guide was tested with.
  Pick another with `?v=12.3.0` in the URL; prefer an exact version at least a couple
  of weeks old. Render an `info` block to confirm what loaded.
- **GitHub mode.** `?github=1` loads Mermaid 12.3.0, the version GitHub reported
  on December 4, 2026, which honors `layout: elk`. It does not reproduce GitHub's
  page CSS. Confirm GitHub's current version with an `info` block there, and pass
  it as `?github=1&v=12.x.y`.
- **ELK.** Mermaid 12 bundles ELK in its full build. For a `?v=11.x` version, the
  page registers `@mermaid-js/layout-elk` 0.2.3, unless `?noelk=1` is given:
  `?v=11.16.1&noelk=1` draws as a Mermaid 11 host without ELK did (GitHub until
  late 2026): flowchart, class, and ER diagrams with `layout: elk` silently
  become dagre, and a state diagram with `layout: elk` reports `FAILED`.
- **Layouts.** "as written + elk + dagre" renders each block three times, changing
  each copy's own front-matter `layout`, as the [layout engine](#layout-engine-elk-or-dagre)
  section asks.
- **Network.** It needs access to `cdn.jsdelivr.net`. Offline, serve local copies of
  the same files over HTTP (for example `python3 -m http.server`); browsers block
  module imports from `file://` paths.
- **Counts are heuristics.** Paths are sampled every 4 px, crossings within 14 px of
  an edge's own endpoints are ignored, and node boxes are bounding rectangles, so a
  round or cylinder shape can over-count. Look at every flagged drawing.
- **Limits.** It renders with `securityLevel: 'strict'`. It cannot catch console
  errors that are not thrown, so also look at the drawing and the browser's
  developer console. In a test with `?v=11.12.0`, the ER example failed with "svg
  element not in render tree", a Mermaid 11 limit rather than a fault in the page.

Tested for r1.1.2 from `file://` in a Chromium-based browser (Brave). With Mermaid
12.2.0, the r1.1.1 guide's six diagrams rendered under all three layout modes and a
deliberately broken block reported its parse error; with 11.12.0, ELK registration
worked. For r1.1.3, the GitHub mode and layout counts were added and checked
against the evaluation harness (same counts on the same diagrams). For r1.1.4,
GitHub mode moved to 12.3.0 and `?noelk=1` was added. Not tested in
Firefox or Safari.

````html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mermaid render check</title>
<style>
  body { font: 14px/1.4 system-ui, sans-serif; margin: 16px; background: #f6f8fa; color: #1f2328; }
  textarea { width: 100%; height: 14em; font: 13px ui-monospace, monospace; box-sizing: border-box; }
  .bar { display: flex; flex-wrap: wrap; gap: 8px 16px; align-items: center; margin: 8px 0; }
  .block { border: 1px solid #d0d7de; border-radius: 6px; margin: 16px 0; padding: 8px; background: #fff; }
  .ok { color: #1a7f37; } .fail { color: #cf222e; } .warn { color: #9a6700; }
  .canvas { overflow: auto; padding: 12px; margin-top: 8px; }
  pre { white-space: pre-wrap; margin: 4px 0; }
</style>
</head>
<body>
<h1>Mermaid render check</h1>
<p>Mermaid <b id="ver"></b> from jsDelivr. Change it with <code>?v=12.3.0</code> in the URL;
  <code>?github=1</code> loads Mermaid 12.3.0, as GitHub ran it in Dec. 2026;
  <code>?v=11.16.1&amp;noelk=1</code> draws as a Mermaid 11 host without ELK.
  Paste one diagram or a whole Markdown file (every <code>```mermaid</code> block is checked), or open a file.</p>
<textarea id="src" spellcheck="false"></textarea>
<div class="bar">
  <input type="file" id="file" accept=".md,.mmd,.markdown,.txt">
  <label>Layout <select id="layout">
    <option value="">as written</option>
    <option value="both">as written + elk + dagre</option>
    <option value="elk">force elk</option>
    <option value="dagre">force dagre</option>
  </select></label>
  <label>Canvas <input id="bg" value="white" size="9"></label>
  <button id="go">Check</button>
</div>
<div id="summary"></div>
<div id="out"></div>

<script type="module">
// Pin an exact version. Mermaid 12+ bundles ELK; 11.x needs @mermaid-js/layout-elk.
// GitHub mode: the version GitHub reported in Dec. 2026, which honors layout: elk.
// noelk: skip the 11.x ELK loader. layout: elk then becomes dagre, except that
// a state diagram fails ("Unknown layout algorithm: elk").
const params = new URLSearchParams(location.search);
const GITHUB = params.has('github');
const NOELK = params.has('noelk');
const VERSION = params.get('v') || (GITHUB ? '12.3.0' : '12.2.0');
const ELK_FOR_11 = '0.2.3';
const ELK_LOADED = parseInt(VERSION, 10) >= 12 || !NOELK;
document.getElementById('ver').textContent = VERSION + (GITHUB ? ' (GitHub mode)' : '') + (ELK_LOADED ? '' : ' (no ELK)');
const mermaid = (await import(`https://cdn.jsdelivr.net/npm/mermaid@${VERSION}/dist/mermaid.esm.min.mjs`)).default;
if (parseInt(VERSION, 10) < 12 && !NOELK) {
  const elk = (await import(`https://cdn.jsdelivr.net/npm/@mermaid-js/layout-elk@${ELK_FOR_11}/dist/mermaid-layout-elk.esm.min.mjs`)).default;
  mermaid.registerLayoutLoaders(elk);
}
mermaid.initialize({ startOnLoad: false, securityLevel: 'strict' });

const $ = (id) => document.getElementById(id);
const esc = (s) => s.replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));

function blocksOf(text) {
  const found = [...text.matchAll(/^```mermaid[^\n]*\n([\s\S]*?)^```/gm)].map((m) => m[1]);
  return found.length ? found : [text];
}

// Change the copy's own front-matter layout, as the guide asks, not a global override.
function withLayout(src, layout) {
  const fm = src.match(/^---\n([\s\S]*?)\n---\n/);
  if (!fm) return `---\nconfig:\n  layout: ${layout}\n---\n${src}`;
  let body = fm[1];
  if (/^\s*layout:/m.test(body)) body = body.replace(/^(\s*)layout:.*$/m, `$1layout: ${layout}`);
  else if (/^config:/m.test(body)) body = body.replace(/^config:.*$/m, `config:\n  layout: ${layout}`);
  else body += `\nconfig:\n  layout: ${layout}`;
  return `---\n${body}\n---\n` + src.slice(fm[0].length);
}

// Layout metrics on the drawn SVG: edge crossings away from shared endpoints,
// edges through a node that is not their endpoint, and edges through a subgraph title's text.
function metrics(svg) {
  const outer = (els) => els.filter((e) => !els.some((o) => o !== e && o.contains(e)));
  const paths = [...new Set(svg.querySelectorAll('path[data-id], path.transition, path.relation, path.relationshipLine, g.edgePaths path, path.flowchart-link'))]
    .filter((p) => p.getTotalLength() > 1 && getComputedStyle(p).opacity !== '0' && !(p.getAttribute('style') || '').includes('opacity:0'));
  const polys = paths.map((p) => {
    const L = p.getTotalLength(), k = Math.max(2, Math.ceil(L / 4)), m = p.getScreenCTM(), pts = [];
    for (let i = 0; i <= k; i++) { const q = p.getPointAtLength((L * i) / k); pts.push({ x: q.x * m.a + q.y * m.c + m.e, y: q.x * m.b + q.y * m.d + m.f }); }
    return pts;
  });
  const boxes = (sel) => outer([...svg.querySelectorAll(sel)]).map((e) => e.getBoundingClientRect()).filter((r) => r.width > 2 && r.height > 2);
  const nodes = boxes('g.node, g.statediagram-state, g.classGroup');
  // A title's visible text, without padding or spaces (a padded title can sit off center).
  const textBox = (el) => {
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n, r = null;
    while ((n = w.nextNode())) {
      const s = n.data.search(/\S/); if (s < 0) continue;
      const g = document.createRange(); g.setStart(n, s); g.setEnd(n, n.data.search(/\S\s*$/) + 1);
      const b = g.getBoundingClientRect();
      r = r ? { left: Math.min(r.left, b.left), top: Math.min(r.top, b.top), right: Math.max(r.right, b.right), bottom: Math.max(r.bottom, b.bottom) } : b;
    }
    return r;
  };
  const titles = outer([...svg.querySelectorAll('g.cluster-label, .cluster-label')]).map(textBox).filter(Boolean);
  const inside = (p, r, pad) => p.x > r.left + pad && p.x < r.right - pad && p.y > r.top + pad && p.y < r.bottom - pad;
  const near = (a, b, d) => Math.hypot(a.x - b.x, a.y - b.y) < d;
  const cross = (a, b, c, d) => {
    const den = (b.x - a.x) * (d.y - c.y) - (b.y - a.y) * (d.x - c.x);
    if (Math.abs(den) < 1e-9) return null;
    const t = ((c.x - a.x) * (d.y - c.y) - (c.y - a.y) * (d.x - c.x)) / den, u = ((c.x - a.x) * (b.y - a.y) - (c.y - a.y) * (b.x - a.x)) / den;
    return t > 0 && t < 1 && u > 0 && u < 1 ? { x: a.x + t * (b.x - a.x), y: a.y + t * (b.y - a.y) } : null;
  };
  let crossings = 0, through = 0, titleHits = 0;
  for (let i = 0; i < polys.length; i++) for (let j = i + 1; j < polys.length; j++) {
    const A = polys[i], B = polys[j], ends = [A[0], A.at(-1), B[0], B.at(-1)], hits = [];
    for (let a = 0; a < A.length - 1; a++) for (let b = 0; b < B.length - 1; b++) {
      const h = cross(A[a], A[a + 1], B[b], B[b + 1]);
      if (h && !ends.some((e) => near(e, h, 14)) && !hits.some((x) => near(x, h, 10))) hits.push(h);
    }
    crossings += hits.length;
  }
  for (const P of polys) {
    const own = nodes.filter((r) => inside(P[0], r, -6) || inside(P.at(-1), r, -6));
    through += nodes.filter((r) => !own.includes(r) && P.some((p) => inside(p, r, 3))).length;
    titleHits += titles.filter((r) => P.some((p) => inside(p, r, 0))).length;
  }
  return { crossings, through, titleHits };
}

let n = 0;
async function check(label, src) {
  const box = document.createElement('div');
  box.className = 'block';
  $('out').append(box);
  const id = `check${++n}`;
  try {
    const parsed = await mermaid.parse(src);
    const { svg } = await mermaid.render(id, src);
    const vb = svg.match(/viewBox="[\d.-]+ [\d.-]+ ([\d.]+) ([\d.]+)"/);
    const size = vb ? `${Math.round(vb[1])} x ${Math.round(vb[2])}` : 'size unknown';
    // A negative width/height is the "error that exits 0" pattern: a box went missing.
    const bad = svg.match(/\b(?:width|height)="-[\d.]+"/g);
    const status = bad ? `<span class="warn">CHECK: ${bad.length} negative size attribute(s)</span>` : '<span class="ok">rendered</span>';
    box.innerHTML = `<b>${label}</b> ${status} &middot; ${parsed.diagramType} &middot; ${size}
      &middot; <span class="m"></span>
      &middot; <a download="${id}.svg" href="data:image/svg+xml;charset=utf-8,${encodeURIComponent(svg)}">SVG</a>
      <div class="canvas" style="background:${esc($('bg').value)}">${svg}</div>`;
    const m = metrics(box.querySelector('.canvas svg'));
    const flagged = m.crossings || m.through || m.titleHits;
    box.querySelector('.m').innerHTML = `<span class="${flagged ? 'warn' : 'ok'}">crossings ${m.crossings}, through nodes ${m.through}, through titles ${m.titleHits}</span>`;
    box.dataset.metrics = JSON.stringify(m);
    return !bad;
  } catch (e) {
    document.getElementById('d' + id)?.remove();
    box.innerHTML = `<b>${label}</b> <span class="fail">FAILED</span><pre>${esc(String(e.message || e))}</pre>`;
    return false;
  }
}

async function run() {
  $('out').replaceChildren();
  n = 0;
  const blocks = blocksOf($('src').value.replace(/\r\n/g, '\n'));
  const mode = $('layout').value;
  let good = 0, total = 0;
  for (const [i, b] of blocks.entries()) {
    const variants = mode === 'both' ? [['', b], ['elk', withLayout(b, 'elk')], ['dagre', withLayout(b, 'dagre')]]
      : mode ? [[mode, withLayout(b, mode)]] : [['', b]];
    for (const [lay, src] of variants) {
      total++;
      if (await check(`Block ${i + 1}${lay ? ' (layout: ' + lay + ')' : ''}`, src)) good++;
    }
  }
  $('summary').innerHTML = `<p class="${good === total ? 'ok' : 'fail'}">Mermaid ${VERSION}${GITHUB ? ' (GitHub mode)' : ''}: ${good} of ${total} render(s) clean.
    Rendered in this browser only; look at every drawing before reporting it as checked.</p>`;
}

$('go').onclick = run;
$('file').onchange = async (e) => { $('src').value = await e.target.files[0].text(); run(); };
</script>
</body>
</html>
````

## Appendix: Emoji vocabulary for diagrams

A small, fixed set chosen for architecture and process diagrams. Every entry is a
single symbol; entries listing `U+FE0F` need that invisible character kept, so copy
the glyph from this table rather than retyping it. Arrow emoji are left out on
purpose (see [emoji in labels](#emoji-in-labels)).

| Emoji | Code points | Meaning |
| -- | -- | -- |
| **Status** |  |  |
| ✅ | `U+2705` | Complete, passed, or verified |
| ❌ | `U+274C` | Failed or rejected |
| ⚠️ | `U+26A0 U+FE0F` | Warning or caution |
| ℹ️ | `U+2139 U+FE0F` | Information |
| 🚧 | `U+1F6A7` | In progress or planned |
| ⏸️ | `U+23F8 U+FE0F` | Paused |
| ⛔ | `U+26D4` | Blocked or prohibited |
| 🚨 | `U+1F6A8` | Active incident or alert |
| **Systems and services** |  |  |
| 🖥️ | `U+1F5A5 U+FE0F` | Server, host, or console |
| 💻 | `U+1F4BB` | Workstation or client |
| ⚙️ | `U+2699 U+FE0F` | Service, process, or settings |
| 🗄️ | `U+1F5C4 U+FE0F` | Database or structured storage |
| 💾 | `U+1F4BE` | Disk, backup, or restore point |
| ☁️ | `U+2601 U+FE0F` | Cloud service or hosted resource |
| 🐳 | `U+1F433` | Container or container image |
| 📦 | `U+1F4E6` | Package or artifact |
| **Networking** |  |  |
| 🌐 | `U+1F310` | Network, internet, or DNS |
| 🔌 | `U+1F50C` | Physical link or port |
| 📡 | `U+1F4E1` | Wireless or radio link |
| 🔗 | `U+1F517` | Tunnel, route, or relationship |
| 🚦 | `U+1F6A6` | Traffic policy or QoS |
| 🧱 | `U+1F9F1` | Firewall or network boundary |
| 🗺️ | `U+1F5FA U+FE0F` | Topology, site, or map |
| **Security and operations** |  |  |
| 🛡️ | `U+1F6E1 U+FE0F` | Security control or protection |
| 🔒 | `U+1F512` | Encryption or restricted access |
| 🔑 | `U+1F511` | Credential, key, or certificate |
| 👤 | `U+1F464` | User or account |
| 👥 | `U+1F465` | Group, role, or team |
| 📊 | `U+1F4CA` | Monitoring or metrics |
| ⏱️ | `U+23F1 U+FE0F` | Timing or latency |
| 🔄 | `U+1F504` | Restart, retry, or sync |
| 🔧 | `U+1F527` | Configuration or repair |
| 🧪 | `U+1F9EA` | Test or experiment |
| 🔍 | `U+1F50D` | Inspection or review |
| 🚀 | `U+1F680` | Release or deployment |
| **Notes** |  |  |
| 📝 | `U+1F4DD` | Note or documentation |
| 💡 | `U+1F4A1` | Tip or idea |
| 📌 | `U+1F4CC` | Important reference |

## Revision history

**r1.1.10 (Dec. 6, 2026).** [Lint only, by choice](#lint-only-by-choice): the
lint-only mode the standard adds in r2.5.1, for users who keep the visual
check for themselves.

**r1.1.9 (Dec. 5, 2026).** Three lessons, from outside review 03
(`mermaid/eval/FINDINGS.md`, "outside review 03"):

- [Class self-relationships: dagre for a diamond](#class-self-relationships-dagre-for-a-diamond):
  the r1.1.8 evidence was five diamonds. Measured by kind, a diamond loop
  detached under ELK in 13 of 13 and any other loop stayed attached in 13 of
  13\. The standard narrows MMD-LAYOUT-13 to composition and aggregation
  (r2.5.0).
- [State self-transitions: left to right](#state-self-transitions-left-to-right):
  under ELK a self-transition in a top-to-bottom block is drawn as a stub (7 of
  7); `direction LR` in its own block keeps the loop (5 of 5). The standard adds
  MMD-LAYOUT-14 (r2.5.0).
- [Sequence text over lifelines](#sequence-text-over-lifelines-a-white-halo):
  a white 8 px halo on message and fragment text, the fragment's tspan
  included, hides most of a lifeline passing behind a label. The sequence
  template adds it.

**r1.1.8 (Dec. 5, 2026).** One lesson, from outside review 02
(`mermaid/eval/FINDINGS.md`, "outside review 02"):

- [Class self-relationships: dagre](#class-self-relationships-dagre-for-a-diamond): under ELK
  a class self-relationship's marker pointed away from the class on 5 of 5
  diagrams; dagre drew 4 attached. The standard adds MMD-LAYOUT-13 (r2.4.0).

**r1.1.7 (Dec. 5, 2026).** Two lessons, from eval tests 12 to 16 (the five
diagrams of an outside agent's review) and the render check's new marker
measure (`mermaid/eval/FINDINGS.md`, "ER markers and labels on the card edge"):

- [ER diagrams: dagre by default](#er-diagrams-dagre-by-default): under ELK a
  relationship label covered a cardinality marker on every short line tried;
  dagre left them clear. The ER card repeats the direction, as a flowchart
  wrapper does. The standard changes MMD-LAYOUT-01, 03, and 06 (r2.3.0).
- [Page-level patterns](#page-level-patterns) adds a body wrapper inside the
  card, for labels routed onto the card's edge; the state card hides its
  composites' borders (the [white card table](#a-white-card-for-every-diagram-type)).
  The standard adds it to MMD-STY-05.

**r1.1.6 (Dec. 5, 2026).** One lesson, from eval test 11 and its variants
(`mermaid/eval/FINDINGS.md`, "test 11, home-lab backups, added"):

- [Hubs under dagre](#hubs-under-dagre-outcomes-on-edges) adds the spokes'
  side: a hub's spokes go on one side of it and its other neighbours on the
  other, and a reply to one spoke rides on that spoke's exchange, not on an
  edge of its own. The standard extends MMD-LAYOUT-12 (r2.2.0).

**r1.1.5 (Dec. 4, 2026).** One lesson, from eval tests 09 and 10 and their
variants (`mermaid/eval/FINDINGS.md`, "hubs under the dagre fallback"):

- New section [hubs under dagre](#hubs-under-dagre-outcomes-on-edges): a hub
  whose replies and failures are drawn as nodes puts edges through nodes under
  dagre and on Mermaid 11 without ELK; drawn as edges, it is clean on every
  renderer tested. The layout engine section points to it. The standard adds
  MMD-LAYOUT-12 (r2.1.0).

**r1.1.4 (Dec. 4, 2026).** ELK becomes the default. On December 4, 2026, GitHub
reported Mermaid 12.3.0 and drew `layout: elk` with ELK, which removed r1.1.3's
reason for dagre. Every r1.1.3 test diagram was measured on GitHub under both
engines (`mermaid/eval/FINDINGS.md`, the r1.1.3 section): ELK had no crossings and no
edges through nodes, at the cost of edges through group titles and longer
routes; dagre needed a state composite split out and a node regrouped.

- [Layout engine](#layout-engine-elk-or-dagre): `layout: elk` is the default,
  with a dagre copy checked for hosts that fall back to it. The front matter
  example, starter template, and light-card, class, and ER examples use ELK.
- [When dagre is worth keeping](#when-dagre-is-worth-keeping) replaces "When ELK
  is worth considering". The worked example keeps dagre, with its reason: ELK
  reversed its numbered routes.
- Layout step 1: edges through group titles are more common under ELK; both title
  fixes worked under both engines on GitHub. Step 2 notes the ELK result.
- State diagrams: the through-composite problem is dagre's; try ELK before
  splitting. New warning: a state diagram with `layout: elk` fails to render on
  Mermaid 11 without ELK (11.4.0 through 11.17.2, tested), unlike the other
  diagram types, which fall back to dagre; use dagre and the split for such
  hosts (`mermaid/eval/FINDINGS.md`, the r1.1.4 section).
- Every diagram type now gets a white card (state wrapper composite, class
  `namespace`, ER `subgraph`, sequence `box`), because no `themeCSS` rule can
  paint the canvas. New section:
  [a white card for every diagram type](#a-white-card-for-every-diagram-type).
- VS Code: its built-in preview loads ELK in every release that has one (1.121
  to 1.149; 1.149 bundles Mermaid 12.2.0), and a diagram's `layout` overrides
  the preview's per-type dagre setting. Checked in the VS Code 1.149.0 and 1.144.0
  previews: every r1.1.4 test diagram, the state diagram included, drew under ELK
  with no layout problems.
- Render-check page: `?github=1` loads 12.3.0; new `?noelk=1` for a Mermaid 11
  host without ELK. The review checklist asks for `elk` or a recorded reason.

**r1.1.3 (Dec. 3, 2026).** Changes from the r1.1.2 evaluation (`mermaid/eval/FINDINGS.md`, the r1.1.2 section,
in this repository), which rendered ten test diagrams with Mermaid 12.2.0 under
both engines and with 11.16.1 as GitHub ran it:

- `layout: dagre` is the default, because GitHub lays out with dagre whatever the
  front matter says; ELK is an opt-in for diagrams not read on GitHub. The front
  matter example, starter template, and flowchart and ER examples use dagre.
- `flowchart TB` is the default direction; the light-card flowchart and the worked
  example were converted from LR. New section:
  [direction](#direction-top-to-bottom-by-default).
- [Layout](#layout) steps reordered: writing edges from inside a group toward the
  shared node comes first (it removed every edge through a subgraph title), and
  declaration order moved last (it changed nothing in the tests).
- Render-check page: `?github=1` mode (Mermaid 11.16.1 without ELK) and counts of
  edge crossings, edges through nodes, and edges through subgraph titles.
- ER: an opaque relationship-label rule for dark pages, a warning against thicker
  relationship lines, and no `subgraph` card by default (it failed on 11.16.1).
- State diagrams: a dark-page note, and a through-composite note: reordering did
  not fix it, so split the composite into its own diagram. New rule: do not repeat
  a label on neighboring edges.
- New Layout step: put every node in the group that owns it (an ungrouped node
  in a backup topology was clipped by a long edge). The title-entry limit now
  gives two fixes: an untitled group (portable), or one-sided `#nbsp;` padding
  (host-dependent). The render-check page counts an edge through a title only
  where it crosses the title's visible text.
- Edge IDs: Mermaid 11.5.0 is the tested minimum. Also new: a warning that some
  editors show a stale drawing after a parse error. Both come from testing three
  online editors (Mermaid 12.3.0, 11.17.2, and 10.9.6).

**r1.1.2 (Dec. 3, 2026).** Portable verification and a light default, from three
parallel reviews of r1.1.1 (portability, palette, host compatibility):

- Nothing requires `mmdc` any more. The agent steps now start from a new
  [portable render-check page](#appendix-portable-render-check-page) (a single
  HTML file loading a pinned Mermaid, tested in a Chromium-based browser), then
  the Live Editor and the target viewer; mmdc moved to an optional subsection,
  with `npx` and Docker ways to run it without installing. Host-specific paths
  (`/home/...`, `/tmp/...`, a Playwright cache folder) were removed.
- The light palette is the default and the dark canvas is a documented opt-in.
  The [starter template](#starter-template) was converted and wrapped in a white
  `SG_CARD`; [choosing a palette](#choosing-a-palette) gained a WCAG contrast
  table. Lines and borders are now 3:1 or better on both white and `#0d1117`
  (`lineColor` and `groupScope` in the light examples changed to `#64748b`).
- Host compatibility: VS Code 1.121+ renders Mermaid natively and passes its
  theme colors, so diagrams must set every theme variable they rely on; Mermaid
  12 changed the default layout, theme, and look, so set them explicitly (added
  `look: classic` to the class and sequence examples); ER `subgraph` needs
  Mermaid 11.17.0+; "GitHub always uses dagre" is now stated as an expectation
  with its evidence.
- Corrections: `wrappingWidth` default, top-level `htmlLabels`, the init-directive
  deprecation version, the broken `themeCSS` table row, the edge-ID character rule
  in Mermaid 12.3.0, and links to archived files (lessons r1.0.6, audit r1.0.7,
  the install guide) replaced with plain references.
- Verified: all six diagrams rendered with Mermaid 12.2.0 in a Chromium-based
  browser (Brave, through Playwright) under both ELK and dagre, with no errors or
  negative sizes. The starter template, worked example, and class diagram were
  inspected on white and on `#0d1117`. Not verified: the actual GitHub, GitLab,
  and VS Code previews; Mermaid 11 hosts; Firefox and Safari.

**r1.1.1 (Nov. 25, 2026).** Added [class diagram cardinality styling](#class-diagrams-cardinality-labels-on-dark-pages)
from Orbit. The example records the tested renderer and explains how to check
label backing, text, and relationship markers on light and dark pages.

**r1.1.0 (Nov. 22, 2026).** Lessons from rebuilding the four diagrams in the
Tailscale and Headscale guides (`remote-access/`), reproduced with `mmdc` 12.0.0
(bundling Mermaid 12.2.0) and Brave as the Puppeteer browser:

- Under dagre, a wrapper subgraph without its own `direction` turns the whole
  diagram 90°; ELK is unaffected. Measured in
  [page-level patterns](#page-level-patterns), added to the engine comparison
  and the review checklist. Corrected the light-card flowchart example, which
  omitted the line and rendered top to bottom under dagre.
- New subsections under [labels and relationships](#labels-and-relationships):
  one two-way edge per relationship (`<-.->` and `<-->` with edge IDs, tested),
  alternative paths drawn through shared hops with numbered precedence, arrow
  direction for configuration, and labels that stay true.
- New [worked example: network overlay](#worked-example-network-overlay), a
  light-card flowchart combining these patterns.
- Review checklist: alternative routes, arrow direction, `optional` labels, and
  merged opposite edges.

**r1.0.9 (Nov. 20, 2026).** Lessons from three diagrams in a software rewrite plan,
each reproduced with minimal diagrams using `mmdc` 12.0.0 (bundling Mermaid 12.2.0)
and Chrome for Testing 156:

- The render script now fails a block that prints an error even when `mmdc` exits 0;
  added [errors that exit 0](#errors-that-exit-0).
- New [state diagrams](#state-diagrams) section: descriptive state IDs, parallel
  regions, arrows into nested composites silently moving states out of the box
  (both engines), and nested composites inside parallel regions failing erratically.
- Sequence message text must not contain `;`.
- New layout guidance: split a dense dependency graph into a group diagram plus a
  table, and choose ELK or dagre per diagram after rendering both.
- `mmdc` 12.0.0: `-w` is rejected (use `-s` or `--size`); driving Playwright's
  Chromium through `executablePath`; recording the bundled Mermaid version.
- Dark-page composite with Pillow when ImageMagick is missing.
- [Review before sharing](#review-before-sharing) now starts with checking meaning
  against the source of truth, separately from rendering.

**r1.0.8 (Nov. 6, 2026).** Require descriptive, stable IDs instead of numeric or
position-based references wherever explicit IDs are supported. Clarified named
edge styling, meaningful numeric suffixes, and the compatibility exception for
renderers without edge ID support; added the rule to the review checklist.

**r1.0.7 (Oct. 25, 2026).** Corrected theme-variable color scope, separated
palette and canvas handling, added type-specific light examples and selector
contracts, qualified layout/host claims, and added reproducible parser/render,
computed-style, contrast, and engine checks. The r1.0.7 audit, now archived,
recorded the actual results and limitations.
Older entries below record historical policy; r1.0.7 supersedes their broad
recommendation of named colors inside theme variables.

**r1.0.6 (Oct. 25, 2026).** Prefer CSS named colors when they provide the intended
appearance, for readability and maintainability. Retain hex colors where precise
colors are necessary; clarify that this applies to light and dark palettes.

**r1.0.5 (Oct. 24, 2026).** New [emoji in labels](#emoji-in-labels) section and
[emoji vocabulary](#appendix-emoji-vocabulary-for-diagrams) appendix, self-contained
so an agent needs only this file. Tested with `mmdc 11.16.0` with and without an
emoji font: the variation selector, multi-part sequences, and shortcodes behave as
described. Added an emoji font check to the agent steps and the review checklist.

**r1.0.4 (Oct. 24, 2026).** Agent section: when to use SVG and PNG, why to take the
PNG from `mmdc` rather than converting the SVG (tested: `cairosvg` dropped every
label and the canvas color, ImageMagick 6 refused the file, and turning off
`htmlLabels` left overlapping text), and how driving Chromium directly relates to
`mmdc`.

**r1.0.3 (Oct. 24, 2026).** Added [For AI agents: verify before you deliver](#for-ai-agents-verify-before-you-deliver):
what to do in a chat, a Mermaid preview, a sandbox, a Linux or macOS shell, or on
Windows; a cross-platform Python script that renders each block with `mmdc`;
browser failures; a labeled parse-check fallback; and reporting what was verified.
The starter template was rendered with `mmdc 11.16.0` for this revision, and its
edge styles matched the expected values.

**r1.0.2 (Oct. 24, 2026).** Rules carried over from the formatting lessons
r1.0.6 (now archived):

- Corrected: dagre honors a subgraph's `direction` only while none of its nodes
  connects outside it.
- Corrected: declaration order is a weak lever for sibling order. Added fewer
  siblings, pass-through nodes, and the ELK column effect of invisible chains to
  the Layout steps, plus the two-column pattern for long lists.
- Curve choices under dagre (`monotoneX`, `step` caveats), the ELK-variant warning,
  and the `info` block for checking a viewer's Mermaid version.
- `subGraphTitleMargin`, `markdownAutoWrap`, and the edge-label limit of
  `wrappingWidth`.
- Light-card palettes: the `background` variable does not reliably paint the
  canvas, and gray lines fade on dark pages.
- Subgraph IDs as edge endpoints are structural.
- Review checklist: `subgraph`/`end` count, stale `~~~` chains, dark composite
  command, and recording what was verified. Rename steps: search for corrupted labels.

**r1.0.1 (Oct. 24, 2026).** Lessons from the MLB playoff diagrams:

- YAML front matter is the default configuration form; the init directive is the
  fallback for viewers older than Mermaid 10.5. Starter template converted.
- Two-space indentation and no statement semicolons, replacing four spaces and
  required semicolons.
- Classes are assigned only with `class` statements; inline `:::` is not used in
  new diagrams. Added the class syntax that fails.
- Precise bare-`%%` behavior, and no `%%` above front matter.
- ELK ignores `flowchart.curve`; removed the template's unused `curve` setting.
  GitHub dagre check now changes the copy's own `layout` setting.
- New Layout section: declaration order, merged nodes, wrapper subgraphs, and
  stacked blocks. New guidance on light-card palettes and in-diagram legends.
- Naming table: annotation node prefixes and more subgraph class examples.
