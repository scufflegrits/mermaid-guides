# Mermaid documentation

## Making a diagram

New and edited diagrams follow the standard. Agents in this repository use the
`mermaid-diagram` Claude Code skill (`.claude/skills/mermaid-diagram/`),
which runs this workflow.

| Document | Purpose |
| -- | -- |
| [Diagram standard r2.5.1](mermaid-standard-r2.5.1.md) | The rules new diagrams are generated from, each with an ID, a level, a check, and a link to its rationale; written for AI agents |
| [Templates](templates/) | One tested starting block per diagram type: [flowchart](templates/flowchart.md), [state](templates/state.md), [class](templates/class.md), [ER](templates/er.md), [sequence](templates/sequence.md) |
| [Tools](tools/README.md) | `lint_mermaid.py` checks source against the standard by rule ID; `render_check.py` renders and measures each block and saves light and dark screenshots; `render-check.html` does the same in any browser; `eval/` holds the evaluation harness |

## On a new machine

The standard, templates, tools, and the Claude Code skill all come with the
clone; the toolchain behind the tools does not. Once per machine:

1. **Clone** the repository: `git clone git@github.com:scufflegrits/mermaid-guides.git`.
   On Windows, set LF line endings first
   ([Windows step 1](mermaid-toolchain-setup-r1.0.2.md#1-git-with-lf-line-endings)).
1. **Install the toolchain**: Python in `~/.venv` with mdformat (and its two
   plugins) and Playwright, a Chromium-based browser, Node.js, and `npm ci` in
   the repository root, by the [toolchain setup](mermaid-toolchain-setup-r1.0.2.md) for
   [Debian 13](mermaid-toolchain-setup-r1.0.2.md#debian-13) or
   [Windows 11](mermaid-toolchain-setup-r1.0.2.md#windows-11-powershell). The
   linter needs only Python; rendering needs the rest. With Python alone, use
   lint-only mode (below).
1. **Verify** with the commands in
   [Verify the setup](mermaid-toolchain-setup-r1.0.2.md#verify-the-setup): the
   linter tests pass and the flowchart template renders `clean`.

Then, to draw a diagram:

- **In a document in this repository:** start Claude Code anywhere in the
  clone and ask for the diagram. The `mermaid-diagram` skill loads on its own
  and runs the workflow: standard, template, lint, render, screenshots,
  meaning, report.
- **In another project on that machine:** see
  [Using it from another project](#using-it-from-another-project) below.
- **Lint only, with you checking the drawing:** ask the agent for lint only
  (or "don't render"). It still writes from the template, lints, and reviews
  meaning, but skips the browser and screenshots, which saves tokens; it ends
  with "Linted, not rendered" and a checklist for you to go through in your
  viewer. A machine with only Python works this way too.
- **By hand, without Claude Code:** copy the block from the right
  [template](templates/), then run
  `python3 tools/lint_mermaid.py FILE` and
  `~/.venv/bin/python tools/render_check.py --out OUT_DIR FILE` from
  the repository root, and look at the screenshots in `OUT_DIR`.

Keep the clone current: `git pull`, then `npm ci` in the repository root if
`package-lock.json` changed, and `python3 tools/tests/test_lint.py`. An
old clone means an old standard.

## Using it from another project

Say you are working in another project, `widgetcoder`, and want its diagrams
drawn by this standard. The AI there cannot find this repository on its own,
so you tell it where this repository is, to follow its `mermaid-diagram`
skill, and whether to render or only lint. Point it at the skill
(`.claude/skills/mermaid-diagram/SKILL.md`), not at this README: the skill is
the step-by-step workflow, and this README is only a map.

### Steps

1. **Update this clone.** In it, run `git pull`. The AI follows whatever
   standard the clone holds, so an old clone means an old standard.

1. **Start Claude Code in your project with access to this clone:**

   ```bash
   cd /path/to/widgetcoder
   claude --add-dir /path/to/mermaid-guides
   ```

   This repository is outside your project, so without `--add-dir` Claude Code
   asks before reading it or running its linter. To make it permanent, add the
   path to `permissions.additionalDirectories` in the project's
   `.claude/settings.json`.

1. **Paste the request**, replacing three things: `/path/to/mermaid-guides` with where
   this repository is cloned, `docs/build.md` with the document that should
   hold the diagram, and the first line with what to draw.

   ```text
   Add a diagram of the widget build pipeline to docs/build.md.

   Follow the Mermaid standard in /path/to/mermaid-guides, in lint-only mode:
   read /path/to/mermaid-guides/.claude/skills/mermaid-diagram/SKILL.md and do what it
   says. Its paths are relative to /path/to/mermaid-guides. Run the linter on this
   project's file:
     python3 /path/to/mermaid-guides/tools/lint_mermaid.py docs/build.md
   Get the facts from this project's code, not from memory. Put the mermaid
   block in docs/build.md, don't change anything in /path/to/mermaid-guides, and end
   with the lint-only report.
   ```

1. **Read what comes back.** The AI reads the standard and one template from
   this repository and your project's code for the facts, writes the diagram
   into the document, and fixes it until the linter reports no MUST findings.
   Its reply begins "Linted, not rendered" and ends with a checklist for you.

1. **Check the drawing.** Open the document in the viewer it is for, such as
   VS Code's Markdown preview (1.121 or later) with a light and a dark theme,
   or GitHub after you push. Go through the checklist. It matters: a diagram
   can lint clean and still have edges running through a group's title or a
   syntax error that only shows when drawn.

1. **Send back what is wrong**, if anything: name the checklist item that
   failed, or paste a screenshot. The AI changes the diagram, lints it again,
   and sends the same report and checklist back.

For a rendered and checked diagram instead, leave out "in lint-only mode" and
"end with the lint-only report" in step 3. The AI then renders the diagram and
looks at it itself, which costs more tokens and needs the full
[toolchain setup](mermaid-toolchain-setup-r1.0.2.md) on the machine;
lint-only needs only Python 3.

### Making it the default

Steps 1, 2, 5, and 6 stay the same; only step 3 gets shorter.

**For every diagram in one project,** put this in that project's `CLAUDE.md`,
after which a plain request such as "add a diagram of the build pipeline to
docs/build.md" is enough:

```markdown
## Diagrams

Mermaid diagrams follow the standard in /path/to/mermaid-guides. For any task that
adds or changes a mermaid block, read
/path/to/mermaid-guides/.claude/skills/mermaid-diagram/SKILL.md and follow it in
lint-only mode (I check the drawing myself). Its paths are relative to
/path/to/mermaid-guides; run its linter on this project's files. Facts come from this
project. Never edit /path/to/mermaid-guides.
```

**For every project on the machine,** add the personal skill in
[Using the standard from another project](mermaid-toolchain-setup-r1.0.2.md#using-the-standard-from-another-project).
It renders by default; to make lint-only the default, add the line "Use
lint-only mode unless I ask for a render." to it.

### Why the wording matters

The skill and the standard describe themselves as being for this repository.
"Its paths are relative to /path/to/mermaid-guides" and "facts come from this project"
tell the AI to use them on your project's files. Without that, it may hesitate,
or put the diagram in this repository. To test whether these instructions
still work, see [Trial the workflow from another project](eval/README.md#trial-the-workflow-from-another-project).

## Background

| Document | Purpose |
| -- | -- |
| [Rationale guide r1.1.10](mermaid-best-practices-r1.1.10.md) | Why each rule is what it is: the measurements, failure stories, and host findings behind the standard |
| [Installation and setup](mermaid-install-r1.0.1.md) | Node.js, Mermaid CLI, Puppeteer browser, fonts, verification, and troubleshooting |
| [Toolchain setup](mermaid-toolchain-setup-r1.0.2.md) | Python (venv or uv) with mdformat and Playwright, a browser, Node.js and `npm ci` for the lint, render, and evaluation tools, on Debian 13 and Windows 11 PowerShell |
| [Authoring and export reference](mermaid-reference.md) | Syntax, infrastructure examples, layout, styling, export options, and official reference links |
| [Engineering examples](mermaid-engineering-examples.md) | A gallery of diagram types; the examples predate the standard |
| [Text diagram tools](diagrams-reference.md) | Graph-Easy and PlantUML examples, compared with Mermaid image output |

Worked diagrams live in [architecture/](architecture/) and [flowchart/](flowchart/);
they predate the standard and keep their own conventions. The
[2026 MLB playoff bracket](flowchart/mlb-playoff-2026.md) is the large
multi-section example (nested subgraphs with their own directions, an in-diagram
rules row, and a legend built from sample nodes); it pins dagre because its
layout depends on subgraph `direction`, which ELK ignores. The
[Puppeteer configuration](puppeteer-config.json) disables browser sandboxing; use
it only under the conditions in
[browser troubleshooting](mermaid-install-r1.0.1.md#chromium-fails-to-start).

## Evidence

| Document | Purpose |
| -- | -- |
| [Evaluation findings](eval/FINDINGS.md) | Every evaluation, newest first: the review 04 release follow-up (r2.5.0), outside review 03, self-loops by kind, and state self-transitions (r2.5.0), outside review 02 and class self-relationships (r2.4.0), ER markers and labels on the card edge (r2.3.0), outside review 01 (r2.2.1), hubs under the dagre fallback (r2.1.0, r2.2.0), model comparisons, the r2.0.0 templates and white cards, ELK as the default (r1.1.4), real GitHub and the title fixes (r1.1.3), ELK against dagre (r1.1.2) |
| [Render test matrix](eval/matrix/TEST-MATRIX.md) | Each test diagram's result per renderer and per revision, generated from recorded runs |

The tests themselves, and how to run and record them, are in
[eval/](eval/README.md).

Superseded revisions, the formatting lessons, and one-off scripts are in
`99_Archive/` (untracked; git history keeps them).
