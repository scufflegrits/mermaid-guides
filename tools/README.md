# Mermaid tools

Tools for [mermaid-standard-r2.4.0](../mermaid-standard-r2.4.0.md). Python 3.9 or
later, standard library only.

## lint_mermaid.py

Checks Mermaid source against every rule the standard marks `Check: lint`. The
checks are patterns over the source, not a parser: a clean lint is necessary,
not proof that the rule is met, and review still applies.

```text
python3 mermaid/tools/lint_mermaid.py FILE.md [MORE.md ...]
python3 mermaid/tools/lint_mermaid.py --json FILE.md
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
~/.venv/bin/python mermaid/tools/render_check.py --out OUT_DIR FILE.md
```

Run it, and every tool in `eval/`, with a Python that has Playwright:
`~/.venv/bin/python` in the [toolchain setup](../mermaid-toolchain-setup-r1.0.1.md).
The linter and `tests/test_lint.py` need only the standard library, so any
`python3` runs them. `OUT_DIR` is any scratch folder that git does not track: a session
scratchpad, a `mktemp -d` folder, or an ignored folder in the repository such as
`mermaid/private/`.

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
- Prints `clean`, `CHECK` (edge crossings, edges through nodes or title text, or
  a negative size: MMD-VER-02), `LOOK` (edge labels overlapping another label
  or a node, which only MMD-LAYOUT-12 counts, for a hub without ELK; text or an
  edge label's background outside the white card, or a sequence diagram's white
  message region wider than its participant box: MMD-STY-05; an ER label over a
  cardinality marker; or a relationship marker on the far side of its gap,
  pointing away from its node, as an unattached self-loop draws it), or `FAILED` (Mermaid's error, or an
  error logged to the browser console: MMD-VER-03) for each render, and saves
  PNGs on white and on `#0d1117` to `--out`. `clean` means none of these was
  measured; still look at the screenshots (MMD-VER-04).
- Under each `CHECK` or `LOOK` line, names every problem: the two edges that
  cross, the edge and the node or title it runs through, the labels that
  overlap, the text outside the card, and an ER relationship label that covers
  a cardinality marker (also `LOOK`). The summary names the template whose
  "Checks for this type" to look at the screenshots against. An edge is named by its end nodes and its edge ID, if it has one;
  Mermaid 11 draws a self-relationship as three segments, each named
  `X -- X (self-loop segment)`.
  Labels are checked against leaf nodes only, not against the card or a
  composite state that holds them.
- Exits 1 if any as-written render fails or is `CHECK`. `LOOK` and the
  comparison copy are reported but never fail the run.
- Needs Python Playwright and a Chromium-based browser (`BROWSER`, or
  `playwright install chromium`), and `npm ci` run once in `mermaid/`. No
  network is needed for the default version.

The counts are heuristics; look at every flagged drawing.

## render-check.html

The browser page from the rationale guide's appendix, as a file: open it, paste
a Markdown file, and press **Check**. Use it where Python Playwright is not
available. `?github=1` loads GitHub's Mermaid version. Keep it identical to the
guide's appendix; the tests check this.

## eval/: the evaluation harness

The tools behind the [evaluation suite](../eval/README.md) and its
[test matrix](../eval/matrix/TEST-MATRIX.md), run from `mermaid/eval/` (see its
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
| `diag/edge_ends.py FILE [--all]` | Each marker end's gap to its own node and the direction the line leaves it in; `cos` below 0 is a marker pointing away from its node (MMD-LAYOUT-13) |
| `diag/label_boxes.py FILE [--near PX]` | Each edge label's background box and text box as distances from the white card's edges; negative is outside (MMD-STY-05) |
| `diag/zoom.py FILE OUT.png (--label TEXT \| --node ID) [--scale N] [--dark]` | A magnified screenshot around one label or node, such as a label over a cardinality marker |

`diag/_page.py` holds their shared browser setup.

## Pinned Mermaid versions

The render check and the harness render offline with three Mermaid copies under
`mermaid/node_modules`, all installed by `npm ci` from `package.json`:

| Copy | Stands for | Used by |
| -- | -- | -- |
| `mermaid` 12.2.0 (through `@mermaid-js/mermaid-cli`) | Local authoring, forced to ELK and to dagre | `evaluate.py` |
| `mermaid-12.3.0` (npm alias) | GitHub, which reported 12.3.0 on 2026-12-04 | `render_check.py` default, `evaluate.py` |
| `mermaid-11.16.1` (npm alias) | A Mermaid 11 host without ELK | `evaluate.py` |

When an `info` block shows GitHub on a new version, install it the same way and
point the defaults at it, for example for 12.4.0:

```bash
cd mermaid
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
python3 mermaid/tools/tests/test_lint.py
```

Checks that:

1. every template lints clean;
1. each file in `tests/fixtures/` raises at least the rule IDs listed in its
   `<!-- expect: ... -->` comment;
1. the linter's required theme variables match each template's;
1. every rule the linter can report exists in the standard, and every rule the
   standard marks `Check: lint` is checked;
1. `render-check.html` matches the guide's appendix.

Run it after changing the standard, a template, or the linter.
