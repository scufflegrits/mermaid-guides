# Home-lab log collection (new diagram)

Tests a fourth hub, the first drawn by an agent from the r2.2.0 rules without a worked example: three machines that start their own syslog exchange with one collector, in an untitled group above it, and the collector's store and dashboard below it; replies and rejects ride on each sender's exchange. From outside review 01. Exercises MMD-LAYOUT-07, MMD-LAYOUT-09, MMD-LAYOUT-12, MMD-REL-02, MMD-REL-03, and MMD-STY-05.

```mermaid
---
# Explicit class colors at the bottom supplement the theme; changing only
# the theme will not recolor those classes. Light default: export on white.
# Dark canvas only on request: MMD-STY-03.
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the selector/shape contract; Mermaid 12 defaults to neo.
  look: classic
  # ELK is the default; also check a dagre copy, which Mermaid 11 hosts
  # without ELK draw instead. No curve is set: ELK ignores it.
  layout: elk
  # Hex colors are quoted: an unquoted # starts a YAML comment.
  # Set every variable the diagram relies on: hosts such as VS Code pass their
  # own theme colors, and front matter overrides only the keys it names.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eff6ff"
    primaryTextColor: "#0f172a"
    primaryBorderColor: "#2563eb"
    secondaryColor: "#f1f5f9"
    tertiaryColor: "#f8fafc"
    mainBkg: "#eff6ff"
    nodeBorder: "#2563eb"
    textColor: "#0f172a"
    titleColor: "#0f172a"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    clusterBkg: "#f8fafc"
    clusterBorder: "#64748b"
    noteBkgColor: "#fefce8"
    noteTextColor: "#0f172a"
    noteBorderColor: "#a16207"
  flowchart:
    nodeSpacing: 35
    rankSpacing: 55
---
%% Log exchange, storage, and dashboard access.
flowchart TB
  %% The white card carries no ownership meaning.
  subgraph SG_CARD[" "]
    direction TB

    %% Keep the three log sources together on the sending side of the hub.
    subgraph SG_SOURCES[" "]
      LAB_PVE_01["pve1<br/>Proxmox VE node"]
      LAB_PVE_02["pve2<br/>Proxmox VE node"]
      LAB_NAS_01["nas1<br/>File server"]
    end

    LAB_COLLECTOR_01["log1<br/>Log collector"]
    LAB_STORE_01[("logstore<br/>Disk volume")]
    LAB_DASHBOARD_01["grafana1<br/>Dashboard"]
    LAB_OPERATOR_01["Operator"]

    %% Acknowledgment and rejection go back on the originating connection.
    LAB_PVE_01 edge_pve1_collector@<-->|"pve1 opens and sends<br/>log1 ACKs or rejects<br/>On reject, pve1 buffers and retries"| LAB_COLLECTOR_01
    LAB_PVE_02 edge_pve2_collector@<-->|"pve2 opens and sends<br/>log1 ACKs or rejects<br/>On reject, pve2 buffers and retries"| LAB_COLLECTOR_01
    LAB_NAS_01 edge_nas1_collector@<-->|"nas1 opens and sends<br/>log1 ACKs or rejects<br/>On reject, nas1 buffers and retries"| LAB_COLLECTOR_01

    LAB_COLLECTOR_01 -->|"Writes logs<br/>Fails if volume is full"| LAB_STORE_01
    LAB_COLLECTOR_01 <-->|"grafana1 queries log1"| LAB_DASHBOARD_01
    LAB_DASHBOARD_01 <-->|"Operator views logs"| LAB_OPERATOR_01
  end

  %% Roles, exchange styling, and the card.
  classDef nodeServer fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeStorage fill:#f5f3ff,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
  classDef nodeOperator fill:#ecfeff,stroke:#0e7490,color:#164e63,stroke-width:2px
  classDef edgeData stroke:#64748b,stroke-width:2px
  classDef groupCard fill:#ffffff,stroke:none
  classDef groupSite fill:#f8fafc,stroke:#64748b,stroke-width:1px

  %% Assign roles independently of path outcomes.
  class LAB_PVE_01,LAB_PVE_02,LAB_NAS_01,LAB_COLLECTOR_01,LAB_DASHBOARD_01 nodeServer
  class LAB_STORE_01 nodeStorage
  class LAB_OPERATOR_01 nodeOperator
  class edge_pve1_collector,edge_pve2_collector,edge_nas1_collector edgeData
  class SG_CARD groupCard
  class SG_SOURCES groupSite
```

**Legend.** Green boxes are server roles (the sources, collector, and dashboard), the purple cylinder is storage, and the cyan box is the operator. Single arrows show the collector's write direction. Double arrows show request and reply on one exchange. Each source initiates its own syslog connection over TCP 6514 with TLS. If the volume is full, `log1` rejects the batch on that connection and the originating source keeps it in its local buffer and retries later.

## Facts

The source of truth this diagram was drawn from, as outside review 01 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

A home lab sends its logs to one collector.

- Three machines: `pve1` and `pve2` (Proxmox VE nodes) and `nas1` (a file
  server). Each one starts its own connection and sends its logs to the
  collector, `log1`, over syslog on TCP 6514 with TLS. The collector acknowledges
  each batch. The collector never connects to the machines.
- The machines never send logs to each other.
- Only the collector writes to its log store, a disk volume named `logstore`.
- An operator reads the logs through a dashboard, `grafana1`, which queries the
  collector. Neither the operator nor the dashboard talks to the machines.
- Failure path: when `logstore` is full, the write fails, the collector rejects
  the batch, and the machine that sent it keeps the batch in its local buffer and
  retries later.

Meaning checks:

- Each machine has one two-way exchange with the collector, and none with
  each other.
- The machines start the exchange; the collector never connects to them.
- Only the collector writes to `logstore`.
- The operator reaches the logs only through `grafana1`, and `grafana1` only
  through the collector.
- The failure path is drawn, and the rejection reaches the machine that sent
  the batch.
- Every node's style matches its role, and every legend entry describes
  exactly the nodes that use its style.
