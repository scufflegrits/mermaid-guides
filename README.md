# Mermaid documentation

## Making a diagram

New and edited diagrams follow the standard. Agents in this repository use the
`mermaid-diagram` Claude Code skill (`../.claude/skills/mermaid-diagram/`),
which runs this workflow.

| Document | Purpose |
| -- | -- |
| [Diagram standard r2.5.0](mermaid-standard-r2.5.0.md) | The rules new diagrams are generated from, each with an ID, a level, a check, and a link to its rationale; written for AI agents |
| [Templates](templates/) | One tested starting block per diagram type: [flowchart](templates/flowchart.md), [state](templates/state.md), [class](templates/class.md), [ER](templates/er.md), [sequence](templates/sequence.md) |
| [Tools](tools/README.md) | `lint_mermaid.py` checks source against the standard by rule ID; `render_check.py` renders and measures each block and saves light and dark screenshots; `render-check.html` does the same in any browser; `eval/` holds the evaluation harness |

## Background

| Document | Purpose |
| -- | -- |
| [Rationale guide r1.1.9](mermaid-best-practices-r1.1.9.md) | Why each rule is what it is: the measurements, failure stories, and host findings behind the standard |
| [Installation and setup](mermaid-install-r1.0.1.md) | Node.js, Mermaid CLI, Puppeteer browser, fonts, verification, and troubleshooting |
| [Toolchain setup](mermaid-toolchain-setup-r1.0.1.md) | Python (venv or uv) with mdformat and Playwright, a browser, Node.js and `npm ci` for the lint, render, and evaluation tools, on Debian 13 and Windows 11 PowerShell |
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
| [Evaluation findings](eval/FINDINGS.md) | Every evaluation, newest first: outside review 03, self-loops by kind, and state self-transitions (r2.5.0), outside review 02 and class self-relationships (r2.4.0), ER markers and labels on the card edge (r2.3.0), outside review 01 (r2.2.1), hubs under the dagre fallback (r2.1.0, r2.2.0), model comparisons, the r2.0.0 templates and white cards, ELK as the default (r1.1.4), real GitHub and the title fixes (r1.1.3), ELK against dagre (r1.1.2) |
| [Render test matrix](eval/matrix/TEST-MATRIX.md) | Each test diagram's result per renderer and per revision, generated from recorded runs |

The tests themselves, and how to run and record them, are in
[eval/](eval/README.md).

Superseded revisions, the formatting lessons, and one-off scripts are in
`99_Archive/` (untracked; git history keeps them).
