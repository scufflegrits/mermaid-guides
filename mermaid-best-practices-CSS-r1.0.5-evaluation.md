# Embedded CSS guide evaluation

Date: October 25, 2026.

## Finding

[The CSS r1.0.5 guide](mermaid-best-practices-CSS-r1.0.5.md) is sufficient for the
**tested classic-flowchart workflow**. An independent agent created a self-contained
Mermaid diagram using only that guide for formatting and styling. No extra selector
instructions were supplied to the agent. The parent then rendered and inspected the
example, checked computed styles, identified a layout defect, improved the guide,
and had the same agent revise the diagram using the updated instructions.

This establishes practical sufficiency for the exercised workflow, not universal
compatibility across Mermaid versions, looks, diagram types, or Markdown viewers.

## Trial and iteration

1. The parent created the separate CSS edition from the original r1.0.5 guide.
   Unrelated naming, layout, emoji, and verification guidance was retained.
1. A small probe established that CSS can target classic flowchart shapes,
   HTML labels, status borders, ownership groups, and named edge paths without
   `classDef` declarations.
1. A fresh agent (`css_guide_trial`, started without parent conversation history)
   read the complete CSS edition and authored
   [the temporary Markdown example](/tmp/css-guide-review/agent-example.md).
   The requested scenario included two ownership groups, three node roles, a
   cylindrical database, one planned server with separate role/status assignments,
   and named data, management, and planned connections.
1. The agent found two small wording ambiguities: brace placement and comments
   above YAML settings. The guide now specifies an opening brace after the selector,
   a closing brace on its own line, and comments above settings or related groups.
1. All initial CSS checks passed, but the parent observed two incoming connections
   crossing a subgraph title in the PNG. The guide gained an explicit title-clearance
   acceptance check and a concrete remedy to try. The agent re-read the revised
   instructions and changed the diagram's overall direction from TB to LR.
1. The final render cleared the title, retained ownership and connection semantics,
   and passed the computed-style checks again. The agent's final read-only review
   found no remaining blocking contradictions in the CSS instructions.
1. Exercising the saved checker with a mandatory helper match exposed a final
   selector defect: invisible edges omit the `flowchart-link` class. The earlier
   optional match had not established that the helper rule applied. The guide and
   fixture were corrected to `path[data-id^="layout_"]`, and the final helper test
   requires an actual match with computed opacity `0` and visibility `hidden`.

The agent performed source review only, as instructed for this trial. All rendering,
computed-style checks, PNG inspection, and the sufficiency judgment were performed
by the parent. The initial unrendered status was not treated as successful validation.

## Verification results

Renderer: `/home/sysadmin/.venv/bin/mmdc`, Python wrapper **0.1.3**, using Playwright
and Chromium. The library loaded from its CDN was reported as Mermaid **12.2.0**.
These results are not attributed to the official npm Mermaid CLI.

| Artifact | CSS rules | Result |
| --- | ---: | --- |
| Guide starter diagram | 16 | Rendered SVG and PNG; required selectors and computed properties passed |
| Independent agent's final example | 13 | Rendered SVG and PNG; all selectors and computed properties passed |
| Separate layout-helper fixture | 7 | Rendered SVG and PNG; hidden edge opacity and visibility passed |

The starter's generic layout-helper rule has no matching edge because that template
needs no layout helper. It was explicitly treated as optional, not counted as proof
of a working helper. The separate fixture contains an actual named layout edge and
exercises the same selector.

Checks covered node fills, borders, widths, HTML label colors, database cylinder
styling, separate role/status properties, planned-server dash patterns, ownership
box colors, title size/weight where declared, named-edge color/width/dashes, and
retained custom selectors. Computed values were normalized through the browser;
for example cyan became `rgb(0, 255, 255)` and the planned border became
`6px, 4px`. Arrowhead markers remained readable neutral `rgb(148, 163, 184)`, as
the guide explicitly documents. Edge CSS was not assumed to recolor shared markers.

The parent opened the final PNGs and inspected labels, contrast, cylinder shape,
planned status, boundaries, arrowheads, and title clearance. No title/path overlap
remained in the final independent example. The hidden-helper fixture showed no
visible layout edge.

Source checks confirmed one self-contained fenced Mermaid block per tested source,
front matter first, a literal `themeCSS: |` setting, separate semantic assignments,
balanced subgraphs, and no `classDef`, inline `style`, numeric `linkStyle`, inline
`:::` assignments, tabs, or bare Mermaid comments in those diagram blocks.

Detailed browser results: [computed-style report](/tmp/css-guide-final-review/computed-styles.json).
Final SVG, PNG, and extracted source artifacts are in `/tmp/css-guide-final-review`;
that directory is review output and may be removed by system cleanup.

## Saved helpers

[Scripts and usage instructions](scripts/README.md) preserve the reusable renderer,
computed-style checker, a layout-helper fixture, and the one-off construction scripts. The saved renderer was exercised on the
fixture; the saved checker was run against the final guide, agent example, and
fixture. The one-off scripts are archived as uncalled functions because they describe intermediate
drafts and must not overwrite the final Markdown. The reusable scripts accept source
and output paths rather than assuming the temporary review directory.

## Limits

- The tested selector contract is Mermaid 12.2.0, `look: classic`, flowcharts, and
  the default HTML labels. Other diagram types and looks need inspected selectors.
- SVG text fallback selectors are supplied, but disabled HTML labels were not a
  separate trial in this evaluation.
- A GitHub preview, dagre fallback, other Markdown hosts, and other browser/font
  combinations were not tested in this trial.
- The automated CSS checker intentionally supports the guide's flat rules and simple
  values. It cannot establish good layout or replace visual review.
- The rendering wrapper uses CDN resources. Record the actual library version on
  later runs rather than assuming that a wrapper version pins it.

## Original file preservation

`mermaid-best-practices-r1.0.5.md` was not modified. Its SHA-256 was recorded before
work and compared after the guide, trial, and tool changes:

```text
d4e3a3d7af156c1be3ffdb395307c73cad82a65e9d65b85043864f422e680fef
```
