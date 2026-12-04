# Test of mermaid-best-practices r1.1.4

Date: 2026-12-04. This tests r1.1.4, which made `layout: elk` the default after
the [r1.1.3 evaluation](../eval-r1.1.3/EVALUATION.md) measured both engines on
real GitHub. The eight test files are the r1.1.3 tests rewritten to r1.1.4; each
file's first line says what changed:

- `layout: elk` in every file except the sequence diagram, which has no layout
  engine.
- 02: the Build and Deploy groups untitled (r1.1.3 variant 02d), the portable fix
  for edges through a title.
- 03: the Running composite kept, since ELK routed around it on GitHub.
- 07: Monitoring inside the on-site group (r1.1.3 variant 07a), and the on-site
  and off-site groups untitled; the PBS node labels name each site.

`open-items/03g-state-split-dagre.md` is the r1.1.3 split state diagram, unchanged
(`layout: dagre`), kept as the alternative to 03 for hosts without ELK.

## Method

The tools were in this folder's `tools/` when this evaluation ran; they now live
in `../tools/eval/` for every evaluation, and the paths below point there.

- **Harness.** `../tools/eval/evaluate.py` renders every block with the local Mermaid
  12.2.0 forced to ELK and to dagre, and as written with two copies from
  jsDelivr: 12.3.0 (the GitHub approximation, since GitHub reported 12.3.0) and
  11.16.1 with no ELK loader (a host that falls back to dagre). Results in
  `renders/metrics.jsonl` and `renders/open-items/metrics.jsonl`.
- **Real GitHub.** `../tools/eval/github/run_gist.py` measured a secret gist holding only
  the test diagrams, 03g, and the guide's six blocks, then the gist was deleted.
  Results in `renders/github/`.
- **Online editors.** `../tools/eval/sites/run.py` pasted the same diagrams (without 03g)
  into mermaidviewer.com (12.3.0) and mermaid-drawing.com (11.17.2). A marker
  comment was watched for in outgoing requests; none carried it. Results in
  `renders/sites/`.
- **Render-check page.** The r1.1.4 page was extracted from the guide and run on
  the guide in default mode, `?github=1`, and `?v=11.16.1&noelk=1`, each with
  "as written + elk + dagre": 18 of 18 renders clean in each mode.

The per-renderer results are in `../test-matrix/TEST-MATRIX.md`.

## Results on real GitHub (Mermaid 12.3.0)

| File | Size | Crossings | Through nodes | Through titles | r1.1.3 on GitHub |
| -- | -- | -: | -: | -: | -- |
| 01 three-site network | 1132×1531 | 0 | 0 | 0 | 1 crossing |
| 02 pipeline, untitled groups | 816×1743 | 0 | 0 | 0 | 1 title hit |
| 03 state lifecycle, composite kept | 1003×931 | 0 | 0 | 0 | 1 crossing, 1 through node |
| 04 sequence | 921×1107 | 0 | 0 | 0 | clean |
| 05 ER | 457×1147 | 0 | 0 | 0 | clean |
| 06 class | 578×814 | 0 | 0 | 0 | clean |
| 07 Proxmox backup | 911×1355 | 0 | 0 | 0 | 1 through node |
| 08 incident triage | 706×1632 | 0 | 0 | 0 | clean |
| Guide blocks 1–6 |  | 0 | 0 | 0 | clean |

Every r1.1.4 diagram measured clean on GitHub, the first revision to do so. The
screenshots were checked on GitHub's light and dark modes; 07's untitled groups
read clearly because the node labels carry the site names.

## Findings

1. **ELK plus the title fix gave clean drawings on every Mermaid 12 renderer:**
   GitHub, the 12.3.0 approximation, local 12.2.0, and mermaidviewer.com.

1. **A state diagram with `layout: elk` fails on Mermaid 11 without ELK.** Test 03
   showed "Syntax error in text" on mermaid-drawing.com (11.17.2), and the harness
   got `Unknown layout algorithm: elk` from 11.16.1. A minimal check with plain
   Mermaid from jsDelivr, front matter or init directive:

   | Mermaid | flowchart | state | class | ER |
   | -- | -- | -- | -- | -- |
   | 11.4.0, 11.10.0, 11.16.1, 11.17.2 | falls back to dagre | **fails** | falls back | falls back |
   | 12.3.0 | ELK | ELK | ELK | ELK |

   The guide had said a host without ELK falls back to dagre silently; that is
   true for flowchart, class, and ER diagrams only. The guide now says so; see
   the decision below.

1. **The dagre fallback stays readable for the other types.** On 11.16.1 without
   ELK, the r1.1.4 flowcharts drew as dagre: 01 kept its one crossing, and 02 and
   07 were clean. The guide's own blocks were clean.

1. **The dagre alternative for 03 renders everywhere.** 03g (`layout: dagre`,
   Running split out) rendered on 12.3.0, 12.2.0, and 11.16.1 with no edge
   through a node. Its two counted crossings are `crash` and `exit before ready`
   meeting at their shared end, as in r1.1.3.

1. **mermaidviewer.com now draws into a fixed canvas.** Its reported size was
   1784×1184 for every diagram, so its sizes are not comparable; the counts,
   measured on the drawing's own geometry, are.

## VS Code preview

VS Code's built-in preview was checked in two ways:

- **Bundled versions.** The `mermaid-markdown-features` extension asks for
  Mermaid `^11.15.0` in 1.121 to 1.135, `^11.16.1` in 1.140 to 1.145 (each with
  `@mermaid-js/layout-elk`, registered in the 1.145.0 source), and `^12.2.0` in
  1.147 to 1.149. The 1.149.0 build (Dec. 2, 2026) contains Mermaid 12.2.0 and its
  ELK chunk. The preview initializes Mermaid with `layout: "dagre"` per diagram
  type; with that initialization and Mermaid 12.2.0 in a browser, front-matter
  `layout: elk` still gave ELK drawings.
- **The real preview.** `../tools/eval/vscode/preview.py` opened `../tools/eval/vscode/check.md`
  (an `info` block, then 01, 03, 05, 06, and 07 as written and forced to dagre)
  in the installed VS Code under Xvfb with a throwaway profile, opened the
  Markdown preview, and saved each SVG; `../tools/eval/vscode/measure.py` measured them.
  It was run on 1.144.0 and, after an upgrade the same day, on 1.149.0
  (`renders/vscode/`).

| Test | 1.149.0, `layout: elk` | 1.144.0, `layout: elk` | dagre copy (both) |
| -- | -- | -- | -- |
| `info` | Mermaid 12.2.0 | Mermaid 11.17.2 |  |
| 01 network | 1042×1355, clean | 787×1108, clean | 1 crossing |
| 03 state | 915×862, clean | 464×907, clean | 1 crossing, 1 through node |
| 05 ER | clean | clean | clean |
| 06 class | clean | clean | clean |
| 07 backup | clean | clean | clean |

In 1.149.0 the ELK state diagram matched Mermaid 12's ELK drawing on GitHub:
top to bottom, regions side by side. In 1.144.0, Mermaid 11 with the ELK add-on
drew it bottom to top with the regions stacked; still clean, but a different
shape.

## Decision: state diagrams keep ELK

The two main hosts, GitHub (12.3.0) and VS Code's preview, both drew the ELK
state diagram cleanly. r1.1.4 therefore keeps `layout: elk` for state diagrams
and warns that they fail on Mermaid 11 hosts without ELK, such as
mermaid-drawing.com, pointing to `layout: dagre` with the split composite (03g)
for diagrams that must render there.

## Not verified

- GitHub repository pages (the gist uses the same renderer) and GitLab.
- VS Code releases other than 1.144.0 and 1.149.0, and the pre-1.121
  `bierner.markdown-mermaid` extension.
- Firefox and Safari.
- The counts are heuristics; every flagged case was confirmed in a screenshot.

## Re-running

From `mermaid/eval-r1.1.4`:

```text
~/.venv/bin/python ../tools/eval/evaluate.py renders 0*.md ../mermaid-best-practices-r1.1.4.md > renders/metrics.jsonl
~/.venv/bin/python ../tools/eval/evaluate.py renders/open-items open-items/*.md > renders/open-items/metrics.jsonl
~/.venv/bin/python ../tools/eval/github/run_gist.py GIST_URL renders/github > renders/github/metrics.jsonl
~/.venv/bin/python ../tools/eval/sites/run.py renders/sites 0*.md ../mermaid-best-practices-r1.1.4.md > renders/sites/metrics.jsonl
```

The gist holds `00-info.md` (an `info` block) and one file per test containing
only its `mermaid` blocks; see `../tools/eval/github/run_gist.py`.
