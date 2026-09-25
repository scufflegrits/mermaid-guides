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

This example shows two sites, a carrier connection, a management path, and a planned
backup server. It demonstrates stable IDs, named edges, separate role/status classes,
and a shared dark palette. Replace the example topology with verified relationships;
these connections do not specify firewall rules, VLANs, redundancy, or actual capacity.

Named-edge syntax was checked with `mmdc 12.0.0`; also check the intended Markdown
viewer. Copy the whole block so its configuration and style assignments travel with it.

```mermaid
%% Keep configuration multiline so palette and spacing edits are easy to review.
%% Explicit class colors below supplement the theme; changing only the theme
%% will not recolor those classes. Match the export canvas with -b '#0b1120'.
%%{init: {
  "theme": "base",
  "themeVariables": {
    "darkMode": true,
    "background": "#0b1120",
    "primaryColor": "#17243b",
    "primaryTextColor": "#e6edf7",
    "primaryBorderColor": "#60a5fa",
    "textColor": "#e6edf7",
    "lineColor": "#94a3b8",
    "edgeLabelBackground": "#111827",
    "clusterBkg": "#111827",
    "clusterBorder": "#475569",
    "titleColor": "#e6edf7"
  },
  "flowchart": {
    "curve": "linear",
    "nodeSpacing": 35,
    "rankSpacing": 55
  }
}}%%
flowchart TB
    %% 1. Ownership: declare each full node label once inside its site.
    %% Change quoted labels freely; keep IDs stable for edges and class assignments.
    %% SG_ identifies a boundary, not another device or a security guarantee.
    subgraph SG_SITE_A["Site A - application services"]
        SITE_A_ADMIN_01["Admin workstation"]
        SITE_A_SW_01["Access switch"]
        SITE_A_FW_01["Edge firewall / router"]
        SITE_A_APP_01["Application server"]
        SITE_A_DB_01[("Application database")]
    end

    %% The carrier is outside both sites; its internal topology is out of scope.
    WAN_CARRIER["Carrier network"]

    subgraph SG_SITE_B["Site B - backup services"]
        SITE_B_FW_01["Edge firewall / router"]
        SITE_B_SW_01["Access switch"]
        SITE_B_BACKUP_01["Backup server - PLANNED"]
    end

    %% 2. Data path: solid double arrows mean bidirectional connectivity.
    %% Labels describe link purpose, not measured speed or verified access policy.
    %% Name edges that share styles; names survive unrelated edge insertions.
    SITE_A_APP_01 edge_site_a_app_sw_data@<-->|"Service network"| SITE_A_SW_01
    SITE_A_DB_01 edge_site_a_db_sw_data@<-->|"Database network"| SITE_A_SW_01
    SITE_A_SW_01 edge_site_a_sw_fw_data@<-->|"LAN transit"| SITE_A_FW_01
    SITE_A_FW_01 edge_site_a_fw_carrier_data@<-->|"WAN uplink"| WAN_CARRIER
    WAN_CARRIER edge_carrier_site_b_fw_data@<-->|"WAN uplink"| SITE_B_FW_01
    SITE_B_FW_01 edge_site_b_fw_sw_data@<-->|"LAN transit"| SITE_B_SW_01

    %% 3. Logical management path: dotted arrow identifies the initiating host.
    %% It does not imply a separate cable or the absence of return traffic.
    SITE_A_ADMIN_01 edge_site_a_admin_fw_management@-.->|"HTTPS / SSH management"| SITE_A_FW_01

    %% 4. Planned connection: the dashed line and label both indicate future work.
    %% Do not imply that backups already run merely because this node is present.
    SITE_B_SW_01 edge_site_b_sw_backup_planned@---|"Planned attachment"| SITE_B_BACKUP_01

    %% 5. Layout helpers: none are needed here. Add them only after rendering.
    %% Keep any future ~~~ links in the owning group, name them layout_*, and
    %% assign classDef layoutOnly opacity:0; if global strokes make them visible.
    %% A layout link must never substitute for an actual prerequisite or data path.

    %% 6. Node roles: fill and text are paired for contrast on the dark canvas.
    %% Status is separate below; role classes deliberately leave dash patterns unset.
    classDef nodeNetwork fill:#172b46,stroke:#60a5fa,color:#eff6ff,stroke-width:2px;
    classDef nodeServer fill:#113832,stroke:#2dd4bf,color:#f0fdfa,stroke-width:2px;
    classDef nodeStorage fill:#29213f,stroke:#a78bfa,color:#f5f3ff,stroke-width:2px;
    classDef nodeOperator fill:#12313d,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef nodeExternal fill:#202b3d,stroke:#94a3b8,color:#e2e8f0,stroke-width:2px;

    %% Status changes the border pattern without replacing the server's role colors.
    %% When commissioned, remove both this class assignment and the PLANNED label.
    classDef statePending stroke-dasharray:6 4;

    %% Edge meaning: preserve labels and patterns so meaning does not rely on color.
    classDef edgeData stroke:#94a3b8,stroke-width:2px;
    classDef edgeManagement stroke:#22d3ee,stroke-width:2px;
    classDef edgePlanned stroke:#fbbf24,stroke-width:2px,stroke-dasharray:6 4;
    classDef groupSite fill:#111827,stroke:#475569,stroke-width:1px;

    %% 7. Assignments: keep these synchronized when deleting or renaming elements.
    %% A node may have a role and status; do not define competing fill/text rules.
    class SITE_A_SW_01,SITE_A_FW_01,SITE_B_FW_01,SITE_B_SW_01 nodeNetwork;
    class SITE_A_APP_01,SITE_B_BACKUP_01 nodeServer;
    class SITE_A_DB_01 nodeStorage;
    class SITE_A_ADMIN_01 nodeOperator;
    class WAN_CARRIER nodeExternal;
    class SITE_B_BACKUP_01 statePending;
    class SG_SITE_A,SG_SITE_B groupSite;

    class edge_site_a_app_sw_data,edge_site_a_db_sw_data,edge_site_a_sw_fw_data edgeData;
    class edge_site_a_fw_carrier_data,edge_carrier_site_b_fw_data,edge_site_b_fw_sw_data edgeData;
    class edge_site_a_admin_fw_management edgeManagement;
    class edge_site_b_sw_backup_planned edgePlanned;
```

**Legend:** solid double arrows show bidirectional data connectivity; the dotted cyan
arrow shows management initiation; the dashed amber line shows a planned attachment.
The backup server's dashed border and `PLANNED` label describe its status, not its role.
Site boxes group ownership; they do not establish network isolation.

To adapt the template:

1. Replace site names, devices, and labels; add addresses or interfaces only when useful.
1. Update real connections and their labels before adjusting layout. A connection to
   a site box means something different from a connection to its firewall.
1. Add each new element to the appropriate class assignments. If a planned component
   becomes active, update its label, status assignment, and planned edge together.
1. Render the complete diagram. Cross-site links can override local subgraph direction;
   do not assume that adding `direction TB` will force a site's internal arrangement.
1. Inspect labels, arrowheads, dashed status borders, and containment in the target
   viewer. Export with `-b '#0b1120'` for a matching dark canvas; see the
   [export reference](mermaid-reference.md#match-a-github-or-vs-code-dark-appearance).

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
