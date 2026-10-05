# Mermaid formatting lessons — r1.0.6

Practical lessons for formatting Mermaid drawings: layout, labels, subgraphs,
edge styling, themes, and renderer gotchas. The examples come from network
architecture and training flowcharts, but the techniques apply to other drawings.
For basic syntax and full export commands, use the [authoring reference](mermaid-reference.md).
For consistent new source, follow the [code conventions and starter template](mermaid-best-practices.md).
Tool installation belongs in the [setup guide](mermaid-install.md).

Revision r1.0.6 adds the MLB bracket follow-up: ELK ignores `flowchart.curve`,
Dagre's `step` curves, a parser failure caused by a bare `%%` line, HTML-label
wrapping width, the white wrapper subgraph for dark pages, and YAML front matter.
Revision r1.0.5 added the counter-case to the ELK recommendation: ELK ignores a
subgraph's `direction`, and GitHub renders every diagram with Dagre. Revision r1.0.4
brought the earlier formatting observations together, clarified which behaviors depend
on the viewer, and condensed the export advice. Recorded measurements below are
historical results, not new measurements for this revision.

The edge-ID and DREN-shape lessons below were verified during the September 15,
2026 session. The two-column and review additions record the September 25, 2026 session with
`mmdc 12.0.0`. The subgraph-direction and GitHub layout lessons record the
October 4, 2026 session, also with `mmdc 12.0.0`; the r1.0.6 additions come from
the same bracket work (`mmdc 12.0.0`, bundled Mermaid 12.1). Renderer observations describe the versions tested here; check
the actual viewer before treating a rendering workaround as a universal rule.

## Contents

- [Layout engines: ELK and Dagre](#layout-engines-elk-and-dagre)
- [ELK algorithm variants](#elk-algorithm-variants)
- [Known bugs / hard limitations](#known-bugs--hard-limitations)
- [Sibling ordering is not something you control directly](#sibling-ordering-is-not-something-you-control-directly)
- [Two columns for long lists: a measured example](#two-columns-for-long-lists-a-measured-example)
- [Labels, wrapping, and subgraph titles](#labels-wrapping-and-subgraph-titles)
- [Compare the actual target renderers](#compare-the-actual-target-renderers)
- [Record what a diagram review actually verified](#record-what-a-diagram-review-actually-verified)
- [Subgraph structural pitfalls](#subgraph-structural-pitfalls)
- [Bulk-renaming IDs safely](#bulk-renaming-ids-safely)
- [The `%%{init}%%` directive parser is fragile](#the-init-directive-parser-is-fragile)
- [Useful syntax patterns](#useful-syntax-patterns)
- [Edges, indexes, and document line numbers](#edges-indexes-and-document-line-numbers)
- [Named edge IDs and styling classes](#named-edge-ids-and-styling-classes)
- [DREN shapes and crooked arrowheads](#dren-shapes-and-crooked-arrowheads)
- [Keeping multiple architecture views consistent](#keeping-multiple-architecture-views-consistent)
- [Styling conventions used in this project](#styling-conventions-used-in-this-project)
- [Verifying edge styling](#verifying-edge-styling)
- [Exporting to PNG: backgrounds and resolution](#exporting-to-png-backgrounds-and-resolution)
- [Final drawing review](#final-drawing-review)

## Layout engines: ELK and Dagre

Choose the engine explicitly when its behavior matters. The older tests below used
Dagre as the default; Mermaid 12 documents ELK as the flowchart default. The CLI
package version and its bundled Mermaid library version are separate, so record both
when comparing results. See [Mermaid flowchart defaults](https://mermaid.js.org/syntax/flowchart.html).

The historical examples set the engine through an init directive:

```
%%{init: {"layout": "elk", ...}}%%
```

- Do not rely on an omitted or unrecognized layout value selecting Dagre.
  Defaults and available engines depend on the Mermaid version and integration.
- `"layout": "elk"` switches to the **Eclipse Layout Kernel** (`elk.layered`
  under the hood), which generally produces tighter, more orthogonal layouts
  for graphs with nested subgraphs — this is why the original architecture diagrams in this
  directory use it.
- **Dagre can silently misplace nodes outside their own subgraph's box** when
  a subgraph has several edges arriving from outside it. We hit this
  directly: `6263-SAIL-OFFICE` was declared inside `subgraph ACCESS`, but
  under Dagre it rendered visually *outside* the Access-switches box, with
  its connecting edge from `CORE` appearing to dangle into nowhere. Switching
  back to `"layout": "elk"` fixed it immediately — every node rendered fully
  contained in its subgraph again. If a subgraph's box looks like it isn't
  actually enclosing all its members, check whether `elk` got dropped from
  the init line before doing anything else.
- **ELK ignores a subgraph's `direction`.** It lays every subgraph out in the
  diagram's overall direction. The
  [2026 MLB bracket](flowchart/mlb-playoff-2026-r1.0.4.md) is a `flowchart TB`
  page holding a bracket subgraph set to `direction LR`, with the rules and
  legend stacked below it. Under ELK the bracket's rounds stacked top to bottom
  and its labels wrapped heavily. Removing the `~~~` link that stacks the
  blocks changed nothing. Setting the whole chart to `flowchart LR` fixed the
  bracket but moved the rules and legend to its right. Dagre honored the
  subgraph direction, so that diagram pins `"layout": "dagre"`. This is the
  exception recorded in the
  [code conventions](mermaid-best-practices.md#source-organization).
- **ELK ignores `flowchart.curve`.** It routes every edge orthogonally, with
  right-angle turns and small rounded corners, whatever `curve` says. Rendering
  the MLB bracket with the `mmdc 12` default and with `"layout": "elk"` gave
  identical right-angle edges; with `"layout": "dagre"` the same source drew
  `"curve": "basis"` as gentle curves. VS Code's preview also renders those files
  with Dagre. Curved lines in one viewer and right angles in another usually mean
  the two viewers chose different engines, not that the curve setting failed.
- **Right angles under Dagre come from `"curve": "step"`**, with `stepBefore`
  and `stepAfter` moving where the turn happens. Dagre's step routing is cruder
  than ELK's: in the MLB bracket, two edges (the "3 hosts 6" edge and seed 2's
  "bye" edge) shared a segment, and some arrowheads met boxes at awkward angles.
  Keep `"basis"` with Dagre unless right angles matter more than clean routing.
- **`"curve": "monotoneX"` gives straight lines where they can be straight.**
  It passes through Dagre's route points without overshooting, so a straight run
  stays straight and only the bends curve. `"linear"` joins the same points with
  sharp kinks. MLB bracket r1.0.4 uses `monotoneX` in both diagrams.
- **Route a skipped round through a pass-through node.** In the MLB bracket, the
  seed 1 and seed 2 "bye" lines jumped across the Wild Card column and crossed the
  3/6 winner's line on the way into the Division Series box. Adding a dashed
  `bye` node to the Wild Card subgraph, declared in bracket order (bye, 4/5, bye,
  3/6), let Dagre order those lines with the series. Every crossing right of the
  seeding column disappeared.
- **A Dagre-pinned diagram that suddenly renders stacked has fallen back to
  ELK.** If an `mmdc` export of the MLB bracket ever shows its rounds top to
  bottom, check that `"layout": "dagre"` is still in the init block and that the
  block still parses.
- **GitHub does not support ELK.** As of October 2026, GitHub's Markdown
  renderer ignores `"layout": "elk"` and lays out every diagram with Dagre
  ([community discussion](https://github.com/orgs/community/discussions/138426)).
  A diagram that relies on ELK to keep nodes inside their subgraphs can still
  show the misplacement described above when read on GitHub. Render a
  GitHub-bound diagram with Dagre as well, by passing `mmdc -c` a config file
  containing `{"layout": "dagre"}`, and judge it under the engine its readers'
  viewer actually uses. To see which Mermaid version a viewer runs, render a
  block containing only `info`.

## ELK algorithm variants

Mermaid-cli registers more than one ELK algorithm as a `"layout"` value
(found by reading `layouts.ts` in the installed `@mermaid-js/layout-elk`
package):

```
"elk"            -> elk.layered   (the default / only one that's reliable here)
"elk.stress"
"elk.force"
"elk.mrtree"
"elk.sporeOverlap"
```

So `%%{init: {"layout": "elk.mrtree"}}%%` is valid syntax and mermaid will
try to use it.

**`elk.mrtree` is broken for any diagram that uses subgraphs**, at least in
the `@mermaid-js/mermaid-cli@11.16.0` bundle installed here. It throws:

```
TypeError: Cannot read properties of undefined (reading 'filter')
  at insertEdge (.../mermaid-layout-elk/.../chunk-NYLMYSPG.mjs:813:25)
```

Confirmed by bisecting a minimal repro down to: **any single edge that
crosses into a subgraph boundary** crashes it, even an empty subgraph with
one node and one inbound edge. A flat graph with no subgraphs at all renders
fine under `elk.mrtree`. Since every diagram here relies on subgraphs
(Access switches, host groups, sites), `elk.mrtree` is a dead end unless the
grouping boxes are dropped entirely — and dropping them breaks other things
too (see below), so it's not a real workaround.

In this reproduction, the internal exception pointed to a layout-engine failure.
Reduce similar failures to a small example and compare supported engines before
rewriting the full drawing. An internal exception alone does not identify its cause.

## Known bugs / hard limitations

- **A comment line containing only `%%` can break parsing.** Comment stripping
  merges the lines that follow it, and the render fails with an error such as
  `Parse error on line 1 ... Expecting 'NEWLINE', 'SPACE', 'GRAPH'`. The error
  points at line 1, not at the bare comment, so it looks like a broken diagram
  declaration. Always put text after `%%` (for example `%% ---`) and check a file
  with:

  ```bash
  grep -nE '^\s*%%\s*$' file.md
  ```

  No output means no bare comment lines.

- **A subgraph can inherit the parent direction when an internal node connects
  outside it.** This is a documented mermaid limitation, not
  specific to ELK. We tried wrapping `switch + its device subgraph` in an
  outer `direction LR` block so the device group would render to the right
  of its switch — it never worked, in either `elk` or Dagre, because the
  switch always has an edge going somewhere outside the LR block (down to
  the next switch, etc.). Minimal repro: a 2-node subgraph with
  `direction LR` and one internal edge renders top-to-bottom, not
  left-to-right, as soon as one of those two nodes also has an edge to
  something outside the subgraph. **Don't rely on nested `direction`
  overrides in any diagram where cross-boundary edges are unavoidable** —
  which is essentially always, since the whole point of a subgraph is
  usually to group nodes that also connect to the outside.

- **Flattening subgraphs that are also edge endpoints breaks the diagram
  semantically**, not just cosmetically. If a subgraph ID is used directly as
  an edge target (e.g. `CORE <--> PVE` where `PVE` is a subgraph containing
  five hosts, meaning "one bulk connection to this whole group"), removing
  the `subgraph`/`end` wrapper doesn't just lose the visual box — it orphans
  every node that used to be inside it, because the edge was pointing at the
  *subgraph*, not at any individual node. Confirmed while testing whether
  `elk.mrtree` could work without subgraphs: PVE/SMS/TAC hosts became
  disconnected floating boxes once their parent subgraph was stripped out.

## Sibling ordering is not something you control directly

This was the single most counter-intuitive thing this session: **when
several subgraphs are siblings at the same rank (e.g. `SMS`, `PVE`, `TAC`,
`PBS` all hanging directly off `5678-SAIL-CORE`), their left-to-right order
is not alphabetical, and it's not simply source declaration order either.**

What actually decides it: ELK's layered algorithm runs a **crossing-minimization
heuristic** (barycenter/median sweeps) whose objective is minimizing total
edge crossings across the *entire* diagram — not just among those four
siblings. It seeds from an initial order that's loosely related to
declaration order, then repeatedly tries swapping neighboring nodes and keeps
whichever arrangement produced fewer crossings anywhere in the graph. Ties
resolve arbitrarily from a human's point of view.

Consequences, confirmed by direct experiment:

- **Reordering the source (declaration order or edge order) is not
  reliable.** We tried it twice on the same four siblings and got two
  different (both wrong) orders. It sometimes works on small isolated test
  graphs (2-3 nodes, no other edges competing) but stops working once the
  graph has enough competing structure elsewhere — which any real diagram
  does.
- **Changing a sibling's size/shape changes everyone's order**, because it
  changes the bounding box that feeds into the barycenter math for the whole
  layer. Moving `pbs01` out of its own subgraph (so it's a small bare node
  instead of a boxed group) didn't just move `pbs01` — it also swapped `SMS`
  and `TAC` relative to each other, even though neither of those nodes
  changed at all.
- **Invisible links (`A ~~~ B ~~~ C`) *do* reliably force order** — but they
  do it by chaining the nodes into a strict sequence, which ELK then also
  tends to render as a **stacked column, not a horizontal row**. Great for
  keeping leaf nodes *inside* one subgraph in a tidy vertical stack
  (`NOC01 ~~~ LAB ~~~ OFFICE`); actively harmful if what you wanted was a
  horizontal row of *sibling subgraphs* — it turns the row into a staircase.
- **Grouping a subset of siblings into a new parent subgraph is the one lever
  that reliably improved things here**, though indirectly: wrapping `SMS`,
  `PVE`, `TAC` together under a new `Proxmox Servers` subgraph (leaving
  `PBS` as a separate sibling) both fixed the visual clutter and produced a
  clean, predictable-looking row — not because we controlled the order
  directly, but because reducing the *number* of top-level siblings at that
  rank gave the crossing-minimization pass a simpler problem to solve.

When sibling order matters, simplify the grouping and render each candidate.
Add a wrapper only when the grouping makes sense to the reader. Exact placement
may require a different drawing tool; layout helpers should not distort the meaning.

## Two columns for long lists: a measured example

On September 25, 2026, the Program training subgraph in
[the orientation guide](flowchart/New-Hire-Orientation-and-Access-Guide-light.md)
was too tall. One invisible chain joined all eight courses. Invisible links still
constrain layout: hiding their strokes does not remove their effect on ranks and
spacing. Removing the chain entirely made the list one very wide row.

Two alternating chains produced four rows with two courses per row. Read across
the rows: 1/2, 3/4, 5/6, 7/8. These chains control presentation only; they do not
impose a completion sequence. Keep real prerequisite edges separate.

```mermaid
flowchart TB
    subgraph PROGRAM["Program training"]
        PROG_1["Course 1"]
        PROG_2["Course 2"]
        PROG_3["Course 3"]
        PROG_4["Course 4"]
        PROG_5["Course 5"]
        PROG_6["Course 6"]
        PROG_7["Course 7"]
        PROG_8["Course 8"]

        %% Layout only; courses may be completed in any order.
        PROG_1 layout_13@~~~ PROG_3 layout_35@~~~ PROG_5 layout_57@~~~ PROG_7
        PROG_2 layout_24@~~~ PROG_4 layout_46@~~~ PROG_6 layout_68@~~~ PROG_8
    end

    %% Actual prerequisite relationships remain visible.
    PROG_6 --> REQUIRED{"Courses 6, 7, and 8 complete?"}
    PROG_7 --> REQUIRED
    PROG_8 --> REQUIRED

    linkStyle default stroke:#64748b,stroke-width:2px;
    %% Hide the named layout edges even with a global stroke style.
    classDef layoutOnly opacity:0;
    class layout_13,layout_35,layout_57,layout_24,layout_46,layout_68 layoutOnly;
```

Measurements from the full orientation diagram rendered with `mmdc 12.0.0`:

| Program training layout    |    Width | Height |
| -------------------------- | -------: | -----: |
| One chain of eight courses |   314 px | 891 px |
| No layout chains           | 1,749 px | 147 px |
| Two chains of four courses |   485 px | 471 px |

Values are rounded SVG coordinate units (CSS pixels), not screenshot dimensions.
The measurements apply to that source and renderer, not necessarily this smaller
example. The two-column result reduced height by about 47%. Courses 6–8 retained
their original prerequisite edges. The last right-hand course shifted slightly
to accommodate routing, so this is a compact arrangement rather than a rigid grid.

Cross-boundary edges and other diagram changes can alter placement. Render again
after adding courses or prerequisites. Keep the named layout-edge class list in
sync with the chains, and check that no visible arrow suggests an invented order.
See [Mermaid's invisible-link and named-edge syntax](https://mermaid.js.org/syntax/flowchart.html).

### Keep layout helpers separate from real arrows

The two-column example uses two kinds of connections. The `layout_*` edges influence
placement; the visible edges describe actual prerequisites. Comment that distinction
in the source, and keep the helper IDs together in their class assignment.

A global `linkStyle default` can make a helper stroke visible in the tested renderer.
The `layoutOnly` class explicitly hides the named helper edges. After changing a
shared edge style, inspect the drawing for stray lines as well as missing arrows.
Adding a helper also changes numeric edge indexes, which is another reason to use
[named edge IDs](#named-edge-ids-and-styling-classes) for meaningful styles.

Before reusing the two-column pattern:

- Decide the reading order and distribute entries between chains accordingly.
- Preserve the real prerequisite arrows independently of those chains.
- Try realistic long labels; short placeholder labels can hide width problems.
- Recheck the full drawing after changing any external connection. The chains
  influence ranks but do not promise equal column widths or aligned rows.

## Labels, wrapping, and subgraph titles

A label is part of the layout: changing its text, font, or line breaks changes its
size and can move nearby nodes and arrows. Fix label content before adding spacing
workarounds.

| Symptom                                           | First adjustment                                            | Gotcha                                                                 |
| ------------------------------------------------- | ----------------------------------------------------------- | ---------------------------------------------------------------------- |
| A port label is too wide                          | Put endpoint and shared-link details on separate lines      | Extra lines increase height and can change routing                     |
| Deliberate lines wrap again                       | Set top-level `markdownAutoWrap` to `false` where supported | Long lines can make the entire diagram wider                           |
| Increasing `wrappingWidth` does not widen a label | Rewrite the label so related details share a line           | Wrapping width is not a minimum box width                              |
| A subgraph title crowds a node                    | Adjust `flowchart.subGraphTitleMargin`                      | Padding the title with blank HTML changes its dimensions unpredictably |
| Matching edge labels look unevenly placed         | Compare the two paths and endpoint sizes                    | Identical text does not create identical paths or midpoint positions   |

With HTML labels on, node text wraps at about 200px by default. In the full MLB
bracket, game lines such as `G2 · Sun 10/4 · @MIL · live` broke mid-line and made
each series box tall and narrow. Setting `"flowchart": { "wrappingWidth": 400 }`
kept each game on one row and cut the diagram's height by about 40%. This worked
for node labels; the table's "does not widen" row describes edge labels, whose
space is limited by the calculated edge. `"htmlLabels": true` is also what lets
`<b>` and `<br/>` in those labels render.

Markdown Strings support bold, emphasis, and explicit newlines without requiring
HTML line breaks. Disabling auto-wrapping is a presentation choice, not a prerequisite
for Markdown Strings. Keep `markdownAutoWrap` at the top level of the configuration;
flowchart-specific spacing settings belong under `flowchart`.

Prefer readable labels and built-in spacing controls before fixed-width HTML,
nonbreaking-space padding, or selectors aimed at generated SVG IDs. Use a short
label and move detailed explanations below the drawing when the text overwhelms it.
See [multiline labels](mermaid-reference.md#multiline-labels),
[label width examples](mermaid-reference.md#make-edge-label-boxes-wider), and
[Mermaid Markdown Strings](https://mermaid.js.org/syntax/flowchart.html#markdown-strings).

## Compare the actual target renderers

A good CLI export does not establish that an editor preview will look the same.
The recent reviews used both embedded Markdown previews and exported diagrams;
those viewers can differ in Mermaid version, layout support, CSS, and fonts.

Compare the exact same source in each required destination. If one looks wrong,
reduce the drawing to the affected labels, subgraph, and connections before
changing the complete design. Change one setting at a time so its effect is visible.

- Explicit colors may work in one theme but disappear against another background.
- Missing emoji or fallback fonts can change both glyph appearance and label width.
- HTML labels and custom CSS depend on the host's rendering and security settings.
- A viewer that lacks named-edge or layout support may require an older syntax
  alternative; verify that need before replacing a working pattern everywhere.

Record the viewer, Mermaid version when available, theme, and font assumptions.
Inspect the final drawing at its normal reading size as well as zoomed in. Keep
version-specific workarounds labeled with the observed result and its limits.

## Record what a diagram review actually verified

Use separate checks for separate claims:

1. **Source accuracy:** compare nodes and arrows with the real workflow or code.
   In the Bash framework diagram, the installed loader sources aliases before
   initialization; the development loader sources its aliases afterward. Explicit
   edges from the loader identify which script performs the loading.
1. **Parser and renderer:** render the exact edited source with `mmdc`, retaining
   the version and output. A valid theme JSON object alone does not validate Mermaid.
1. **Measured layout:** inspect SVG cluster rectangles and node transforms to
   compare dimensions and row placement. Do not assume generated IDs have a stable
   prefix across renderer versions.
1. **Visual review:** open the output in the intended viewer and inspect labels,
   arrowheads, containment, contrast, and clipping. Rendering and coordinate checks
   do not by themselves constitute visual inspection.

Keep trial sources and outputs in a temporary directory. Save the source revision,
CLI version, browser configuration, theme, and fonts when reproducing a layout
matters. Re-render after the last edit, not just an earlier candidate. If browser
startup fails or times out, report rendering as unverified instead of calling a
static syntax check a successful render.

For a standalone candidate source, record and render it like this:

```bash
review_dir=$(mktemp -d /tmp/mermaid-review.XXXXXX)
cp candidate.mmd "$review_dir/source.mmd"
mmdc --version > "$review_dir/cli-version.txt"
mmdc -i "$review_dir/source.mmd" -o "$review_dir/review.svg" -b '#0b1120'
printf 'Review files: %s\n' "$review_dir"
```

Add `-p /path/to/puppeteer-config.json` if using a reviewed browser configuration;
see [browser troubleshooting](mermaid-install.md#chromium-fails-to-start).

## Subgraph structural pitfalls

- **A misplaced `end` silently nests a sibling as a child instead.** This bit
  us directly: `SITE_B` was meant to be a sibling of `SITE_A` inside
  `NETWORK`, but `SITE_A`'s `end` was accidentally placed *after* `SITE_B`'s
  block instead of before it — so `SITE_B` rendered as a child of `SITE_A`
  (squeezed inside its box) instead of sitting below it. The fix is just
  moving the `end`, but the bug is invisible by reading indentation alone if
  the indentation itself is inconsistent (which hand-edited `.md` files tend
  to be) — count `subgraph`/`end` pairs explicitly rather than trusting
  visual indent.
- **Stray invisible links left over after restructuring cause bizarre
  cross-subgraph rendering artifacts.** When `NOC01` was promoted out of the
  `Access switches` subgraph into its own `NOC` subgraph, an old
  `NOC01 ~~~ LAB ~~~ OFFICE` line was left behind inside `Access switches`,
  still referencing `NOC01`. Result: the `NOC` subgraph's box collapsed to a
  near-zero-size sliver with its title floating behind an unrelated node, and
  `NOC01` itself rendered pulled back into the `Access switches` box despite
  no longer being declared there. Whenever a node moves to a different
  subgraph, audit every `~~~` chain that used to reference it.
- Node/subgraph **IDs can start with a digit and contain hyphens** (e.g.
  `6263-ACCESS`, `5678-CORE`) without breaking parsing in this mermaid-cli
  version — tested directly. Not guaranteed by the formal grammar, but works
  in practice here.
- A **subgraph ID can be used directly as an edge endpoint** (`CORE <--> PVE`
  where `PVE` is a subgraph) to draw one bulk connection representing "this
  switch connects to all of these hosts," instead of drawing (and having to
  label) an edge to every individual host inside it. Very useful when the
  underlying links are bonded NICs or otherwise don't have one meaningful
  port label per host.

## Bulk-renaming IDs safely

A long session of "rename this ID for consistency" requests turned up a sharp
edge: **a naive find-and-replace on an ID string can also match inside label
text**, corrupting what's displayed even though the graph structure stays
correct.

Two ways this bit us:

- Renaming the bare node ID `BMS` → `5678BMS` with a plain regex also matched
  the `BMS` inside that same node's own label text
  `` `**5678-SAIL-BMS**` ``, producing the corrupted
  `` `**5678-SAIL-5678BMS**` ``.
- Renaming `NOC`/`PVE`/`SMS`/`TAC`/`VMS` → their site-prefixed forms also
  matched those words inside *subgraph title* text like `` `**NOC**` `` or
  `` `**PVE hosts**` ``, silently turning them into
  `` `**6263NOC**` `` / `` `**5678PVE hosts**` ``.

The fix that worked reliably: a regex with a negative lookbehind/lookahead
that excludes matches touching a hyphen or another word character —
`(?<![\w-])TOKEN(?!\w)`. Device labels in this project are always written as
`SAIL-<site>-<name>`, so the token is *always* hyphen-preceded inside a label
and the lookbehind protects it. **Bare subgraph titles are not
hyphen-prefixed** (`NOC`, `PVE hosts`, `VMS hosts`), so they are *not*
protected by that pattern and can still get silently rewritten — the
lookbehind only stops the hyphenated-label case, not this one.

Practical workflow that caught both cases before they shipped:

1. Do the rename with a script (`python3 -c '...'` or similar), not manual
   `Edit` calls — repeating a rename by hand across 8+ scattered edge
   references is exactly where a mistake gets introduced.
1. **Grep afterward for the corrupted shape**, not just the desired shape —
   e.g. after renaming `NOC`, grep for `**[0-9]` or `SAILNETWORK` inside
   any bold label/title text to catch a token that leaked into a place it
   shouldn't have. A grep that only confirms the *new* ID exists tells you
   nothing about whether it also broke a label three lines away.
1. Re-render and visually compare against the previous render before calling
   it done — a corrupted title is very easy to miss by only reading the
   source diff.

Separately (and much simpler): node and subgraph **IDs can start with a digit
and contain hyphens or run together with no separator at all**
(`6263-ACCESS`, `5678PBS01`, `4500RTC`) without breaking parsing, confirmed
directly for both node IDs and subgraph IDs, including when used as an edge
endpoint. Not guaranteed by mermaid's formal grammar, but works in practice
in this mermaid-cli version.

## The `%%{init}%%` directive parser is fragile

Trying to bump one subgraph's title to a larger font size turned into the
most misleading debugging session of this project, because the failure was
**silent** — no error, and the diagram rendered *successfully* using
defaults, so it looked like the feature might just not exist rather than
like something was broken.

What actually happened, in order:

1. First attempt: `"themeCSS": "g[id$=\"-SAILNETWORK\"] > .cluster-label { font-size: 28px; }"`
   in the init directive. Visually, the target title *did* look bigger in
   the rendered PNG — so it was reported as confirmed working.
1. **That was a false positive.** Mermaid gives outer/top-level cluster
   titles a bigger default font than deeply-nested ones *regardless of any
   custom CSS* — confirmed by rendering the exact same diagram with the
   `themeCSS` key removed entirely and seeing the identical size difference.
   The visual "it worked" signal was actually just nesting-depth-based
   default sizing, not the custom rule.
1. The real proof only came from grepping the rendered **SVG's own `<style>`
   block** for the literal rule text. It was completely absent — the
   `themeCSS` value had never made it into the output at all, in `mmdc` or
   anywhere else.
1. Root cause, isolated by bisecting the CSS string down to individual
   characters: **the `>` child-combinator character inside the `themeCSS`
   string silently breaks the `%%{init: {...}}%%` directive parser**, and
   the entire key is dropped with no warning. A descendant combinator
   (plain space) in the exact same position works fine. Escaped double
   quotes inside the value (from the attribute selector) were *not* the
   problem in isolation — only `>` was.

**Lesson: never trust "it looks different" as confirmation that a `themeCSS`
(or likely any init-directive) change took effect.** Grep the rendered SVG
for the literal rule/value you injected. If it's not there verbatim, the
directive was silently dropped — check the value for punctuation the
directive parser might be choking on, starting with `>`.

The fix that worked and was reverified this way — apply a class to the one
subgraph you want to target, then select through the class with a
descendant (space) combinator instead of an ID-attribute selector with `>`:

```
%%{init: {"themeCSS": ".titlebig .cluster-label { font-size: 28px; }"}}%%
...
class SAILNETWORK titlebig
```

This scales cleanly to a whole set of title-size tiers: stack multiple rules
in the same `themeCSS` string (each still a plain space-combinator selector,
no `>`), then apply each class to as many subgraph IDs as needed via a
single comma-separated `class` line. Used in this project for a 3-tier
title hierarchy:

```
"themeCSS": ".titlebig .cluster-label { font-size: 28px; } .titlemed .cluster-label { font-size: 22px; } .titlesm .cluster-label { font-size: 16px; }"
...
class SAILNETWORK titlebig
class SITE_6263,SITE_5678 titlemed
class SITE_4500,SITE_5400,SITE_CJSIL titlesm
```

Each addition was verified the same way — grep the rendered SVG's `<style>`
block for the exact rule text (`.titlemed .cluster-label{font-size:22px;}`,
etc.) before trusting the PNG.

Observed in the renderer used for that investigation; recheck these limits in
other versions:

- `classDef` + `font-size:...` has **no effect on subgraph title text** —
  only on node text in that test. The workaround that reached
  `.cluster-label` was `themeCSS`.
- Markdown heading syntax (`# Text`) inside a markdown-string label is
  **not** parsed as a heading — mermaid's label markdown support is limited
  to bold/italic/line-breaks, so `#` just renders as a literal character.
- VS Code's **native** Markdown preview (rendering a fenced ```` ```mermaid ````
  block inside a `.md` file) handled `elk` layout and a correctly-written
  `themeCSS` rule fine. A separate third-party "Mermaid Preview" extension,
  fed the identical code via a standalone `.mmd` file, rendered noticeably
  less neatly — renderer fidelity varies a lot between tools, so prefer
  `mmdc` or mermaid.live for verifying a change actually works before
  concluding a *feature* is broken rather than just that *viewer* is behind.

## Useful syntax patterns

**Bold / multi-line node labels** via backtick-delimited Markdown Strings.
The examples used disabled auto-wrapping and SVG text labels as rendering choices;
these settings are not requirements for Markdown Strings. See
[labels and wrapping](#labels-wrapping-and-subgraph-titles).

```
CORE["`**6263-SAIL-CORE**
C9200L-24`"]
```

**Multi-line edge labels** (keeps long "port ↔ port" labels narrow instead of
one long horizontal string):

```
CORE <-->|"`Gig 1/0/1
↔
Gig 1/0/48`"| NOC01
```

**Invisible layout-only links** (`~~~`) — no visual line, no semantic
network connection, purely a hint to keep a sequence of nodes stacked in
order:

```
NOC01 ~~~ LAB ~~~ OFFICE
```

**Blank-titled subgraph** used purely as a layout/grouping container without
adding a redundant label:

```
subgraph HOSTS5678[" "]
    ...
end
```

## Edges, indexes, and document line numbers

An **edge** is a connection between two nodes or groups. An **edge index** is
its position in the diagram's connection order, starting at **0**. A document
line number is simply its location in the Markdown file. These are different
numbers.

Count connections in source order within **one Mermaid code block**. The
overview, VPN view, and detailed topology each restart at index 0. Subgraphs
do not restart the count.

- `<-->` is one bidirectional edge, not two edges.
- `<-.->` is also one edge, with a dashed line.
- Invisible `~~~` layout links count too.
- `A ~~~ B ~~~ C` creates two edges on one source line.
- A label spanning three lines still belongs to one edge. The `↔` character
  inside a quoted port label is text, not another edge.
- Node declarations, comments, blank lines, and subgraph declarations do not
  add edges.

This small example shows the count:

```mermaid
flowchart TB
    %% Edge 0: invisible layout connection.
    A ~~~ B
    %% Edges 1 and 2: two connections on one line.
    B ~~~ C ~~~ D
    %% Edge 3: one connection with two arrowheads.
    A <-->|"Data"| D
    linkStyle 3 stroke:#c62828,stroke-width:4px
```

In the r1.1.2 snapshot discussed during this session, line 233 defined
`6263RTR <--> 6263RTR_WAN` with its ciphertext label. It was the **19th edge**
in the detailed diagram, so its index was **18**. The earlier count was:

| Edge indexes | Connections                                                                                     |
| ------------ | ----------------------------------------------------------------------------------------------- |
| 0            | Invisible LAB–OFFICE link                                                                       |
| 1–3          | Three invisible links chaining four NOC PVE hosts                                               |
| 4–5          | NOC switch to PVE and PBS groups                                                                |
| 6–7          | Two invisible links chaining three VMS hosts                                                    |
| 8–15         | CORE–LAB-RACK, LAB-RACK–VMS, CORE–NOC, CORE–LAB, CORE–OFFICE, CORE–MS, MS–BRIDGE, BRIDGE–AVNSIL |
| 16–17        | CORE–ISR data and management connections                                                        |
| 18           | ISR–WAN ciphertext connection                                                                   |

The old `linkStyle 18,53,54,55` selected four edges by position. Inserting or
removing earlier connections, including invisible ones, can shift those
positions. Numbering every edge in comments would require maintaining the
comments too. Prefer named IDs for styled edges in new edits.

## Named edge IDs and styling classes

An **edge ID** gives a connection a stable name. A **class definition** describes
a reusable appearance, and a **class assignment** applies it to selected IDs.
These are separate from device labels and interface numbers.

### Name the connection, define the style, apply the style

The `@` assigns an **ID to an edge**. It does not apply a class. There are three
parts:

```mermaid
flowchart LR
    %% 1. Create the connection and name it ov_isr_dren.
    ISR ov_isr_dren@<--> DREN

    %% 2. Define a reusable style named encryptedPath.
    classDef encryptedPath stroke:#c62828,stroke-width:4px

    %% 3. Apply that style to the named connection.
    class ov_isr_dren encryptedPath
```

Think of it as:

- **`ov_isr_dren@`** — "This connection's name is `ov_isr_dren`."
- **`classDef encryptedPath ...`** — "This style means thick and red."
- **`class ov_isr_dren encryptedPath`** — "Give this connection that style."

You do not need to define the style first. Placing the definitions and
assignments at the bottom works, as the architecture document does. The
`class` statement selects which items receive the style; there is no separate
declaration of which items the class is allowed to apply to.

### Example with device and interface labels

```mermaid
flowchart LR
    ISR["Cisco ISR4321"]
    WAN["ISR WAN"]
    ISR isr_wan@<-->|"Gig 0/0/0 / ciphertext"| WAN

    %% IPsec-protected traffic: thick red 4px lines.
    classDef encryptedPath stroke:#c62828,stroke-width:4px
    class isr_wan encryptedPath
```

Read the syntax as follows:

| Part                          | Meaning                                                   |
| ----------------------------- | --------------------------------------------------------- |
| `ISR`, `WAN`                  | Node IDs used to connect the devices                      |
| `isr_wan@`                    | Names this edge `isr_wan`; `@` introduces the edge syntax |
| `<-->`                        | One connection with arrowheads at both ends               |
| `"Gig 0/0/0 / ciphertext"`    | Visible edge label                                        |
| `classDef encryptedPath ...`  | Defines the style; does not apply it by itself            |
| `class isr_wan encryptedPath` | Applies the style to the named edge                       |

With names, adding or reordering other edges does not retarget the styling.
Names do **not** lock the diagram's visual layout. Keep IDs unique within each
diagram and update class assignments if an ID is renamed or removed. After editing,
check that every assigned edge ID still exists and every referenced class is defined.
An ID without a class assignment gives the connection a name but no special appearance.

Only edges that need an explicit reference need names. In r1.1.3, all nine
red-styled edges were named; ordinary and invisible connections stayed as they
were. Prefixes such as `ov_`, `vpn_`, and `detail_` make references easier to
recognize across views. For example, `detail_isr_wan` replaced index 18.

Classes work for nodes as well as edges:

```text
%% Servers: pale blue fill, blue-gray 1px border, near-black text.
classDef host fill:#eef4ff,stroke:#496a9f,stroke-width:1px,color:#111
class HOST01,HOST02 host

%% Logical IPsec tunnel: red dashed 2.5px line.
classDef ipsecTunnel stroke:#c62828,stroke-width:2.5px,stroke-dasharray:6 4
class vpn_ipsec_tunnel ipsecTunnel
```

- `fill`: node interior color.
- `stroke`: node border or edge line color.
- `stroke-width`: border or line thickness.
- `color`: text color, distinct from line color.
- `stroke-dasharray:6 4`: repeating dash and gap lengths.
- `%%`: a source comment, hidden from the rendered diagram. Put a plain-language
  styling explanation above each `classDef`.

Define and assign the needed classes inside each Mermaid block; the blocks are
separate diagrams. Keep style definitions near the bottom for easy reference.

All three r1.1.3 diagrams rendered with named IDs in the installed CLI. A
different editor preview may use a different Mermaid version, so verify that
viewer too. Official reference:
[Mermaid edge IDs and classes](https://mermaid.js.org/syntax/flowchart.html#attaching-an-id-to-edges).

## DREN shapes and crooked arrowheads

The overview originally used a pill-shaped DREN node: `DREN(["DREN"])`.
The upper arrow was straight, while the lower arrow attached crookedly.
Inspecting the original SVG showed a tiny diagonal segment near the bottom
attachment, with roughly a half-pixel horizontal offset in its routing points.
The arrowhead followed that segment's direction. The upper link approached
vertically, so its arrowhead did not have the same tilt.

Changing DREN to a rectangle produced a clean attachment. The final choice was
a circle with a cloud symbol, which also rendered cleanly in the overview and
VPN view:

```text
DREN(("`**DREN**
Organizational boundary / IP underlay
☁`"))
```

This was an observed shape/attachment issue, not a topology error. It does not
mean every pill shape is broken or that circles always fix routing. Longer text
enlarges the circle, and the cloud glyph's appearance depends on the rendering
font. Inspect the actual result after changing a shape or label.

## Keeping multiple architecture views consistent

The three views answer different questions:

| View              | Purpose                                                               |
| ----------------- | --------------------------------------------------------------------- |
| Overview          | Buildings, backbone devices, and the path to CJSIL                    |
| VPN logical view  | Connectivity plus the separate IPsec and L2TPv3 endpoint pairs        |
| Detailed topology | Individual devices, host groups, WAN representations, and port labels |

Use the same encryption convention across all three views: thick red solid
edges along ISR4321 → DREN → PA-440. In the detailed view, include the WAN
interface representations so the red path reaches the terminating appliances.
Keep the PA-440–C8300 local connection neutral. These choices reflect this
document's design; they are not universal network-diagram color rules.

Show the red dashed IPsec relationship and neutral dashed L2TPv3 relationship
in the VPN view. The logical lines describe endpoint pairs, not extra cables
or paths bypassing DREN. The overview and detailed view can share the encryption
boundary without duplicating those overlays. VLAN31 remains local management.

Keep the legend short, but explain what would otherwise be ambiguous:

- Red means IPsec-protected traffic in this project, not an alarm. Color is a
  diagram convention, not evidence that a tunnel is operational.
- A line to a host-group box summarizes host attachments. It does not specify
  one cable, bonding, or link count.
- WAN nodes represent interfaces, not additional appliances.
- Use `Gig 1/0/21` and `Ten 1/1/1` consistently in diagram labels to match this
  project's CDP output. Normalize abbreviation and spacing without changing port
  numbers or actual configuration examples. Interface names alone do not prove
  negotiated speed.

## Styling conventions used in this project

New diagrams use the class names from the
[naming conventions](mermaid-best-practices.md#naming). The CDP-derived diagrams in
`architecture/` predate those conventions and still use older names; see
[older class names](mermaid-best-practices.md#older-class-names) when editing them.
Their palette, expressed with the current names:

```
classDef nodeNetwork fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#111;
classDef nodeServer fill:#eef4ff,stroke:#496a9f,stroke-width:1px,color:#111;
classDef statePending stroke-dasharray:6 4;
classDef edgeEncrypted stroke:#c62828,stroke-width:4px;
classDef edgeIpsecTunnel stroke:#c62828,stroke-width:2.5px,stroke-dasharray:6 4;
```

- `nodeNetwork` (green): switches, network devices, and WAN representations. The
  older `confirmed` name implied that each device had been verified; the role
  name does not, so show verification separately if it matters.
- `nodeServer` (blue): servers and hosts, visually distinct from network devices.
- `statePending` (dashed border): planned or TBD items, combined with a role class.
  The older `pending` class also set an amber fill and text color; the status class
  now changes only the border pattern. Not currently applied in r1.1.3.
- `edgeEncrypted` (red, 4px): IPsec-protected traffic connections in all views.
- `edgeIpsecTunnel` (red, dashed, 2.5px): logical IPsec relationship in the VPN view.

Keep device role and verification status in separate classes when both need to
be shown.

## Verifying edge styling

A successful render proves the syntax was accepted; it does not prove that the
intended connections received the style.

1. Render each affected diagram with the installed CLI. When editing a Markdown
   document containing three Mermaid blocks, expect three output diagrams.
1. Inspect the image for line placement, labels, arrowheads, and node containment.
1. Inspect SVG edge paths to confirm which edges received the style. In the
   r1.1.3 exports, named IDs appeared as `data-id="detail_isr_wan"`, with styles
   such as `stroke:#c62828;stroke-width:4px`.
1. Check the dashed tunnel separately for `stroke-dasharray:6 4`, and check both
   arrowhead markers for the matching red color. Confirm unrelated edges stay
   neutral.

During the edge-ID migration, the CLI resolved class assignments into inline
SVG styles. Looking only for `encryptedPath` in a path's SVG `class` attribute
found nothing even though the correct styling was present. Inspect the edge ID
and resolved styles instead of assuming the source class name survives in SVG.

The r1.1.3 check found two red solid edges in the overview, two red solid edges
plus one red dashed edge in the VPN view, and four red solid edges in the detailed
view. No numeric `linkStyle` statements were needed afterward.

## Exporting to PNG: backgrounds and resolution

Treat background, theme, and explicit styles as separate controls:

| Control                    | What it changes                | What to inspect                                                                 |
| -------------------------- | ------------------------------ | ------------------------------------------------------------------------------- |
| `-b` / `--backgroundColor` | Export canvas                  | Transparent output can be unreadable against a different destination background |
| `-t` / `--theme`           | Theme-driven colors            | A dark canvas alone does not give nodes and titles a dark theme                 |
| `classDef` colors          | Explicit node and edge styling | Hard-coded fills remain hard-coded when the theme changes                       |
| `-s` / `--scale`           | PNG pixel density              | Sharper output does not fix overlaps or tiny text in an oversized diagram       |

In the recorded architecture exports, `-t dark` changed the cluster backgrounds
and titles, while the pale green and blue `classDef` node fills stayed unchanged.
Those fills remained readable with their explicit dark text. When designing a
palette, check fill and text together, then check borders, arrows, edge labels,
and subgraph titles. A readable node palette alone is insufficient.

### Make a diagram readable on a dark page

A transparent export or a GitHub dark-mode page shows the page color wherever the
diagram leaves the canvas unpainted. In the MLB bracket diagrams:

- The `background` theme variable alone did not reliably paint the canvas.
- Gray edges (`lineColor` `#696969`) nearly disappeared against a dark page.
- Subgraph titles use dark text, so an unfilled container hid its own title.

The fix was a borderless white wrapper subgraph around all content
(`SG_BRACKET`, class `groupWrapper` with `fill:white,stroke:none`, label `" "` so
no title shows), plus white fills on every container class (`groupStage`,
`groupLeague`, `groupLegend`). Node colors come from `classDef` lines with named
CSS colors, not from `themeVariables`.

To check contrast, export with `-b transparent` and composite the PNG over a dark
color instead of judging it on a white image viewer background, for example with
ImageMagick:

```bash
magick out.png -background '#0d1117' -flatten out-on-dark.png   # ImageMagick 6: convert
```

### Resolution

The historical scale comparison took a 784×1532 PNG to 2352×4596 with `-s 3`.
Both light and dark exports had those same dimensions. That is a measurement of
one drawing, not a promise about other sources or browser versions. Use scale
2 or 3 as a starting point, and `-s 4` for print-quality PNGs; inspect the image at its intended display size.
Viewport width and height can affect layout; they are not substitutes for pixel
scale. Use SVG when the destination supports vector images.

For repeatable export commands, use the
[PNG settings](mermaid-reference.md#control-png-resolution-and-background) and
[dark appearance](mermaid-reference.md#match-a-github-or-vs-code-dark-appearance)
sections of the reference. The [Mermaid CLI documentation](https://github.com/mermaid-js/mermaid-cli)
describes Markdown conversion and theme options.

### Avoid reviewing the wrong output

Markdown input can generate several numbered images. In earlier testing, some
outputs also appeared somewhere other than the assumed directory. Check the
actual files produced, and use a fresh output directory or distinct basename for
each comparison. A stale image can make an ineffective source change look successful.

Render the current embedded Mermaid block or regenerate its standalone copy first.
Compare exports from the same source and settings; changing theme, browser, and
layout simultaneously makes the cause of a visual difference hard to identify.

### Distinguish source errors from rendering failures

A parser error should prompt a source check at the reported location, including
unbalanced `subgraph`/`end` pairs. An internal layout exception calls for a minimal
reproduction and comparison with another supported engine; a JavaScript `TypeError`
alone does not prove that the source is correct or that changing it cannot help.
A browser launch failure provides no evidence about diagram layout. Use the
[browser troubleshooting guide](mermaid-install.md#chromium-fails-to-start) for that case.

## Final drawing review

Before accepting a formatting change:

- Confirm that visible arrows still express the intended relationships.
- Check helper edges remain invisible and styled edges retain their assignments.
- Read every label for wrapping, clipping, and accidental changes to displayed text.
- Check subgraph containment, title spacing, and both ends of bidirectional arrows.
- Inspect the chosen palette against each required background.
- Review the final source in the intended viewer, then record what was actually verified.
