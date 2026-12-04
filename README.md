# Mermaid documentation

Start with the guide for the task you are doing:

| Document | Purpose |
| -- | -- |
| [Diagram standard (draft)](mermaid-standard-r2.0.0.md) | The rules new diagrams are generated from, each with an ID, a level, a check, and a link to its rationale; written for AI agents |
| [Linter](tools/README.md) | `tools/lint_mermaid.py` checks diagram source against the standard's lint rules, by rule ID; `tools/tests/` keeps it in step with the standard and templates |
| [Templates](templates/) | One tested starting block per diagram type (flowchart, state, class, ER, sequence), loaded with the standard |
| [r2.0.0 template evaluation](eval-r2.0.0/EVALUATION.md) | The templates measured on GitHub, in VS Code 1.149, and locally |
| [Code conventions and starter template](mermaid-best-practices-r1.1.4.md) | Naming, source organization, classes, labels, worked examples, review standards, and a portable render-check page for new diagrams |
| [Installation and setup](mermaid-install-r1.0.1.md) | Node.js, CLI, Puppeteer browser, fonts, verification, linter, and installation troubleshooting |
| [Authoring and export reference](mermaid-reference.md) | Syntax, infrastructure examples, layout, styling, export options, and official reference links |
| [r1.1.2 evaluation](eval-r1.1.2/EVALUATION.md) | Test diagrams rendered under ELK, dagre, and GitHub's Mermaid version, with measured crossings and screenshots; the evidence behind r1.1.3 |
| [r1.1.4 evaluation](eval-r1.1.4/EVALUATION.md) | The r1.1.4 tests, clean on GitHub under ELK; checked in the VS Code preview too; a state diagram with `layout: elk` fails on Mermaid 11 hosts without ELK |
| [r1.1.3 evaluation](eval-r1.1.3/EVALUATION.md) | The r1.1.3 tests, the open-item variants, the online-editor checks, and dagre against ELK on real GitHub; the evidence behind r1.1.4 |
| [Render test matrix](test-matrix/TEST-MATRIX.md) | Each test diagram's result per renderer and per guide revision, generated from recorded runs |
| [Text diagram tools](diagrams-reference.md) | Graph-Easy and PlantUML examples, plus comparison with Mermaid image output |

Worked diagrams live in [architecture/](architecture/) and [flowchart/](flowchart/).
For a large, multi-section diagram (nested subgraphs with their own directions, an
in-diagram rules row, and a legend built from sample nodes), see the
[2026 MLB playoff bracket](flowchart/mlb-playoff-2026.md). It pins Dagre
rather than ELK, for the reason given in the
[code conventions](mermaid-best-practices-r1.1.4.md#layout-engine-elk-or-dagre), which make ELK the default and keep dagre for such cases.
Each diagram carries its own palette and layout engine in its own YAML front
matter ([configuration](mermaid-best-practices-r1.1.4.md#configuration)); see the
[export reference](mermaid-reference.md#match-a-github-or-vs-code-dark-appearance).
The [Puppeteer configuration](puppeteer-config.json) disables browser sandboxing;
use it only under the conditions described in
[browser troubleshooting](mermaid-install-r1.0.1.md#chromium-fails-to-start).

Installation procedures belong in `mermaid-install-r1.0.1.md`; other guides link to them.
The former `mermaid-setup.md` has been consolidated there, and the links from
`mermaid-reference-links.md` are included in the authoring reference's Further reading section.
The formatting lessons (r1.0.6) are archived; r1.1.4 carries the rules they produced.
