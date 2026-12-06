# Mermaid evaluation suite

The evidence behind the [Mermaid standard](../mermaid-standard-r2.4.0.md): test
diagrams kept current with the standard, what each evaluation found, and how each
test renders per host and revision.

| Path | Holds |
| -- | -- |
| [FINDINGS.md](FINDINGS.md) | Every evaluation, newest first, dated, with the guide or standard revision it tested and the rule it led to |
| [tests/](tests/) | The numbered tests (`NN-<what-it-tests>.md`), one diagram type or layout problem each, written to the current standard |
| `tests/variants/` | Alternative forms that a rule cites: `03g-state-split-dagre` (MMD-LAYOUT-04), `02b-title-nbsp` (MMD-LAYOUT-09), `09b`, `10b`, `11b`, and `11c` (MMD-LAYOUT-12), `15b-asset-inventory-er-elk` (MMD-LAYOUT-01), and `21b-alert-routing-class-elk` (MMD-LAYOUT-13, marked `variant-breaks` so the lint stays clean) |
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
`mermaid-12.3.0` and `mermaid-11.16.1` (`npm ci` in `mermaid/` installs all
three). No network is needed; a pinned version that is missing loads from
jsDelivr instead, with a warning. From `mermaid/eval/`:

```bash
python3 ../tools/lint_mermaid.py tests/*.md tests/variants/*.md ../templates/*.md
mkdir -p renders
~/.venv/bin/python ../tools/eval/evaluate.py renders tests/*.md tests/variants/*.md ../templates/*.md > renders/metrics.jsonl
```

Include the templates: they are recorded with the tests. The same run from
`mermaid/`, with the GitHub and site runs, is in the matrix's
[recording a new run](matrix/TEST-MATRIX.md#recording-a-new-run). The lint must
exit 0. `evaluate.py` renders each block with local Mermaid 12.2.0 forced to
ELK and to dagre, and as written with 12.3.0 (the GitHub approximation) and
11.16.1 with no ELK. It writes light and dark screenshots to `renders/`. Look at
both: the counts are heuristics. It also counts `labelOverlap`, edge labels
drawn on a label or a node, which the matrix does not show; when it is above 0,
open that screenshot. `render_check.py` names the labels (status `LOOK`).

Known results, all in the matrix's Current table: on 11.16.1, 03, 13, 18, and
the state template fail (a state diagram with `layout: elk` needs ELK), 05, 15,
15b, 20, and the ER template fail (the ER card needs 11.17.0), and 21 has 2
edges through nodes (a self-loop segment through EmailReceiver and Alert;
MMD-LAYOUT-13 says to report it); under dagre, 01 has 1
crossing, 03 has 1 crossing and 1 edge through a node, 13 has 4 crossings, and
the state template has 2 crossings; 01 also has 1 crossing on 11.16.1. 03g counts two crossings where
`crash` and `exit before ready` meet at their shared end. The variants 09b,
10b, and 11b show the MMD-LAYOUT-12 problem by design: edges through nodes
under dagre and on 11.16.1, and for 11b also an edge through a title under ELK
and 12.3.0. 11c has 2 label overlaps on 11.16.1, also by design.

`render_check.py` also marks three 12.3.0 as-written renders `LOOK`, which the
matrix does not record, all variants by design: 11c for text outside the white
card (a client exchange's label), 15b for 2 cardinality markers covered by the
`holds` label under ELK (MMD-LAYOUT-01), and 21b for the Route self-loop's
marker pointing away from Route under ELK (MMD-LAYOUT-13). Its comparison
copies under the other engine show the same evidence for the tests that follow
those rules: ELK covers markers in 05, 15, 20, and the ER template, and detaches
21's loop; 03g's ELK copy puts `reset-failed` on the card's edge (it has no
`SG_BODY`). The state template, 03, 07, the ER template,
and 05 were `LOOK` until r2.3.0 and are now clean (`FINDINGS.md`, "ER markers
and labels on the card edge").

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

From `mermaid/`, with the standard's revision:

```bash
~/.venv/bin/python eval/matrix/record.py --rev r2.4.0 eval/renders/metrics.jsonl [eval/renders/github/metrics.jsonl ...]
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
`prepare.py` the earlier runs' commit. From `mermaid/eval/`:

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
