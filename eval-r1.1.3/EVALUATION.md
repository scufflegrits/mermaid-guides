# Test of mermaid-best-practices r1.1.3

Date: 2026-12-03. This tests r1.1.3, which is based on the
[r1.1.2 evaluation](../eval-r1.1.2/EVALUATION.md). The folder holds eight test
files, all following r1.1.3:

- `layout: dagre`
- `flowchart TB`
- edges written from inside a group outward
- distinct labels on neighboring edges
- the ER `.labelBkg` rule and no ER `subgraph` card
- the full light theme-variable set

Six files are the r1.1.2 test diagrams rewritten to these rules. Two are new and
written from scratch (`07-proxmox-backup.md`, `08-incident-triage.md`). The
guide's own six diagrams were tested too.

## Method

Two checks were run:

- **Harness.** `tools/evaluate.py` is the r1.1.2 harness. It renders with Mermaid
  12.2.0 forced to ELK, with 12.2.0 forced to dagre, and with Mermaid 11.16.1 with
  no ELK loader (an approximation of GitHub). Screenshots, on white and on
  `#0d1117`, are in `renders/`, with `renders/metrics.jsonl`.
- **The guide's own render-check page.** `tools/test_render_page.py` extracts the
  page from the r1.1.3 appendix and drives it headlessly, in default mode and with
  `?github=1`. It was run on every test file and on the guide itself.

## Results (GitHub version, as written)

| File | Size | Crossings | Through nodes | Through titles | r1.1.2 equivalent |
| -- | -: | -: | -: | -: | -- |
| 01 three-site network | 1344×1037 | 1 | 0 | 0 | 3 crossings, 3 title hits |
| 02 pipeline, now TB | 631×1903 | 0 | 0 | 1 | 2618×443 in LR |
| 03 state lifecycle | 1135×915 | 1 | 1 | 0 | unchanged |
| 04 sequence | 907×1059 | 0 | 0 | 0 | unchanged |
| 05 ER with `.labelBkg` | 557×1147 | 0 | 0 | 0 | labels were unreadable on dark |
| 06 class | 579×610 | 0 | 0 | 0 | unchanged |
| 07 Proxmox backup (new) | 1042×1106 | 0 | 0 | 2 |  |
| 08 incident triage (new) | 631×1565 | 0 | 0 | 0 |  |
| Guide blocks 1–6 |  | 0 | 0 | 0 | starter template was 983×1565 under dagre; now 1324×849 |

The render-check page reported the same counts as the harness for every file, in
both modes. All renders were clean: no parse failures and no negative sizes.

## Findings

1. **The r1.1.3 rules worked as intended.**
   - Writing edges inside-out removed every title hit in the network diagram.
   - Distinct IPsec labels no longer collide.
   - ER relationship labels are opaque on dark pages, in both Mermaid versions.
   - The starter template's chain-free legend packs into one row.
1. **TB is more readable.** The pipeline went from 2,618 px wide to 631 px, which
   fits a page column without scaling. Diagrams 07 and 08 were written TB from the
   start and read top to bottom with no crossings.
1. **Edges entering a group from above run through its centered title.** This gave
   one title hit in the TB pipeline (the "yes" edge into Deploy) and two in 07. The
   r1.1.3 layout levers do not remove it; see "Follow-up: the open items" below for
   the two fixes found.
1. **07: an ungrouped node was clipped.** Under Mermaid 12.2.0 dagre (not on
   11.16.1), the sync line ran through the "Monitoring - PLANNED" node, which sat
   outside every group, between the two sites. Fixed below.
1. **03: a transition ran through a composite.** Under dagre, `reset-failed` ran
   through the Running composite. Fixed below by splitting the diagram.

## Follow-up: the open items

Date: 2026-12-04. The variants are in `open-items/`, their renders and metrics in
`renders/open-items/`. Counts are on 11.16.1 (GitHub) / 12.2.0 dagre.

Before this follow-up, "through titles" counted an edge crossing the title's whole
label box. Both `tools/evaluate.py` and the guide's render-check page now count it
only where the edge crosses the title's visible text, because a padded title (see
02b) moves its text away from the box's center. All results above were re-run with
the new count and are unchanged.

### Edges through a group title (02, 07)

| Variant | Through titles | Result |
| -- | -: | -- |
| 02 as written | 1 / 1 | "yes" enters Deploy through its title |
| 02a: titles padded with raw U+00A0 | 1 / 1 | stripped; no change |
| 02b: titles padded with 24 `#nbsp;` entities | **0 / 0** | text moves left of the incoming edges; group sizes unchanged |
| 02c: `subGraphTitleMargin` top 4, bottom 16 | 1 / 1 | more space, same hit |
| 02d: Build and Deploy untitled | **0 / 0** | the names must move to a legend or a node |
| 07g, 07h: 07a with "On-site backup" padded left or right | 2 / 1, 1 / 1 | edges fan in from both sides, so the text moves into another edge |

Both fixes are now in the guide's Layout section. One-sided `#nbsp;` padding works
only when every entering edge comes from one side.

### 07: ungrouped node clipped by the sync line

| Variant | Through nodes | Through titles |
| -- | -: | -: |
| 07 as written | 0 / **1** | 2 / 0 |
| **07a: Monitoring inside the on-site group** | **0 / 0** | 1 / 0 |
| 07b: Monitoring edge written from Monitoring | 0 / 0 | 1 / 1 |
| 07c: Admin and Monitoring in an Operations group | 0 / 0 | 1 / 1 |
| 07d: 07c plus the Monitoring edge reversed | 0 / 0 | 1 / 0 |
| 07e: Monitoring declared first | 0 / **1** | 2 / 0 |
| 07f: sync edge declared after Monitoring | 0 / **1** | 2 / 0 |

Each variant had 0 crossings in both versions.

07a is the cleanest: grouped with its owner, the node no longer sits where long
edges pass. Its remaining hit is the pve03 fan-in curve through "backup", which
stays legible. Declaration order again changed nothing. New guide step: "Put every
node in the group that owns it."

### 03: a transition through a composite

| Variant | Crossings | Through nodes | Size (GitHub) |
| -- | -: | -: | -- |
| 03 as written | 1 / 1 | **1 / 1** | 1135×915 |
| 03a, b, c, e, f, j: six reorderings of transitions and declarations | 1–2 | **1** | 1067–1135 wide |
| 03d: `direction LR` | 1 / 1 | **1 / 1** | 1288×743 |
| 03h: no parallel regions | 1 / 1 | **1 / 1** | 968×765 |
| 03i: `direction LR` inside the composite | 1 / 1 | **2 / 2** | 1506×915 |
| **03g: Running as a simple state, regions in a separate diagram** | 2 / 2 | **0 / 0** | **605×486** |

The two crossings counted in 03g are `crash` and `exit before ready` meeting just
above Failed, their shared end; the screenshot reads cleanly. The guide's state
diagram section now says to split a composite out instead of reordering.

## Third-party online editors

Date: 2026-12-04. `tools/sites/run.py` pasted the eight test files, the three
fixes (02b, 03g, 07a), and the guide's six blocks into three public editors
through Playwright, then measured each site's own drawing. Results and
screenshots are in `renders/sites/`. Only these fictitious test diagrams were
pasted. A marker comment in every diagram was watched for in outgoing requests,
and none carried it.

| Site | Mermaid (`info`) | Page | Result |
| -- | -- | -- | -- |
| mermaidviewer.com | 12.3.0 | light | Every block rendered with our theme and dagre layout; counts match the local 12.2.0 dagre run (01: 1 crossing, 07: the Monitoring clip, 07a and 02b clean) |
| mermaid-drawing.com | 11.17.2 | dark | Every block rendered. The white card and the ER `.labelBkg` rule held on its dark page. **02b's `#nbsp;` padding showed as literal `&nbsp;` text** across widened groups |
| mermaidpreview.com | 10.9.6 | light | Every diagram with edge IDs failed to parse, and the site kept showing the last diagram that rendered. 03, 04, 05, 06, and 03g rendered |

Follow-up checks with plain Mermaid from jsDelivr:

- **Edge IDs:** `A edge_a_b@--> B` was rejected by 10.9.6 and 11.0.0 through
  11.4.0. It parsed, with the edge class applied, from 11.5.0.
- **`#nbsp;`:** 11.16.1, 11.17.2, and 12.3.0 all rendered `#nbsp;` padding
  correctly under every `securityLevel`. The literal text is mermaid-drawing's
  own label handling. The guide now lists the untitled group first, as the
  portable fix.

## Real GitHub (secret gist)

Date: 2026-12-04. The repository is private, so GitHub's renderer was reached
through a secret gist holding only the test diagrams: the eight test files, 02b,
02d, 03g, 07a, an `info` block, and 01e (test 01 with `layout: elk`). The gist was
deleted after the run. `tools/github/run_gist.py` measured the SVG inside each of
GitHub's `viewscreen.githubusercontent.com` frames with the same MEASURE script,
and screenshotted each frame in GitHub's light and dark modes (`renders/github/`).

| Test | Size | Crossings | Through nodes | Through titles |
| -- | -- | -: | -: | -: |
| 01 as written (dagre) | 1421×1150 | 1 | 0 | 0 |
| **01e: `layout: elk`** | **1132×1531** | **0** | 0 | 0 |
| 02 | 762×2036 | 0 | 0 | 1 |
| 02b: `#nbsp;` padding | 762×2036 | 0 | 0 | **0** |
| 02d: untitled groups | 762×2036 | 0 | 0 | **0** |
| 03 | 1164×939 | 1 | 1 | 0 |
| 03g: split | 627×510 | 2 | **0** | 0 |
| 04, 05, 06, 08 | as local | 0 | 0 | 0 |
| 07 | 1302×1222 | 0 | **1** | 0 |
| 07a: Monitoring grouped | 1087×1222 | 0 | **0** | 0 |

Findings:

1. **GitHub runs Mermaid 12.3.0 and honors `layout: elk`.** The `info` block
   reported v12.3.0, and 01e was drawn by ELK: orthogonal routes, the r1.1.2
   ELK shape, and 0 crossings. r1.1.3's reason for the dagre default ("GitHub
   lays out with dagre whatever the front matter says") is out of date.
1. **GitHub now matches 12.x dagre, not the 11.16.1 approximation.** 07's
   Monitoring clip appears on GitHub, as it did on local 12.2.0 dagre and
   mermaidviewer.com 12.3.0.
1. **Every fix held on GitHub.** `#nbsp;` padding rendered as space, not literal
   text, and moved "Deploy" clear of the "yes" edge. 02d, 03g, and 07a measured
   as they did locally.
1. **Edge IDs parse**, so every r1.1.3 diagram rendered.
1. **Dark mode:** the white card, the ER `.labelBkg` labels, and the state
   diagram's mid-tone lines all stayed readable. GitHub's pan and zoom controls
   cover the frame's corners, and frames wider than the column are scaled down.

### Second run: every diagram under `layout: elk`

The same day, two more secret gists, also deleted after the run: the guide's six
blocks as written, and every test, fix, and guide block with `layout: dagre`
changed to `layout: elk` (the sequence diagrams have no layout key). Results are
in `renders/github-guide/` and `renders/github-elk/`. The guide's six blocks
measured clean under both engines.

| Test | dagre (as written) | ELK | ELK size | Edge length, dagre → ELK |
| -- | -- | -- | -- | -- |
| 01 | 1 crossing | clean | 1132×1531 | 2981 → 6092 |
| 02 | 1 title hit | 2 title hits | 816×1797 | 4528 → 4789 |
| 02b, 02d | clean | clean | 816×1797, 816×1743 |  |
| 03 | 1 crossing, 1 through node | **clean** | 1003×931 | 4602 → 5577 |
| 03g | 2 crossings (shared end) | clean | 558×610 |  |
| 07 | 1 through node | 4 title hits | 911×1343 | 2213 → 3219 |
| 07a | clean | 2 title hits | 911×1409 |  |
| 04, 05, 06, 08 | clean | clean |  |  |

What this shows:

1. **ELK removed every crossing and every edge through a node**, with no source
   changes. On 03 it kept the Running composite intact and routed `reset-failed`
   around it, so the split (03g) is needed only under dagre.
1. **ELK's cost is title hits and longer edges.** ELK routes edges straight down
   into a group's top edge, through the centered title: two in "On-site backup"
   and "Off-site backup" on 07a, which stay legible. The two title fixes
   (02b, 02d) worked under ELK as they did under dagre. Edges ran 1.1 to 2 times
   longer, with right-angle bends.
1. **Neither engine is clean on everything as written.** Dagre needs the split
   (03g) and grouping (07a); ELK needs a title fix on groups entered from above.

## Not verified

- GitHub repository pages (the gist uses the same renderer), GitLab, and VS Code
  previews.
- Firefox and Safari.
- Layout on Mermaid versions other than 11.16.1, 11.17.2, 12.2.0, and 12.3.0.
  Earlier versions were checked only for edge-ID parsing (10.9.6, 11.0.0 to
  11.5.0).
- The counts are heuristics; every flagged case above was confirmed by looking at
  the screenshot.

## Re-running

```text
cd mermaid/eval-r1.1.3
~/.venv/bin/python tools/evaluate.py renders *.md > renders/metrics.jsonl
~/.venv/bin/python tools/evaluate.py renders/open-items open-items/*.md > renders/open-items/metrics.jsonl
cd tools/sites && ~/.venv/bin/python run.py ../../renders/sites > ../../renders/sites/metrics.jsonl
~/.venv/bin/python tools/github/run_gist.py GIST_URL renders/github > renders/github/metrics.jsonl  # from mermaid/eval-r1.1.3
~/.venv/bin/python tools/test_render_page.py PAGE.html 01-three-site-network.md
```
