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

## Used by other projects

Some projects copy a few files from this repository instead of using a clone as
above: for example, a converter that draws Mermaid diagrams and lints them. Such a project records the commit
it copied from and uses git to see what changed since then. There are no
version numbers, manifest, or changelog.

**Files to copy:**

- `tools/lint_mermaid.py`, the linter
- the current standard, `mermaid-standard-r*.md`
- `templates/*.md`, the starting block for each diagram type
- Mermaid's `dist/mermaid.min.js`, from the pinned npm package
- [LICENSE](LICENSE), this repository's MIT licence, kept with the copied files

**The linter's layout:** it reads rule IDs from the standard one folder above
itself, by the standard's exact file name. Keep `tools/lint_mermaid.py` one
folder below the standard, or pass `--standard PATH`. If it cannot find the
standard, it warns and lints without checking its rule IDs.

**Where `mermaid.min.js` comes from:** it is not in git. After `npm ci` it is at
`node_modules/mermaid-12.3.0/dist/mermaid.min.js`. The pinned version is in
[package.json](package.json), and `package-lock.json` records the exact
package.

**Licences:** the linter, standard, and templates are covered by this
repository's [LICENSE](LICENSE). `mermaid.min.js` is MIT-licensed but bundles
code from its whole dependency tree, about 114 packages, some under other
licences: elkjs (EPL-2.0 or GPL-3.0-or-later) and DOMPurify (MPL-2.0 or
Apache-2.0) among them. Only a few of their notices survive in the minified
file. A project that ships `mermaid.min.js` must include those notices itself,
for example by collecting them with an npm licence tool from the same
`package-lock.json`. This repository does not generate them.

**What changed since the commit you copied from** (replace `COMMIT`):

```bash
git diff --stat COMMIT..origin/main -- tools/lint_mermaid.py \
  'mermaid-standard-r*.md' templates/ package.json package-lock.json LICENSE
git log --oneline COMMIT..origin/main -- tools/lint_mermaid.py \
  'mermaid-standard-r*.md' templates/ package.json package-lock.json LICENSE
```

Two traps:

- The standard's file name changes with its version (r2.5.1 becomes r2.6.0).
  Use the glob above, and replace the old copy rather than updating it under
  its old name.
- A Mermaid upgrade shows only as a change to `package.json` or
  `package-lock.json`, never to `mermaid.min.js`, so keep both in the list.

**Breaking changes:** a commit that can make a previously clean diagram fail a
MUST rule says so in its message, with the rule IDs (for example "Breaking for
existing diagrams: MMD-LAYOUT-15"). The `git log` command above lists only the
commits that touched copied files.

**Not meant to be copied:**

- [check-workflow.md](check-workflow.md) describes this repository's own checks
  (`test_render.py`, `eval/expected.json`, this repository's `CLAUDE.md` and
  `HANDOFF.md`), none of which exist in a consuming project.
- `.claude/skills/mermaid-diagram/SKILL.md`, `tools/render_check.py`, and
  `tools/diag/`: the skill refers to paths that exist only here, and the render
  tools depend on this repository's `node_modules` layout. To use them, work
  from a clone as in [Using it from another project](#using-it-from-another-project).

Don't edit copied files while this repository is maintained; report
problems here instead.

## Background

| Document | Purpose |
| -- | -- |
| [Rationale guide r1.1.10](mermaid-best-practices-r1.1.10.md) | Why each rule is what it is: the measurements, failure stories, and host findings behind the standard |
| [Installation and setup](mermaid-install-r1.0.1.md) | Node.js, Mermaid CLI, Puppeteer browser, fonts, verification, and troubleshooting |
| [Toolchain setup](mermaid-toolchain-setup-r1.0.2.md) | Python (venv or uv) with mdformat and Playwright, a browser, Node.js and `npm ci` for the lint, render, and evaluation tools, on Debian 13 and Windows 11 PowerShell |
| [Authoring and export reference](mermaid-reference.md) | Syntax, infrastructure examples, layout, styling, export options, and official reference links |
| [Engineering examples](mermaid-engineering-examples.md) | A gallery of diagram types; the examples predate the standard |
| [Text diagram tools](diagrams-reference.md) | Graph-Easy and PlantUML examples, compared with Mermaid image output |

The [Puppeteer configuration](puppeteer-config.json) disables browser
sandboxing; use it only under the conditions in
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
