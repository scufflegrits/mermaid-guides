---
name: mermaid-diagram
description: Create or edit a Mermaid diagram in this repository by the Mermaid standard (mermaid-standard-r2.5.1.md) - pick the template for the diagram type, write it, lint it, render it on white and dark, and report what was verified; or, in lint-only mode, lint it and hand the visual check to the user. Use whenever a task adds, changes, or reviews a ```mermaid block or .mmd file (flowchart, state, class, ER, sequence, or another type), or asks for a diagram of a topology, workflow, lifecycle, schema, or exchange.
---

# Mermaid diagram

Diagrams in this repository follow `mermaid-standard-r2.5.1.md` (the
standard). Paths below are relative to the repository root.

## 0. Choose the mode

- **Full** (the default): every step below.
- **Lint only:** steps 1 to 4, 6, and the lint-only report in step 7; skip
  step 5. Use it when the user asks (for example "lint only", "don't render",
  "skip the render", "I'll check it myself", or to save tokens), or when no
  renderer can run here: no Playwright and no browser you can drive. Say which
  at the start. Do not run the render check, open `render-check.html`, or read
  `tools/README.md`; the standard, one template, and the linter are
  all you need.

In lint-only mode nothing shows you the drawing, so stay close to the template:
keep its engine, card, and front matter, keep labels short, and take an
engine exception only where a rule requires it (MMD-LAYOUT-13, 14).

Watch edges into a titled group: a lint cannot see where they cross. An edge
written from a node outside a titled group to a node inside it can run through
the group's title (MMD-LAYOUT-09). `python3 tools/diag/title_entries.py FILE`
lists those edges; it reads source only. For each one, either write it from
inside the group outward (MMD-LAYOUT-07), if the arrow still says what is true
(Mermaid has no one-way `<--`), or leave the group untitled and name it in the
legend (MMD-LAYOUT-09). Otherwise name each such edge in the report's title
check. In the lint-only trial of 2026-12-06, a pipeline that linted clean ran
two edges through its group title; the untitled group drew clean
(`eval/tests/variants/30b`, `30c`).

## 1. Load the standard and one template

1. Read `mermaid-standard-r2.5.1.md`. Its rules have IDs
   (`MMD-LAYOUT-01`); cite them when you explain a choice or a failure.

1. Decide the diagram type from what the reader needs:

   | The reader needs | Type | Template |
   | -- | -- | -- |
   | Topology, architecture, workflow, pipeline | `flowchart` | `templates/flowchart.md` |
   | A lifecycle or modes and what moves between them | `stateDiagram-v2` | `templates/state.md` |
   | A data model or type hierarchy | `classDiagram` | `templates/class.md` |
   | A database schema or inventory | `erDiagram` | `templates/er.md` |
   | Messages between parties over time | `sequenceDiagram` | `templates/sequence.md` |

1. Read only that template. For another type, follow the standard without a
   template (no `layout` key, MMD-LAYOUT-02) and say so in the report.

Do not load `mermaid-best-practices-r1.1.10.md` (the rationale guide) unless you
need the reason behind a rule; the standard and the template are enough to work.

## 2. Get the facts before drawing

Find the source of truth (code, configuration, the system, or the surrounding
prose) and list the real entities and relationships. Do not draw from memory.
A clean render of a wrong diagram is still wrong (MMD-VER-05).

## 3. Write the diagram from the template

- Copy the whole template block, then replace the example content. Keep the
  front matter, the white card (`SG_CARD`, or the sequence `box`), the section
  comments, and the class section.
- Keep IDs, labels, and classes in the template's patterns (MMD-ID, MMD-REL,
  MMD-STY rules). Delete classes and legend swatches you do not use.
- Edit only the diagrams you were asked to change (MMD-GEN-02). Mention, do not
  fix, problems you notice in other diagrams.

## 4. Lint

```bash
python3 tools/lint_mermaid.py FILE
```

Fix every MUST finding and run it again until it exits 0. A SHOULD finding may
stay only if the diagram's front matter or header comment says why.

## 5. Render and look (full mode)

With Python Playwright and a Chromium-based browser available:

```bash
~/.venv/bin/python tools/render_check.py --out OUT_DIR FILE
```

Use the Python that has Playwright, `~/.venv/bin/python` in this repository;
the system `python3` may not have it. `OUT_DIR` is any scratch folder git does not track: the session's scratchpad
if it has one, an ignored folder such as `private/`, or a new
`mktemp -d` folder. It renders with the
Mermaid copies in `node_modules` (run `npm ci` in \`\` if they are
missing), so it needs no network.

- It renders each block as written with Mermaid 12.3.0 (GitHub's version) and
  a copy under the other engine (`--compare`: dagre for an ELK block, ELK for a
  dagre block), and prints `clean`, `CHECK`, `LOOK`, or `FAILED` per render,
  labelled with its engine, for example `as-written (elk)` and
  `compare (dagre)`, with one line under it naming each edge, node, label, or
  title involved. Edges are named from the source where it matches the
  drawing; a line ending `end names from geometry` says why not. Exit 1 means
  the as-written render failed or is `CHECK`.
  With `--version 11.16.1` there is no ELK: a block declaring it is drawn with
  dagre as written.
- Fix `FAILED` and `CHECK` on the as-written render (MMD-VER-02, 03). Two arrows
  meeting at a node they share are listed as a shared end, not a crossing;
  look at them. If no layout you try removes a crossing without changing what
  the diagram says, keep the meaning and report the crossing: its two edges,
  its position, and what you tried (MMD-VER-02).
  For a crossing or a title hit, apply the standard's layout rules
  (MMD-LAYOUT-07 to 09), not invisible links.
- The comparison copy never fails the run. For an ELK flowchart it is the dagre
  drawing a host without ELK makes, and it should show no edges through nodes
  (MMD-LAYOUT-12). For a dagre block it shows what ELK would draw. For a hub (one node exchanging with three
  or more in another group), also run with `--version 11.16.1`, which draws it
  without ELK: it should show no edges through nodes and no label overlaps. If
  either run has them, draw the hub's replies and failures as edges, put its
  spokes on one side of it and its other neighbours on the other, and carry a
  reply to one spoke on that spoke's exchange. Report anything left.
- `LOOK` means edge labels overlap another label or a node, or text sits
  outside the white card, or an edge label's background does (for a sequence
  diagram, a message region wider than the participant box), or an ER
  relationship label covers a cardinality marker, or a relationship marker
  points away from the node it belongs to (an unattached self-loop), or an
  edge cuts a node's corner by 1 to 3 px (a shallow clip), or a self-loop is
  drawn as a stub (a collapsed loop, MMD-LAYOUT-14). Open that screenshot, and fix or report what you see;
  MMD-LAYOUT-12 counts label overlaps for a hub without ELK. A console error
  shows as `FAILED` (MMD-VER-03). `clean` is not enough on its own: look at
  every screenshot.
- Open the light and dark PNG screenshots it saved and look at them
  (MMD-VER-04), going through the "Checks for this type" list at the end of the
  template you used; the render check's summary names it. Check that the whole
  diagram sits on the white card and that nothing is clipped or drawn outside
  its group. The render check does not measure sequence text: look for a
  lifeline through a message or fragment label (`tools/diag/lifeline_text.py`
  counts it).

Without Playwright, open `tools/render-check.html` in a browser (with
`?github=1`), paste the file, and read its results. If nothing can render,
switch to lint-only mode (step 0) and say why; never report a lint or a parse
as a render.

## 6. Review meaning

Compare every arrow, transition, and label with the source of truth and the
surrounding prose (MMD-VER-05, MMD-REL rules). Check failure paths in state and
sequence diagrams.

## 7. Report

### Full mode

End with (MMD-VER-07):

- the template used and any rule you did not follow, with the reason;
- the lint result;
- each renderer and Mermaid version, which blocks rendered, and their status;
- whether you looked at the screenshots on white and dark;
- what you could not check (for example, the real GitHub or VS Code preview).

### Lint-only report

Begin with **Linted, not rendered**, and why (the user's choice, or what
could not run). Then:

- the template used and any rule you did not follow, with the reason;
- the lint result (blocks, findings, MUST count);
- the meaning review: what you compared against which source, and anything
  you could not confirm;
- the visual checks below, as a checklist for the user, keeping the items
  that apply and adding the template's "Checks for this type" list after them;
- where to look, and how to send findings back.

Visual checks for the user:

- [ ] It renders with no error, and what you see is not an earlier drawing
  left on screen (MMD-VER-01, MMD-VER-03).
- [ ] No two edges cross, and no edge runs through a node (MMD-VER-02) or a
  group title (MMD-LAYOUT-09). Two arrows meeting at a node they share are
  fine.
- [ ] The whole diagram, labels included, sits on the white card, on a light
  and a dark page, and no label covers another label, a node, or a marker
  (MMD-VER-04).
- [ ] If it still looks tangled, say so: it may need splitting
  (MMD-LAYOUT-11).
- [ ] Only for a hub (one node exchanging with three or more in another
  group): on a host without ELK, no edges through nodes (MMD-LAYOUT-12).
- [ ] Only for a class self-relationship: the loop and its marker touch the
  class, and the loop is not a short stub (MMD-LAYOUT-13).
- [ ] Only for a state self-transition: it is drawn as a visible loop, not a
  stub (MMD-LAYOUT-14).

Where to look: the viewer the document is for. VS Code 1.121 or later renders
Mermaid in its built-in Markdown preview (check it with a light and a dark
theme); GitHub renders it in a pushed branch or pull request;
`tools/render-check.html` (`?github=1`) renders it in any browser,
loading Mermaid from jsDelivr. Do not suggest an online editor for a diagram of
a real system: it puts the diagram in a URL or on a server.

How findings come back: the user names the failed item or sends a screenshot.
Change the diagram, lint it again, and return the same report. Render only if
the user asks.
