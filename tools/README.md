# Mermaid tools

Tools for [mermaid-standard-r2.5.1](../mermaid-standard-r2.5.1.md). `lint_mermaid.py`
needs Python 3.9 or later and the standard library only; the render tools need
more (see the [toolchain setup](../mermaid-toolchain-setup-r1.0.2.md)).

## lint_mermaid.py

Checks Mermaid source against every rule the standard marks `Check: lint`. The
checks are patterns over the source, not a parser: a clean lint is necessary,
not proof that the rule is met, and review still applies.

```text
python3 tools/lint_mermaid.py FILE.md [MORE.md ...]
python3 tools/lint_mermaid.py --json FILE.md
```

- Reads every ```` ```mermaid ```` block of a Markdown file, or a whole `.mmd` file.
- Prints `file:line: RULE-ID LEVEL message` for each finding, then a count on
  standard error.
- Exits 1 if any MUST rule fails, 2 on a usage error, 0 otherwise. SHOULD
  findings are warnings.
- Reads the rule IDs from the standard and stops with an internal error if it
  would report an ID the standard does not have.
- A variant in `eval/tests/variants/` that breaks a rule on purpose, to show
  what the rule prevents, carries a `%% variant-breaks: RULE-ID` line in its
  block: that rule's findings are dropped there, and reported if the rule no
  longer fires. The marker does nothing in any other folder; never use it in a
  diagram meant for reading.

It is a text checker for the syntax the [templates](../templates/) use, not a
Mermaid parser. A clean result means the source follows the standard's written
rules; it does not mean the diagram renders, lays out cleanly, or is correct.
Render it (MMD-VER-01) and review it (MMD-VER-05) as well.

Rules checked by review rather than by the linter, because no text check can
decide them: every rule marked `Check: review` or `Check: render` in the
standard.

## render_check.py

Renders every block and checks its layout (MMD-VER-01 to 04).

```text
~/.venv/bin/python tools/render_check.py --out OUT_DIR FILE.md
```

Run it, and every tool in `eval/`, with a Python that has Playwright:
`~/.venv/bin/python` in the [toolchain setup](../mermaid-toolchain-setup-r1.0.2.md).
The linter and `tests/test_lint.py` need only the standard library, so any
`python3` runs them. `OUT_DIR` is any scratch folder that git does not track: a session
scratchpad, a `mktemp -d` folder, or an ignored folder in the repository such as
`private/`.

- Renders each block as written with Mermaid 12.3.0 from
  `node_modules/mermaid-12.3.0` (GitHub's version; `--version` changes it, and a
  version not installed there loads from jsDelivr) and, for flowchart, state, class, and ER
  diagrams, a comparison copy under another engine. `--compare other` (the
  default) uses the engine the block does not declare: dagre for an ELK block,
  ELK for a dagre block. `--compare dagre` or `elk` forces one; `none` (or the
  older `--no-dagre`) skips it. Each result line names the render and its
  engine: `as-written (elk)`, `compare (dagre)`. Mermaid 11 is loaded without
  ELK: no ELK copy is made, a block declaring ELK shows as
  `as-written (elk, no ELK loaded)` and is drawn with dagre, and only a state
  diagram, which fails there instead, gets a dagre copy.
- Prints `clean`, `CHECK`, `LOOK`, or `FAILED` for each render, and saves PNGs
  on white and on `#0d1117` to `--out`, named for the engine that drew them
  (`-as-written-dagre-` for an ELK block on Mermaid 11). `clean` means none of
  the problems below was measured; still look at the screenshots (MMD-VER-04).
  - `CHECK` (MMD-VER-02): edges that cross, an edge more than 3 px inside a
    node that is not one of its ends, an edge through title text, or a
    negative size.
  - `LOOK`: edge labels overlapping another label or a node (counted only by
    MMD-LAYOUT-12, for a hub without ELK); a label's text or background
    outside the white card, or a sequence diagram's white message region wider
    than its participant box, one finding per label (MMD-STY-05); an ER label
    over a cardinality marker; a marker on the far side of its gap, pointing
    away from its node (MMD-LAYOUT-13); a shallow clip, an edge 1 to 3 px
    inside a node's box, such as a corner cut, found by an exact segment test
    (under 1 px is a border touch and not reported); or a collapsed loop, a
    self-loop under 40 px long or 20 px across (MMD-LAYOUT-14).
  - `FAILED` (MMD-VER-03): Mermaid's error, or an error logged to the browser
    console.
- Two edges that end at the same node, at points within 10 px of each other,
  and meet within 40 px of it (two arrows into one end dot) are a shared end:
  listed under the result, not counted as a crossing. Two edges that reach the
  same node apart and cross on the way still cross. Each crossing gives its
  position in the drawing.
- Under each `CHECK` or `LOOK` line, names every problem. An edge is named by
  its end nodes and its edge ID, if it has one. The names come from the source
  where it can be matched to the drawing: class and ER edge IDs, a flowchart's
  `A id@--> B` or Mermaid's `L_A_B_n`, and a state diagram's transitions in
  source order, `edgeN` being the Nth (`[*]` is printed for a start or end
  dot). A state diagram's names are used only if every transition ends at its
  named states; otherwise the line says `end names from geometry` and why, and
  each end is the nearest state, never a wrapper that merely contains the
  point. Mermaid 11 draws a self-relationship as three segments, each named
  `X -- X (self-loop segment)`. The summary names the template whose "Checks
  for this type" to look at the screenshots against. Labels are checked
  against leaf nodes only, not against the card or a composite state that
  holds them.
- `--json` prints one line per render with every count, `details` (the named
  problems), `attribution`, and the screenshot paths. `engine` and
  `declared_engine` are the engine the block asks for; `effective_engine` is
  the one that drew it.
- Exits 1 if any as-written render fails or is `CHECK`. `LOOK` and the
  comparison copy are reported but never fail the run.
- Needs Python Playwright and a Chromium-based browser (`BROWSER`, or
  `playwright install chromium`), and `npm ci` run once at the repository root. No
  network is needed for the default version.

The counts are heuristics; look at every flagged drawing.

## render-check.html

The browser page from the rationale guide's appendix, as a file: open it, paste
a Markdown file, and press **Check**. Use it where Python Playwright is not
available. `?github=1` loads GitHub's Mermaid version. Keep it identical to the
guide's appendix; the tests check this. It measures less than `render_check.py`:
crossings (counting a shared end as one), edges through nodes, and edges through
titles, with no names, clips, loops, markers, or labels.

## eval/: the evaluation harness

The tools behind the [evaluation suite](../eval/README.md) and its
[test matrix](../eval/matrix/TEST-MATRIX.md), run from `eval/` (see its
README for the commands):

| Tool | Does |
| -- | -- |
| `eval/evaluate.py OUT FILE...` | Renders every block with local Mermaid 12.2.0 forced to ELK and to dagre, and with 12.3.0 and 11.16.1 (no ELK) from their local npm aliases; layout metrics and light/dark screenshots |
| `eval/github/run_gist.py GIST_URL OUT [SITE]` | Measures GitHub's own renders on a secret gist |
| `eval/sites/run.py OUT [--sites viewer,drawing] FILE...` | Pastes diagrams into public online editors and measures their drawings; paste only fictitious diagrams |
| `eval/vscode/preview.py`, `measure.py`, `svgshot.py` | Opens a real VS Code's Markdown preview under Xvfb and measures its SVGs |
| `eval/test_render_page.py PAGE.html FILE.md` | Drives the render-check page headlessly |

## diag/: diagnostic scripts

Small probes for questions the render check does not answer: which element
draws what you see, where an edge's ends are, how a label sits against the
card, and what a detail looks like magnified. Each takes `FILE`, `--block N`
(default 1), and `--version` (default 12.3.0), and runs with
`~/.venv/bin/python`. They print or save; they change nothing.

| Script | Answers |
| -- | -- |
| `diag/svg_elements.py FILE [--selector CSS] [--min-width PX]` | Which SVG elements match a selector, with class, parent, computed stroke and fill, and size: find the element behind a border or strip before writing a `themeCSS` rule for it |
| `diag/edge_ends.py FILE [--all]` | Each marker end's node, its gap to it, and the direction the line leaves it in; `cos` below 0 is a marker pointing away from its node (MMD-LAYOUT-13). It prints the render check's own measure, so the two agree on end names |
| `diag/label_boxes.py FILE [--near PX]` | Each edge label's background box and text box as distances from the white card's edges; negative is outside (MMD-STY-05) |
| `diag/zoom.py FILE OUT.png (--label TEXT \| --node ID) [--scale N] [--dark]` | A magnified screenshot around one label or node, such as a label over a cardinality marker, including one past the edge of a wide drawing |
| `diag/title_entries.py FILE [...]` | Flowchart edges written from outside a titled group to a node inside it, which can run through the title (MMD-LAYOUT-09). Source only, no browser: for lint-only mode. A risk list, not findings: 2 of the 7 suite flowcharts it flags cross a title |
| `diag/lifeline_text.py FILE [--no-halo] [--svg]` | For a sequence diagram, how many rows of each lifeline still show inside a message or fragment label it passes behind, measured against a render without lifelines; `--svg` reads a saved SVG, such as VS Code's |

`diag/_page.py` holds their shared browser setup.

## Pinned Mermaid versions

The render check and the harness render offline with three Mermaid copies under
`node_modules`, all installed by `npm ci` from `package.json`:

| Copy | Stands for | Used by |
| -- | -- | -- |
| `mermaid` 12.2.0 (through `@mermaid-js/mermaid-cli`) | Local authoring, forced to ELK and to dagre | `evaluate.py` |
| `mermaid-12.3.0` (npm alias) | GitHub, which reported 12.3.0 on 2026-12-04 | `render_check.py` default, `evaluate.py` |
| `mermaid-11.16.1` (npm alias) | A Mermaid 11 host without ELK | `evaluate.py` |

When an `info` block shows GitHub on a new version, install it the same way and
point the defaults at it, for example for 12.4.0:

```bash
npm install --save-dev --save-exact "mermaid-12.4.0@npm:mermaid@12.4.0"
```

Then change `--version`'s default in `render_check.py` and the `pinned('12.3.0')`
call in `eval/evaluate.py`, update the standard and the matrix's renderer notes,
and record a new run. Remove an alias with `npm uninstall` once nothing uses it.

## Claude Code skill

`.claude/skills/mermaid-diagram/SKILL.md` at the repository root runs the
standard's workflow for an agent: load the standard and one template, write,
lint, render, review, and report.

## tests/test_lint.py

```text
python3 tools/tests/test_lint.py
```

Checks that:

1. every template lints clean;
1. each file in `tests/fixtures/` raises at least the rule IDs listed in its
   `<!-- expect: ... -->` comment, and none in its `<!-- forbid: ... -->`
   comment;
1. the linter's required theme variables match each template's;
1. every rule the linter can report exists in the standard, and every rule the
   standard marks `Check: lint` is checked;
1. `render-check.html` matches the guide's appendix;
1. the skill's lint-only report names every rule the standard checks by
   rendering, so the checklist handed to the user covers them all.

Run it after changing the standard, a template, the linter, or the skill.

## tests/test_render.py

```text
~/.venv/bin/python tools/tests/test_render.py [--part svg|hints|expect] [--update]
```

Needs Playwright, like the render check. It runs three parts:

1. **svg:** hand-drawn SVGs pin each measure's boundaries: two arrows converging
   on a shared end against two edges that cross 27 px from a shared node; a
   border touch, a shallow clip, and a deep hit; end names read from edge IDs.
   The measure takes a prepared SVG in place of a render for this.
1. **hints:** state transitions are read in source order, with `[*]` as the
   start or end of its own block, and named flowchart edges are read.
1. **expect:** every test, variant, and template is rendered as written with
   Mermaid 12.3.0 and 11.16.1 and compared with
   [`eval/expected.json`](../eval/expected.json), the known results, each with
   its reason. A count above its expectation is a new problem (exit 1). A count
   below it is a changed known result, printed as `CHANGED` (exit 3 if nothing
   is new): look at the screenshots, then run with `--update`, give any new
   entry a reason, and review the diff. A render missing from the file is
   expected clean.

Run it after changing the render check, a template, or a test.
