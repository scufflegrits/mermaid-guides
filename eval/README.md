# Mermaid evaluation suite

The evidence behind the [Mermaid standard](../mermaid-standard-r2.5.1.md): test
diagrams kept current with the standard, what each evaluation found, and how each
test renders per host and revision.

| Path | Holds |
| -- | -- |
| [FINDINGS.md](FINDINGS.md) | Every evaluation, newest first, dated, with the guide or standard revision it tested and the rule it led to |
| [tests/](tests/) | The numbered tests (`NN-<what-it-tests>.md`), one diagram type or layout problem each, written to the current standard |
| `tests/variants/` | Alternative forms that demonstrate rules and rendering limits: `03g-state-split-dagre` (MMD-LAYOUT-04), `02b-title-nbsp` (MMD-LAYOUT-09), `09b`, `10b`, `11b`, and `11c` (MMD-LAYOUT-12), `15b-asset-inventory-er-elk` (MMD-LAYOUT-01), `21b-alert-routing-class-elk` (MMD-LAYOUT-13, marked `variant-breaks`), `27b` to `29b` (review 04 rendering reproductions), and `30b` and `30c` (the lint-only trial: edges through a group title, and the untitled fix) |
| [expected.json](expected.json) | Every render that is not clean on purpose or for a host limit, with its counts and reason; `../tools/tests/test_render.py` checks the suite against it |
| [matrix/TEST-MATRIX.md](matrix/TEST-MATRIX.md) | Each test's result per renderer and per revision, generated from `matrix/results.jsonl` |
| `renders/` | Screenshots and raw metrics from the last local run; ignored by git |

The templates in [../templates/](../templates/) are part of the suite too: the
matrix records them as `Template: <type>`. The tools are in
[../tools/eval/](../tools/eval/), described in [../tools/README.md](../tools/README.md).

The tests are not frozen. When the standard changes, update them to it; earlier
versions are in git history, and their numbers stay in `matrix/results.jsonl`,
tagged with the revision they ran against.

## Run the suite

Python Playwright, a Chromium-based browser (`BROWSER`, default
`/opt/brave.com/brave/brave`), and the local Mermaid copies in `../node_modules`
are needed: 12.2.0, plus 12.3.0 and 11.16.1 installed as the npm aliases
`mermaid-12.3.0` and `mermaid-11.16.1` (`npm ci` at the repository root installs all
three). No network is needed; a pinned version that is missing loads from
jsDelivr instead, with a warning. From `eval/`:

```bash
python3 ../tools/lint_mermaid.py tests/*.md tests/variants/*.md ../templates/*.md
mkdir -p renders
~/.venv/bin/python ../tools/eval/evaluate.py renders tests/*.md tests/variants/*.md ../templates/*.md > renders/metrics.jsonl
```

Include the templates: they are recorded with the tests. The same run from
the repository root, with the GitHub and site runs, is in the matrix's
[recording a new run](matrix/TEST-MATRIX.md#recording-a-new-run). The lint must
exit 0. `evaluate.py` renders each block with local Mermaid 12.2.0 forced to
ELK and to dagre, and as written with 12.3.0 (the GitHub approximation) and
11.16.1 with no ELK. It writes light and dark screenshots to `renders/`. Look at
both: the counts are heuristics. It also counts `labelOverlap`, edge labels
drawn on a label or a node, which the matrix does not show; when it is above 0,
open that screenshot. `render_check.py` names the labels (status `LOOK`).

Known results are in [`expected.json`](expected.json), each with its reason:
every render, as written with 12.3.0 and 11.16.1, that is not clean on purpose
or for a documented host limit. `../tools/tests/test_render.py` renders the
suite and fails on anything new; a known result that changes is reported as
`CHANGED`, to look at and record with `--update`. In short: on 11.16.1 the state
diagrams with ELK fail (03, 13, 18, 26, the state template) and so do the ER
cards (05, 15, 15b, 20, 24, the ER template); 21's self-loop runs through two
classes and 25's clips a corner; 26 keeps one crossing everywhere, on purpose
(MMD-VER-02); and the variants show what their rules prevent. 03g's two
crossings are `stop` over `reset-failed` and `crash` over `restart, backoff`;
before r2.5.0 the render check misnamed them as a shared end.
The review 04 variants' local known results and comparison copies are described
in [FINDINGS.md](FINDINGS.md#2026-12-06-review-04-release-follow-up); they
have not been added to the historical host matrix.

The matrix records crossings, edges through nodes, and edges through titles
per renderer; `evaluate.py` and the GitHub and VS Code measurers use the render
check's own measure, so a shared end (two arrows into one end dot) is not a
crossing in any of them. Under dagre, 01 has 1 crossing, 03 has 1 crossing and
1 edge through a node, 13 has 4 crossings, and the state template has 2
crossings. The render check's comparison copies show the evidence for the
engine rules: ELK covers markers in 05, 15, 20, 24, and the ER template, and
detaches 21's loop.

### Real GitHub

The repository is private, so measure GitHub's renderer on a secret gist. It
holds `00-info.md` (an `info` block), then one file per test containing only its
`mermaid` blocks. Put only these fictitious diagrams in it, and delete the gist
afterwards.

```bash
mkdir -p renders/github
~/.venv/bin/python ../tools/eval/github/run_gist.py GIST_URL renders/github > renders/github/metrics.jsonl
```

### VS Code preview

`../tools/eval/vscode/preview.py` opens a page of diagrams in a real VS Code
under Xvfb, with a throwaway profile, and saves each SVG from the Markdown
preview; `measure.py` measures them. The page is `check.md` in a workspace
folder: an `info` block, then one block per `## <file stem> <layout>` heading.
`../tools/eval/vscode/check.md` is an example. See each script's docstring for
its arguments.

### Online editors

`../tools/eval/sites/run.py` pastes diagrams into public online editors and
measures their drawings. Paste only fictitious test diagrams.

## Record a run

From the repository root, with the standard's revision:

```bash
~/.venv/bin/python eval/matrix/record.py --rev r2.5.0 eval/renders/metrics.jsonl [eval/renders/github/metrics.jsonl ...]
~/.venv/bin/python eval/matrix/gen.py && ~/.venv/bin/mdformat eval/matrix/TEST-MATRIX.md
```

A test's ID is its two-digit prefix. Variants (a letter after the digits) are
skipped unless mapped with `--alias 02b=02`. Recording the same revision again
replaces its earlier numbers in the matrix's tables; `results.jsonl` keeps every
line. A renderer the run did not measure, such as real GitHub, keeps its column
in the Current table from the newest revision of the same major version that
measured it, with that revision named in the header.

## Add a test

1. Name it with the next two-digit prefix after the highest one in `tests/`
   (`ls tests/`); numbers named in `FINDINGS.md` or `matrix/results.jsonl` for
   tests that were never added do not count. A variant of an existing test gets
   a letter (`03h-...`) and goes in `tests/variants/`.
1. Start from the template for its type in `../templates/`. Open the file with a
   `#` title naming the subject and `(new diagram)` (a variant: the subject and
   `(variant)`), then one line saying what it tests and which rule IDs it
   exercises; see `tests/10-home-lab-monitoring.md`.
1. Lint it clean, run the suite, and look at the screenshots. Read the
   harness's counts, not only the pictures: a title hit is easy to miss in a
   screenshot.
1. Run `~/.venv/bin/python ../tools/tests/test_render.py --part expect`. If
   the new test is not clean on purpose, run it again with `--update`, give its
   entry in `expected.json` a reason, and review the diff.
1. Record the run, and add a `FINDINGS.md` entry for what it showed, at the
   top, newest first. Head it `## YYYY-MM-DD: test NN, <subject>, added`; link
   the test; give its crossings, edges through nodes, and edges through titles
   per renderer in a table; say what the screenshots showed on white and dark,
   how its meaning was checked, and what was not measured. The test 09 and 10
   entries are examples.

If the suite cannot run (no Playwright, or no browser), do
not record anything: the matrix holds only measured runs. Lint the test, add it,
and say in your report and in the `FINDINGS.md` entry that it is not yet
measured; the next full run records it.

## Trial the workflow from another project

Tests whether the request in
[Using it from another project](../README.md#using-it-from-another-project)
still works for an agent that knows nothing else about this repository. Run
it after changing the skill, the standard's verification rules, or that
README section. The first trial (FINDINGS, "lint-only trial in another
project") ran from a session started in this repository; run this one from a
session started in the other project.

1. Follow that section's steps 1 and 2 in a real or scratch project, and pick
   something small and real to draw from its code.

1. Paste its step 3 request, with these lines added at the end:

   ```text
   This is also a test of those instructions, so:
   - Don't commit anything.
   - After the report, add a section "Trace" listing, in order, every file you
     read (full path) and every command you ran.
   - Then add a section "Context" saying whether anything besides this request
     told you about the guides repository or its Mermaid workflow (a CLAUDE.md,
     a skill list, a memory), and if so, what.
   ```

1. Bring back the full reply (report, Trace, and Context), the diagram block or
   file, and if you can, screenshots from the viewer on a light and a dark
   theme.

Then check, and record in `FINDINGS.md`:

- **Mode:** it said lint-only and ran no render or browser.
- **Reading:** the skill, the standard, one template, and the project's files;
  not this README or the tools documentation.
- **Facts:** every node and edge against the project's code.
- **Result:** the block lints clean, sits in the right document, and nothing
  in this repository changed.
- **Report:** it begins "Linted, not rendered" and carries the checklist with
  the template's "Checks for this type".
- **Drawing:** render the block here
  (`~/.venv/bin/python ../tools/render_check.py --out OUT_DIR FILE`, and with
  `--version 11.16.1`) and compare each problem with the checklist: did the
  checklist point the user at it?
- **Context:** what, besides the request, the agent saw.

If the drawing shows a problem worth keeping, save it as a variant in
`tests/variants/` with its `expected.json` entries, as 30b and 30c were.

## Compare models

A model run gives one agent a frozen prompt and a clean copy of the repository,
then measures what it did. It tests whether the documentation can be followed,
and by which models; the runs are in the matrix's "Model runs" table.

| Path | Holds |
| -- | -- |
| `models/prompts/<brief>-p<n>.md` | The exact prompt, versioned. Never edit one a run has used: copy it to the next `p<n>` |
| `models/keys/<brief>.md` | What a correct diagram for the brief shows, for scoring meaning; agents never see it |
| `models/prepare.py` | Makes the agent's copy (committed `HEAD`, without `models/` and the run data) and prints the prompt |
| `models/score.py` | Measures a finished run from its transcript and its copy, and appends it to `matrix/model-runs.jsonl` |

A change to the documentation the agents read shows as a new `Docs` commit in
the table; a change to the prompt, as a new prompt version. Compare runs only
within one prompt version and one docs commit. To compare prompts, pin the docs: give
`prepare.py` the earlier runs' commit. From `eval/`:

```bash
python3 models/prepare.py B1-p1 RUN_DIR [COMMIT]   # then give RUN_DIR/prompt.txt to the agent
~/.venv/bin/python models/score.py RUN_DIR --model haiku --run 1 --transcript AGENT.jsonl --dry-run
```

Read the agent's diagram against the key and its report against the
documentation, then run `score.py` again without `--dry-run`, with `--meaning`
(missed key items), `--gaps-reported`, `--gaps-confirmed`, and, for a prompt
with a checklist, `--false-ticks` (items ticked that the transcript or diagram
does not bear out), and regenerate
the matrix. The agent's transcript is the subagent's `.jsonl` under the Claude
Code session's `subagents/` folder.
