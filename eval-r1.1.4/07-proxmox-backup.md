# Proxmox cluster backups (new diagram)

**r1.1.4:** copied from `../eval-r1.1.3/open-items/07a-mon-in-onsite.md` and rewritten to r1.1.4: layout: elk, Monitoring inside the on-site group (r1.1.3 variant 07a), and the on-site and off-site groups untitled: under ELK, the edges entering them ran through both titles. The PBS node labels already name each site.

New evaluation diagram for r1.1.3, written from scratch: a three-node Proxmox VE
cluster backing up to an on-site Proxmox Backup Server, which syncs to an off-site
PBS. TB, ELK, edges written from the inside toward the shared nodes.

```mermaid
---
# Light default palette from r1.1.2. Export on white.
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
%% Three PVE nodes back up to on-site PBS; PBS syncs to off-site PBS nightly.
%% Evaluation topology, not a real site.
flowchart TB
  subgraph SG_CARD[" "]
    direction TB

    subgraph SG_CLUSTER["PVE cluster"]
      PVE_NODE_01["pve01"]
      PVE_NODE_02["pve02"]
      PVE_NODE_03["pve03"]
    end

    subgraph SG_ONSITE[" "]
      PBS_ONSITE_01["PBS on-site"]
      PBS_ONSITE_STORE[("Datastore<br/>ZFS mirror")]
      MON_01["Monitoring - PLANNED"]
    end

    subgraph SG_OFFSITE[" "]
      PBS_OFFSITE_01["PBS off-site"]
      PBS_OFFSITE_STORE[("Datastore<br/>ZFS RAIDZ2")]
    end

    ADMIN_01["Admin workstation"]

    PVE_NODE_01 edge_pve01_pbs_backup@-->|"vzdump, nightly"| PBS_ONSITE_01
    PVE_NODE_02 edge_pve02_pbs_backup@--> PBS_ONSITE_01
    PVE_NODE_03 edge_pve03_pbs_backup@--> PBS_ONSITE_01
    PBS_ONSITE_01 edge_pbs_onsite_store_data@<--> PBS_ONSITE_STORE
    PBS_ONSITE_01 edge_pbs_sync@-->|"Sync job, pull<br/>over WireGuard"| PBS_OFFSITE_01
    PBS_OFFSITE_01 edge_pbs_offsite_store_data@<--> PBS_OFFSITE_STORE
    ADMIN_01 edge_admin_pve_management@-.->|"Web UI, SSH"| PVE_NODE_01
    ADMIN_01 edge_admin_pbs_management@-.->|"Web UI"| PBS_ONSITE_01
    PBS_ONSITE_01 edge_pbs_mon_planned@---|"Metrics, planned"| MON_01
  end

  classDef nodeNetwork fill:#eff6ff,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
  classDef nodeServer fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeStorage fill:#f5f3ff,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
  classDef nodeOperator fill:#ecfeff,stroke:#0e7490,color:#164e63,stroke-width:2px
  classDef statePending stroke-dasharray:6 4
  classDef edgeData stroke:#64748b,stroke-width:2px
  classDef edgeEncrypted stroke:#2563eb,stroke-width:3px
  classDef edgeManagement stroke:#0e7490,stroke-width:2px
  classDef edgePlanned stroke:#b45309,stroke-width:2px,stroke-dasharray:6 4
  classDef groupCard fill:#ffffff,stroke:none
  classDef groupSite fill:#f8fafc,stroke:#64748b,stroke-width:1px

  class PVE_NODE_01,PVE_NODE_02,PVE_NODE_03,PBS_ONSITE_01,PBS_OFFSITE_01,MON_01 nodeServer
  class PBS_ONSITE_STORE,PBS_OFFSITE_STORE nodeStorage
  class ADMIN_01 nodeOperator
  class MON_01 statePending
  class SG_CARD groupCard
  class SG_CLUSTER,SG_ONSITE,SG_OFFSITE groupSite
  class edge_pve01_pbs_backup,edge_pve02_pbs_backup,edge_pve03_pbs_backup edgeData
  class edge_pbs_onsite_store_data,edge_pbs_offsite_store_data edgeData
  class edge_pbs_sync edgeEncrypted
  class edge_admin_pve_management,edge_admin_pbs_management edgeManagement
  class edge_pbs_mon_planned edgePlanned
```

**Legend:** the thick blue line is the encrypted sync job; dotted lines are
management sessions; the dashed line is planned monitoring. Only the first backup
edge is labelled, because all three nodes back up the same way.
