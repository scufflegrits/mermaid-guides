# Evaluation of mermaid-best-practices r1.1.2

Date: 2026-12-03. Ten evaluation files in this folder, each written to the
r1.1.2 conventions (light palette, full theme-variable set, `SG_CARD` wrapper with
`direction`, stable IDs, named edge classes, classes assigned at the bottom).

## How it was tested

`tools/evaluate.py` renders every block three ways and screenshots each render on
white and on `#0d1117` (GitHub dark), into `renders/`:

| Renderer | Layout | Stands in for |
| -- | -- | -- |
| Mermaid 12.2.0 (local full build) | front matter forced to `elk` | ELK as authored locally, Mermaid Live, VS Code with `layout: elk` |
| Mermaid 12.2.0 | forced to `dagre` | dagre on a current host |
| Mermaid 11.16.1 from jsDelivr, no ELK loader | as written | GitHub (reported 11.16.1, Aug. 2026). Not GitHub itself: its CSS and sanitizing are not reproduced |

Browser: Brave (Chromium) through Python Playwright. Metrics, measured in the
browser on the rendered SVG:

- **cross**: edge/edge crossings away from shared endpoints.
- **thru**: edges that pass through a node that is not one of their endpoints.
- **title**: edges that run through a subgraph title.
- **lblOv**: edge labels overlapping nodes or other labels.
- **edgeLen**: total drawn edge length, in px.

## Results

| File | Renderer | Layout | Size | cross | thru | title | lblOv | edgeLen |
| -- | -- | -- | -: | -: | -: | -: | -: | -: |
| 01 network, edges outside-in | 12.2.0 | elk | 875×1701 | 0 | 0 | **5** | 0 | 8105 |
| 01 network, edges outside-in | 12.2.0 | dagre | 1224×1094 | **3** | 0 | **3** | 0 | 4382 |
| 01 network, edges outside-in | 11.16.1 (GitHub) | as written (elk) | 1244×1037 | **3** | 0 | **3** | 0 | 4352 |
| 01b network, edges inside-out | 12.2.0 | elk | 1052×1451 | 0 | 0 | 0 | 0 | 7676 |
| 01b network, edges inside-out | 12.2.0 | dagre | 1398×1070 | 1 | 0 | 0 | 0 | 4873 |
| 01b network, edges inside-out | 11.16.1 (GitHub) | as written | 1401×1037 | 1 | 0 | 0 | 0 | 4848 |
| 01c = 01b with groups reordered | all three |  | identical to 01b |  |  |  |  |  |
| 02a pipeline, natural order | 12.2.0 | elk / dagre | 2728×437 / 2966×461 | 0 | 0 | 0 | 0 | 5094 / 5318 |
| 02b pipeline, reversed order | all three |  | identical to 02a |  |  |  |  |  |
| 03 state lifecycle | 12.2.0 | elk | 1003×931 | 0 | 0 | 0 | 8 | 6226 |
| 03 state lifecycle | 12.2.0 / 11.16.1 | dagre | 1164×939 | **1** | **1** | 0 | 8 | 5966 |
| 04 sequence | all | n/a | 907×1059 | 0 | 0 | 0 | 0 |  |
| 05 ER, no subgraph | all |  | 457–557×1147 | 0 | 0 | 0 | 0 |  |
| 05 ER, with `subgraph` card | 12.2.0 | elk / dagre | renders | 0 | 0 | 0 | 0 |  |
| 05 ER, with `subgraph` card | 11.16.1 (GitHub) |  | **fails: "svg element not in render tree"** |  |  |  |  |  |
| 06 class | 12.2.0 | elk / dagre | 578×814 / 579×610 | 0 | 0 | 0 | 0 | 2133 / 1155 |

The state diagram's label overlaps (8) are its transition labels touching the
composite and region borders; on inspection they remain readable.

## Findings

1. **The light default holds on dark pages for flowcharts.** Every flowchart's
   white `SG_CARD` kept nodes, labels, and lines readable on `#0d1117`, in all
   three renderers. Lines at `#64748b` stayed visible outside the card.

1. **Mermaid 11 silently ignores `layout: elk`.** File 01 asks for ELK, and the
   11.16.1 render matches the dagre render: same crossings, same shape, no
   warning. Authors who check only ELK locally see a different drawing from
   GitHub readers.

1. **Edge direction mattered; declaration order did not.** Rewriting each edge from
   inside its site toward the shared network (`HQ_FW_01 <--> INTERNET` rather than
   `INTERNET <--> HQ_FW_01`) had these effects in both engines:

   - Edges crossing subgraph titles fell from 5 (ELK) or 3 (dagre) to 0.
   - Dagre crossings fell from 3 to 1, and dagre now ranks the Internet node below
     the sites rather than inside the drawing.

   Reordering the subgraph and node declarations (01c, 02b) produced
   pixel-identical metrics to the original in both engines. r1.1.2's Layout steps
   list declaration order first; in these tests it was the weakest lever.

1. **ELK produced fewer crossings, but GitHub will not use it.** ELK reached 0
   crossings on files 01 and 03; dagre reached 1. ELK also drew longer, orthogonal
   routes: about 1.6 to 1.9 times dagre's total edge length on files 01, 01b,
   and 06 (on the pipeline, ELK's edges were slightly shorter).

1. **State diagrams cannot take the white card.** `stateDiagram-v2` has no wrapper
   subgraph, so the canvas stays transparent. The mid-tone lines stay visible on
   `#0d1117`, and labels keep their white backing. Under dagre, the `reset-failed`
   transition runs through the Running composite.

1. **The ER `subgraph` card fails on GitHub's version.** This confirms r1.1.2's
   11.17.0 warning: the block does not render at all on 11.16.1.

1. **ER relationship labels are unreadable on dark pages.** Their default backing
   is translucent gray (`div.labelBkg`). `edgeLabelBackground` does not change it.
   This fixed it in both 12.2.0 and 11.16.1 (file 05b):

   ```text
   themeCSS: ".labelBkg, .edgeLabel { background-color: white; }"
   ```

   Thickening `.relationshipLine` is a trap: the crow's-foot markers scale with the
   stroke width and covered the labels.

1. **Twin labels collide.** The two `IPsec site-to-site` labels in 01b sit side by
   side under dagre where their edges cross. Distinct labels ("IPsec to branch",
   "IPsec to VPC") or one label on one edge would read better.

1. **The sequence and class examples held up as written.** Their `rect` region and
   cardinality backing kept messages and cardinalities readable on dark pages.

## Recommendations for r1.1.3

1. **Make `layout: dagre` the default** for diagrams in this repository, since
   GitHub is the main host and renders dagre whatever the source says. Keep ELK as
   an opt-in only for diagrams that are not read on GitHub, chosen after rendering
   both, with the reason in a front-matter comment. Update the starter template's
   comment and the review checklist so "check the dagre render" becomes "author in
   dagre".
1. **Reorder the Layout steps.** Put "write edges from inside a group toward the
   shared node, and from source to sink" first, as the strongest measured lever,
   ahead of merging nodes, adding wrapper groups, and pass-through nodes. Move
   declaration order to the end, as a weak lever with no effect in these tests.
1. **Add a GitHub mode to the render-check page.** Today, `?v=11.x` registers ELK,
   which GitHub does not do. Add `?github=1`: Mermaid 11.16.1 with no ELK loader.
1. **Add the layout metrics to the render-check page.** Report edge crossings,
   edges through nodes, and edges through subgraph titles beside each render.
   These caught every visual problem found here.
1. **Per-type dark-page guidance.**
   - ER: add the `.labelBkg` rule to the ER example. Make the no-`subgraph`
     version the default and the `subgraph` card the Mermaid 11.17+ option.
   - State: say it cannot take a white card. Rely on mid-tone lines and labeled
     transitions, or deliver an opaque export.
   - Warn against thickening ER relationship lines.
1. **Label rule:** no two edges in the same rank should carry identical labels.
1. **Keep this folder as a regression set.** Re-run `tools/evaluate.py` when the
   guide changes, when the local Mermaid is upgraded, or when an `info` block shows
   GitHub on a new version.
1. **Housekeeping:** `mermaid/README.md` still links r1.1.0, `mermaid-install.md`
   and the archived lessons file.

## Not verified

- The real GitHub, GitLab, and VS Code previews.

- Firefox and Safari.

- Mermaid versions other than 12.2.0 and 11.16.1.

- The metrics are heuristics:

  - Crossings use sampled paths with an endpoint tolerance of 14 px.
  - "Through" uses bounding boxes, so it can over-count for round or cylinder
    shapes.

  Every flagged case above was confirmed by looking at the screenshot.

## Re-running

```text
cd mermaid/eval-r1.1.2
~/.venv/bin/python tools/evaluate.py renders *.md > renders/metrics.jsonl
```

Needs Python Playwright, a Chromium-based browser (`BROWSER` environment variable,
default `/opt/brave.com/brave/brave`), the local `mermaid/node_modules` Mermaid
12.2.0, and network access to jsDelivr for 11.16.1.
