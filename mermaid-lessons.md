# Mermaid lessons

Notes accumulated while building `architecture.mmd`, `a01.md`, and related
diagrams in this directory. Written for future-me (or future-Claude) working
on Mermaid flowcharts with nested subgraphs in this project.

## Contents

- [Layout engines: ELK vs. the default (Dagre)](#layout-engines-elk-vs-the-default-dagre)
- [ELK algorithm variants](#elk-algorithm-variants)
- [Known bugs / hard limitations](#known-bugs--hard-limitations)
- [Sibling ordering is not something you control directly](#sibling-ordering-is-not-something-you-control-directly)
- [Subgraph structural pitfalls](#subgraph-structural-pitfalls)
- [Bulk-renaming IDs safely](#bulk-renaming-ids-safely)
- [The `%%{init}%%` directive parser is fragile](#the-init-directive-parser-is-fragile)
- [Useful syntax patterns](#useful-syntax-patterns)
- [Styling conventions used in this project](#styling-conventions-used-in-this-project)
- [`mmdc` (mermaid-cli) notes](#mmdc-mermaid-cli-notes)
- [Exporting to PNG: backgrounds and resolution](#exporting-to-png-backgrounds-and-resolution)

## Layout engines: ELK vs. the default (Dagre)

Set via the init directive at the top of the file:

```
%%{init: {"layout": "elk", ...}}%%
```

- Omitting `"layout"` (or setting it to anything mermaid doesn't recognize)
  falls back to **Dagre**, mermaid's original layout engine.
- `"layout": "elk"` switches to the **Eclipse Layout Kernel** (`elk.layered`
  under the hood), which generally produces tighter, more orthogonal layouts
  for graphs with nested subgraphs — this is why every diagram in this
  directory uses it.
- **Dagre can silently misplace nodes outside their own subgraph's box** when
  a subgraph has several edges arriving from outside it. We hit this
  directly: `6263-SAIL-OFFICE` was declared inside `subgraph ACCESS`, but
  under Dagre it rendered visually *outside* the Access-switches box, with
  its connecting edge from `CORE` appearing to dangle into nowhere. Switching
  back to `"layout": "elk"` fixed it immediately — every node rendered fully
  contained in its subgraph again. If a subgraph's box looks like it isn't
  actually enclosing all its members, check whether `elk` got dropped from
  the init line before doing anything else.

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

Lesson: this class of error (a JS stack trace through the layout engine's own
internals, not a mermaid `Parser.parseError`) means a renderer bug, not a
syntax mistake in the diagram. Don't waste time debugging the `.mmd` source
when you see this shape of error — switch layouts instead.

## Known bugs / hard limitations

- **Subgraph `direction` is ignored the moment any edge crosses that
  subgraph's boundary.** This is a documented mermaid limitation, not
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

Bottom line: if exact left-to-right order among same-rank siblings actually
matters, don't fight ELK's heuristic with source reordering or invisible
links between subgraphs — restructure the grouping (add/remove a wrapper
subgraph) instead, and re-render to check, since the outcome isn't
predictable from reading the source.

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

Also confirmed while chasing this:

- `classDef` + `font-size:...` has **no effect on subgraph title text** —
  only on node text. `themeCSS` is the only lever that reaches
  `.cluster-label`.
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

**Bold / multi-line node labels** via backtick-delimited markdown strings
(requires `"markdownAutoWrap": false, "htmlLabels": false` in the init
flowchart config to avoid unwanted wrapping/rendering quirks):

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

## Styling conventions used in this project

Carried over from `Architecture-L2TPv3.mmd` and reused for the CDP-derived
diagrams:

```
classDef confirmed fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#111
classDef host      fill:#eef4ff,stroke:#496a9f,stroke-width:1px,color:#111
classDef pending   fill:#fff8e1,stroke:#ef6c00,stroke-width:2px,stroke-dasharray:6 4,color:#111
```

- `confirmed` (green): switches / links actually observed via CDP.
- `host` (blue): servers/hosts, visually distinct from network switches.
- `pending` (amber, dashed): planned/TBD items — not currently used in the
  CDP-derived diagrams since everything in them is an observed link, but
  established convention if speculative devices get added later.

Name the classDef by *status/role*, not by node type (`confirmed`/`pending`
rather than `switch`) — it reads correctly even when applied to a mix of
switches and hosts.

## `mmdc` (mermaid-cli) notes

- `mmdc -i file.mmd -o out.png -b white` — `-b white` avoids a transparent
  background, which is easier to read when eyeballing renders.
- `mmdc` also accepts a `.md` file directly and extracts fenced `mermaid`
  code blocks from it. When given markdown input, it renames
  the output: `-o out.png` actually produces `out-1.png` (index suffix, one
  per chart found), and in testing it sometimes wrote to the current working
  directory rather than the directory implied by `-o`'s path — always check
  where the file actually landed rather than assuming.
- A `Parser.parseError` with a line/column number means a real syntax
  mistake in the `.mmd`/`.md` source (e.g. unbalanced `subgraph`/`end`) —
  fix the source. A raw JS `TypeError` stack trace through the layout
  engine's internals (as with `elk.mrtree`) means a renderer bug — changing
  the `.mmd` source won't help; change the layout engine instead.

## Exporting to PNG: backgrounds and resolution

`mmdc` has two separate flags that both matter here — `-b`/`--backgroundColor`
sets the page background only, while `-t`/`--theme` switches mermaid's whole
color theme (node fills, subgraph/cluster backgrounds, text color, etc. that
are driven by theme variables). Using only `-b` on a dark color without also
switching the theme leaves cluster boxes and default text rendered in their
light-theme colors on top of a dark page, which reads poorly.

```bash
# light background (default theme)
mmdc -i architecture-sail.md -o architecture-light.png -b white -t default

# dark background (dark theme)
mmdc -i architecture-sail.md -o architecture-dark.png -b "#1e1e1e" -t dark
```

Add `-s` (see [Higher resolution](#higher-resolution) below) to either
command for a high-quality export — the two flag groups combine cleanly,
verified directly (both light and dark HQ exports of this project's diagram
came out at the identical 2352×4596 for `-s 3`):

```bash
mmdc -i architecture-sail.md -o architecture-light-hq.png -b white -t default -s 3
mmdc -i architecture-sail.md -o architecture-dark-hq.png -b "#1e1e1e" -t dark -s 3
```

Verified directly against this project's diagram (grep the output, don't
just eyeball it — see the directive-parser lesson above for why):

- `-t dark` correctly switches subgraph/cluster boxes and their titles to
  dark-theme colors (dark fill, light text) — this part is theme-variable
  driven and adapts automatically.
- **Nodes styled with an explicit `classDef` (the `confirmed`/`host`
  fills used throughout this project) keep their exact hard-coded colors
  under `-t dark`**, because `classDef fill:#e8f5e9,...` is a literal color,
  not a theme variable — it does not get swapped by `-t`. In this project
  that turned out fine: the pale green/blue node fills stay legible and
  high-contrast against a dark page background rather than looking broken,
  but a diagram relying on theme-driven node colors (no `classDef`) would
  look different under `-t dark` than under the default theme.
- `-b` accepts any CSS color string or the literal word `transparent`
  (e.g. `-b transparent` for an export meant to sit on an arbitrary page
  background) — it is not limited to a fixed palette.
- Markdown (`.md`) input works the same way for both — `mmdc` extracts the
  fenced `mermaid` block first, then applies `-t`/`-b` to that render, same
  as feeding it a raw `.mmd` file.

### Higher resolution

`mmdc` auto-fits the canvas to the diagram's actual content regardless of
the `-w`/`-H` defaults (800×600) — every render in this project has come out
far taller than 600px without either flag being set, so **`-w`/`-H` are not
the lever for image quality here**, only for capping/forcing a specific
canvas size.

The actual lever is `-s`/`--scale` (Puppeteer's device-scale-factor,
default `1`) — it multiplies the output pixel dimensions directly, with no
change to layout or aspect ratio. Verified directly: `-s 3` against this
project's diagram took a 784×1532 PNG to exactly 2352×4596 (3×) — same
content, sharper raster.

```bash
mmdc -i architecture-sail.md -o architecture-hq.png -b white -s 3
```

`-s 3` or `-s 4` is a reasonable default for anything meant to be zoomed
into or printed; going much higher mainly costs file size (a 3x scale here
was already ~450KB vs ~107KB at 1x) for diminishing visual benefit on a
diagram this size.

For genuinely lossless quality regardless of zoom level, export **SVG**
instead of PNG (`-o architecture.svg`, or `-e svg`) — it's vector, so it
scales without ever pixelating, at the cost of not being a universally
paste-able raster image the way PNG is.
