# Mermaid code conventions

Use these conventions for new diagrams in this collection, whether written by hand
or generated with assistance. They are authoring conventions, not additional Mermaid
syntax rules. Existing diagrams and historical lessons may use older names; preserve
those names unless a rename is part of the requested change.

## Naming

Mermaid IDs are references to drawing elements, not program variables. Keep the ID
stable when changing a displayed label, device model, address, or course title.

| Element | Convention | Example |
| --- | --- | --- |
| Node ID | Uppercase words separated by underscores; scope, role, then optional number | `SITE_A_SW_01`, `SITE_A_RTR_01`, `TRAINING_COURSE_01` |
| Subgraph ID | `SG_` followed by an uppercase descriptive scope | `SG_SITE_A`, `SG_TRAINING` |
| Edge ID | `edge_` followed by lowercase endpoint roles and optional purpose | `edge_site_a_sw_rtr_data` |
| Invisible layout edge | `layout_` followed by its endpoint roles | `layout_course_01_03` |
| Node role class | `node` followed by a descriptive role in camelCase | `nodeNetwork`, `nodeServer`, `nodeProcess` |
| Node status class | `state` followed by a status in camelCase | `statePending`, `stateUnavailable` |
| Edge class | `edge` followed by the connection meaning in camelCase | `edgeData`, `edgeManagement`, `edgeEncrypted` |
| Subgraph class | `group` followed by the grouping role in camelCase | `groupSite`, `groupPhase` |
| Layout class | Use `layoutOnly` for invisible layout helpers | `class layout_course_01_03 layoutOnly;` |

Use ASCII letters, digits, and underscores for IDs, beginning with a letter.
Avoid bare `end` and punctuation-heavy IDs even where a particular parser accepts
them. Put spaces, Unicode symbols, addresses, and human-readable punctuation in
quoted labels. These conservative choices make IDs easier to search and rename.

- Keep node, subgraph, and edge IDs distinct within a Mermaid block. Class names
  use their own prefixes so their purpose is obvious during review.
- Reuse the same ID for the same entity across related views when practical;
  each block still needs its own declarations and styles.
- Prefer meaningful scope names over unexplained abbreviations. Familiar roles
  such as `SW`, `RTR`, and `FW` are fine when the displayed labels explain them.
- Add a purpose suffix when two connections share endpoints, such as `_data`
  and `_management`. Use `_01`, `_02` for repeated peers consistently.
- Name edges that need styling or another explicit reference. Ordinary edges
  need not acquire IDs merely to satisfy the naming table.

## Source organization

Use this order within each Mermaid block:

1. Configuration, when needed, followed by the diagram declaration and direction.
1. Subgraphs and node declarations, with each node's full label defined once.
1. Meaningful connections, grouped by workflow or traffic path.
1. Layout-only connections, clearly commented and placed in their intended group.
1. `classDef` declarations, grouped by node role, status, edge role, and group style.
1. `class` assignments, grouped to match those definitions.

Indent four spaces inside subgraphs. Put each declaration, connection, and style
statement on its own line; use semicolons consistently on `classDef`, `class`,
and `linkStyle` statements. Prefer a single connection per line when it has a
name, label, or special style. Short invisible chains remain useful for list layout.

Keep multiline configuration readable. Add settings to solve a demonstrated
problem, and record the intended renderer when relying on version-specific features.
Use `%%` comments on their own lines to explain a layout constraint or unusual
relationship. Comments should explain intent rather than repeat the syntax.

## Labels and relationships

Quote displayed node and subgraph labels. Use consistent capitalization and
terminology, and use Markdown Strings for intentional multiline or bold labels
when the target renderer supports them.

Choose arrows by meaning: `-->` for directional flow, `<-->` for bidirectional
communication, and `---` for an association with no claimed direction. Explain
special line patterns in a legend. An invisible link is a placement aid and must
not replace a real prerequisite or network relationship.

Keep details near what they describe: device-specific information belongs in node
labels; shared link information belongs on connections. Move long explanations
into prose below the drawing. Prefer `SG_` IDs for group references, but decide
whether a connection really targets a whole group or an individual member.

## Styles

Name classes by role or meaning, such as `edgeEncrypted`, rather than by paint
such as `redLine`. Use a small palette and define each class once per block.
Apply classes explicitly at the bottom so assignments can be audited together.

Keep role and status distinct. For example, `nodeServer` can define fill and text,
while `statePending` defines a dashed border. Avoid overlapping properties between
classes on the same element; if overlap is intentional, inspect the resolved style.
Include a visible status label such as `TBD` so color is not the only signal.

Use named edge classes for selected connections instead of numeric `linkStyle`
indexes when supported. `linkStyle default` is useful for a shared baseline, but
check that layout helpers remain invisible afterward. For titles, group classes
may require renderer-specific CSS; do not assume a node text style controls a
subgraph title.

Hard-coded fills and text colors must remain readable together in light and dark
exports. A theme switch does not automatically redesign explicit `classDef` colors.
These conventions standardize names and structure; historical diagram palettes can
remain different where their legends require it.

## Starter template

This template shows a small bidirectional data path. It uses named edges, so check
support in the intended viewer. Replace the example labels and topology with the
real relationships; add layout helpers only after inspecting an actual layout.

```mermaid
flowchart LR
    %% Declare nodes inside their owning group.
    subgraph SG_SITE_A["Site A"]
        SITE_A_SW_01["Access switch"]
        SITE_A_RTR_01["WAN router"]
    end
    WAN_CARRIER["Carrier network"]

    %% Physical data connections; labels describe the shared links.
    SITE_A_SW_01 edge_site_a_sw_rtr_data@<-->|"Routed transit"| SITE_A_RTR_01
    SITE_A_RTR_01 edge_site_a_rtr_carrier@<-->|"WAN uplink"| WAN_CARRIER

    %% Node roles: explicit fill and text colors stay readable together.
    classDef nodeNetwork fill:#e8f1ff,stroke:#2457a6,color:#111111,stroke-width:2px;
    classDef nodeExternal fill:#f2f2f2,stroke:#555555,color:#111111,stroke-width:2px;

    %% Edge roles: data connections use a shared appearance.
    classDef edgeData stroke:#64748b,stroke-width:2px;

    class SITE_A_SW_01,SITE_A_RTR_01 nodeNetwork;
    class WAN_CARRIER nodeExternal;
    class edge_site_a_sw_rtr_data,edge_site_a_rtr_carrier edgeData;
```

## Review before sharing

- Confirm each node's label is defined once and all IDs are distinct.
- Check that every class assignment names an existing element and defined class.
- Recheck assignments after removing or renaming an edge or node.
- Verify arrows, labels, and legends describe the real workflow or topology.
- Render in the target viewer and inspect wrapping, containment, arrowheads, and contrast.

See the [formatting lessons](mermaid-lessons-r1.0.4.md) for observed layout gotchas
and the [authoring reference](mermaid-reference.md) for fuller syntax examples.
Official references: [flowchart syntax, IDs, and classes](https://mermaid.js.org/syntax/flowchart.html)
and [theme configuration](https://mermaid.js.org/config/theming.html).
