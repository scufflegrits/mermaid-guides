# Test of mermaid-standard r2.0.0 templates

Date: 2026-12-04. This tests the five templates in `../templates/` that
[mermaid-standard-r2.0.0](../mermaid-standard-r2.0.0.md) tells agents to start
from, plus one variant:

- `flowchart`: the r1.1.4 starter template.
- `state`, `class`, `er`, `sequence`: built from the r1.1.4 test diagrams 03, 06,
  05, and 04, with numbered section comments. The class template adds the full
  light theme-variable set.
- `variants/02b-title-nbsp-elk.md`: the r1.1.3 pipeline with one-sided `#nbsp;`
  title padding, under ELK, to check MMD-LAYOUT-09's padding fix in VS Code.

## Method

The tools are the r1.1.4 ones, run from this folder:

- **Harness:** `../eval-r1.1.4/tools/evaluate.py` with local Mermaid 12.2.0 forced
  to ELK and to dagre, and Mermaid 12.3.0 and 11.16.1 (no ELK) from jsDelivr, as
  written. Results in `renders/metrics.jsonl`.
- **GitHub:** a secret gist holding only these diagrams and an `info` block,
  measured with `../eval-r1.1.4/tools/github/run_gist.py` and then deleted.
  Results in `renders/github/`.
- **VS Code:** the Markdown preview of VS Code 1.149.0 (Mermaid 12.2.0), driven
  by `../eval-r1.1.4/tools/vscode/preview.py` on `vscode-check.md`, measured by
  `measure.py`. Results and screenshots in `renders/vscode/`.

## Results

| Template | GitHub 12.3.0 | VS Code 1.149.0 | Local ELK 12.2.0 | dagre copy | Mermaid 11, no ELK |
| -- | -- | -- | -- | -- | -- |
| flowchart | clean | clean | clean | clean | clean (dagre) |
| state | clean | clean | clean | 1 crossing, 1 through node | fails: `Unknown layout algorithm: elk` |
| class | clean | clean | clean | clean | clean (dagre) |
| er | clean | clean | clean | clean | clean (dagre) |
| sequence | clean | clean | clean | clean | clean |
| 02b `#nbsp;` padding | clean | clean | clean | clean | clean (dagre) |

"Clean" means 0 crossings, 0 edges through nodes, and 0 edges through titles.

## Findings

1. **Every template is clean on GitHub and in VS Code**, the two hosts the
   standard targets.
1. **`#nbsp;` title padding works in VS Code 1.149.0.** The padded titles moved
   left of their entering edges, with no literal `&nbsp;` text, as on GitHub.
   MMD-LAYOUT-09 now lists both hosts.
1. **The state template behaves as the standard says.** It fails on Mermaid 11
   without ELK and draws a transition through its composite under dagre; the
   template's "must render on Mermaid 11 without ELK" section gives the
   alternative (MMD-LAYOUT-04).
1. **The class template's light set reads on dark pages.** In the VS Code
   screenshot on the dark editor background, class boxes, relationship labels,
   and cardinalities all had light backing.

## Not verified

- GitHub repository pages (the gist uses the same renderer) and GitLab.
- Firefox and Safari.
- The counts are heuristics; the flagged dagre result was confirmed in r1.1.4.
