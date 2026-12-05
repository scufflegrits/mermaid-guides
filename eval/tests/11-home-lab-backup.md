# Home-lab Proxmox backups (new diagram)

Tests a third hub, after 09 and 10, with the spokes above the hub: one Proxmox Backup Server with a two-way exchange to each of three client machines that start their own backups, a datastore on the hub's other side, and a datastore-full failure drawn as an edge, not a node. Each exchange is written client first, so the clients rank above the server. From the Opus run 1 diagram of model comparison B2-p1. Exercises MMD-LAYOUT-01, MMD-LAYOUT-07 to 09, MMD-LAYOUT-12, MMD-REL-02, MMD-REL-03, MMD-REL-07, and MMD-STY-05 to 06.

```mermaid
---
# Light default palette from the r2.1.0 flowchart template. Export on white.
config:
  theme: base
  look: classic
  layout: elk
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
%% Home-lab backups: two Proxmox VE nodes (vzdump) and one Linux host
%% (proxmox-backup-client) each start their own backup and upload it to one
%% Proxmox Backup Server over HTTPS on port 8007; the server never pulls.
%% Only the server writes to its datastore. When the datastore is full, the
%% write fails, no snapshot is stored, and the server returns the error to the
%% machine that sent that backup. Evaluation topology, not a real site.
flowchart TB
  subgraph SG_CARD[" "]
    direction TB

    %% Backup clients: every edge leaves this group through its bottom.
    subgraph SG_CLIENTS["Home-lab machines"]
      PVE_NODE_01["pve1: Proxmox VE node"]
      PVE_NODE_02["pve2: Proxmox VE node"]
      LINUX_HOST_01["files1: Linux host"]
    end

    %% Untitled (MMD-LAYOUT-09): every client edge enters it from above.
    %% The labels name the backup server and its datastore.
    subgraph SG_PBS[" "]
      PBS_SERVER_01["pbs1: Proxmox Backup Server"]
      PBS_STORE_01[("pbs1 datastore: store1")]
    end

    subgraph SG_LEGEND["Node roles"]
      direction TB
      LEGEND_HYPERVISOR["Proxmox VE node, backs up with vzdump"]
      LEGEND_HOST["Linux host, backs up with proxmox-backup-client"]
      LEGEND_BACKUP["Backup server"]
      LEGEND_STORAGE[("Datastore")]
    end

    %% 1. One two-way exchange per client: the client starts the backup and
    %% uploads it; the reply is that backup's result. Written client first, so
    %% the clients rank above the server (MMD-LAYOUT-07). No client-to-client
    %% edges: the machines never exchange backups.
    PVE_NODE_01 edge_pve1_pbs_backup@<-->|"pve1 starts vzdump, uploads over HTTPS :8007 / finished or error"| PBS_SERVER_01
    PVE_NODE_02 edge_pve2_pbs_backup@<-->|"pve2 starts vzdump, uploads over HTTPS :8007 / finished or error"| PBS_SERVER_01
    LINUX_HOST_01 edge_files1_pbs_backup@<-->|"files1 starts proxmox-backup-client, uploads over HTTPS :8007 / finished or error"| PBS_SERVER_01

    %% 2. Only the server writes to the datastore; no client edge reaches it.
    PBS_SERVER_01 edge_pbs_store_write@-->|"writes chunks, then the snapshot"| PBS_STORE_01

    %% 3. Failure path, one-way and drawn as an edge, not a node (MMD-LAYOUT-12).
    %% The error then returns to the sender on that client's exchange above.
    PBS_STORE_01 edge_store_pbs_full@-->|"datastore full: write fails, no snapshot stored, backup fails, error returns to its sender"| PBS_SERVER_01
  end

  classDef nodeHypervisor fill:#eff6ff,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
  classDef nodeHost fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:2px
  classDef nodeBackup fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeStorage fill:#f5f3ff,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
  classDef edgeData stroke:#64748b,stroke-width:2px
  classDef edgeFailure stroke:#dc2626,stroke-width:2px,stroke-dasharray:6 4
  classDef groupCard fill:#ffffff,stroke:none
  classDef groupSite fill:#f8fafc,stroke:#64748b,stroke-width:1px
  classDef groupLegend fill:#ffffff,stroke:#64748b,stroke-width:1px

  class PVE_NODE_01,PVE_NODE_02 nodeHypervisor
  class LINUX_HOST_01 nodeHost
  class PBS_SERVER_01 nodeBackup
  class PBS_STORE_01 nodeStorage
  class SG_CARD groupCard
  class SG_CLIENTS,SG_PBS groupSite
  class LEGEND_HYPERVISOR nodeHypervisor
  class LEGEND_HOST nodeHost
  class LEGEND_BACKUP nodeBackup
  class LEGEND_STORAGE nodeStorage
  class SG_LEGEND groupLegend

  class edge_pve1_pbs_backup,edge_pve2_pbs_backup,edge_files1_pbs_backup edgeData
  class edge_pbs_store_write edgeData
  class edge_store_pbs_full edgeFailure
```

**Legend:** solid two-way arrows are one backup and its result: each client
starts its own backup and uploads it to the backup server's API on HTTPS port
8007, and the server answers that client with the backup's result (finished, or
an error). The server never pulls from the clients. The solid one-way arrow is
the server writing to its datastore; no client writes to it. The red dashed
arrow is the failure path: when the datastore is full, the write fails, no
snapshot is stored, the server fails that backup, and the error returns to the
client that sent it.
