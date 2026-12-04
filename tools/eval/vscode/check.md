# VS Code preview check

```mermaid
info
```

## 01 elk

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
%% HQ, a branch, and a cloud VPC joined by an internet carrier; the HQ DMZ hosts
%% the public reverse proxy. Evaluation topology, not a real network.
flowchart TB
  subgraph SG_CARD[" "]
    direction TB

    INTERNET["Internet"]

    subgraph SG_HQ["HQ"]
      HQ_FW_01["Edge firewall"]
      subgraph SG_HQ_DMZ["DMZ"]
        HQ_PROXY_01["Reverse proxy"]
      end
      HQ_CORE_SW_01["Core switch"]
      HQ_APP_01["App server"]
      HQ_DB_01[("Database")]
      HQ_ADMIN_01["Admin workstation"]
    end

    subgraph SG_BRANCH["Branch office"]
      BR_FW_01["Branch firewall"]
      BR_SW_01["Access switch"]
      BR_CLIENT_01["Staff laptops"]
    end

    subgraph SG_VPC["Cloud VPC"]
      VPC_GW_01["VPN gateway"]
      VPC_BACKUP_01["Backup target - PLANNED"]
    end

    HQ_FW_01 edge_internet_hq_fw_data@<-->|"WAN"| INTERNET
    BR_FW_01 edge_internet_br_fw_data@<-->|"WAN"| INTERNET
    VPC_GW_01 edge_internet_vpc_gw_data@<-->|"WAN"| INTERNET

    HQ_PROXY_01 edge_hq_fw_proxy_data@<-->|"HTTPS"| HQ_FW_01
    HQ_CORE_SW_01 edge_hq_fw_core_data@<-->|"LAN transit"| HQ_FW_01
    HQ_PROXY_01 edge_hq_proxy_app_data@-->|"Upstream"| HQ_APP_01
    HQ_APP_01 edge_hq_core_app_data@<--> HQ_CORE_SW_01
    HQ_DB_01 edge_hq_app_db_data@<-->|"SQL"| HQ_APP_01
    HQ_ADMIN_01 edge_hq_admin_fw_management@-.->|"SSH"| HQ_FW_01
    HQ_ADMIN_01 edge_hq_admin_core_management@-.->|"SSH"| HQ_CORE_SW_01

    BR_CLIENT_01 edge_br_sw_client_data@<--> BR_SW_01
    BR_SW_01 edge_br_fw_sw_data@<-->|"LAN transit"| BR_FW_01

    BR_FW_01 edge_hq_br_ipsec@<-->|"IPsec, branch"| HQ_FW_01
    VPC_GW_01 edge_hq_vpc_ipsec@<-->|"IPsec, VPC"| HQ_FW_01
    VPC_BACKUP_01 edge_vpc_gw_backup_planned@---|"Planned"| VPC_GW_01
  end

  classDef nodeNetwork fill:#eff6ff,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
  classDef nodeServer fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeStorage fill:#f5f3ff,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
  classDef nodeOperator fill:#ecfeff,stroke:#0e7490,color:#164e63,stroke-width:2px
  classDef nodeExternal fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:2px
  classDef statePending stroke-dasharray:6 4
  classDef edgeData stroke:#64748b,stroke-width:2px
  classDef edgeEncrypted stroke:#2563eb,stroke-width:3px
  classDef edgeManagement stroke:#0e7490,stroke-width:2px
  classDef edgePlanned stroke:#b45309,stroke-width:2px,stroke-dasharray:6 4
  classDef groupCard fill:#ffffff,stroke:none
  classDef groupSite fill:#f8fafc,stroke:#64748b,stroke-width:1px
  classDef groupZone fill:#fefce8,stroke:#a16207,stroke-width:1px

  class HQ_FW_01,HQ_CORE_SW_01,BR_FW_01,BR_SW_01,VPC_GW_01 nodeNetwork
  class HQ_PROXY_01,HQ_APP_01,VPC_BACKUP_01 nodeServer
  class HQ_DB_01 nodeStorage
  class HQ_ADMIN_01,BR_CLIENT_01 nodeOperator
  class INTERNET nodeExternal
  class VPC_BACKUP_01 statePending
  class SG_CARD groupCard
  class SG_HQ,SG_BRANCH,SG_VPC groupSite
  class SG_HQ_DMZ groupZone
  class edge_internet_hq_fw_data,edge_internet_br_fw_data,edge_internet_vpc_gw_data edgeData
  class edge_hq_fw_proxy_data,edge_hq_fw_core_data,edge_hq_proxy_app_data edgeData
  class edge_hq_core_app_data,edge_hq_app_db_data,edge_br_fw_sw_data,edge_br_sw_client_data edgeData
  class edge_hq_br_ipsec,edge_hq_vpc_ipsec edgeEncrypted
  class edge_hq_admin_fw_management,edge_hq_admin_core_management edgeManagement
  class edge_vpc_gw_backup_planned edgePlanned
```

## 01 dagre

```mermaid
---
# Light default palette from r1.1.2. Export on white.
config:
  theme: base
  look: classic
  layout: dagre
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
%% HQ, a branch, and a cloud VPC joined by an internet carrier; the HQ DMZ hosts
%% the public reverse proxy. Evaluation topology, not a real network.
flowchart TB
  subgraph SG_CARD[" "]
    direction TB

    INTERNET["Internet"]

    subgraph SG_HQ["HQ"]
      HQ_FW_01["Edge firewall"]
      subgraph SG_HQ_DMZ["DMZ"]
        HQ_PROXY_01["Reverse proxy"]
      end
      HQ_CORE_SW_01["Core switch"]
      HQ_APP_01["App server"]
      HQ_DB_01[("Database")]
      HQ_ADMIN_01["Admin workstation"]
    end

    subgraph SG_BRANCH["Branch office"]
      BR_FW_01["Branch firewall"]
      BR_SW_01["Access switch"]
      BR_CLIENT_01["Staff laptops"]
    end

    subgraph SG_VPC["Cloud VPC"]
      VPC_GW_01["VPN gateway"]
      VPC_BACKUP_01["Backup target - PLANNED"]
    end

    HQ_FW_01 edge_internet_hq_fw_data@<-->|"WAN"| INTERNET
    BR_FW_01 edge_internet_br_fw_data@<-->|"WAN"| INTERNET
    VPC_GW_01 edge_internet_vpc_gw_data@<-->|"WAN"| INTERNET

    HQ_PROXY_01 edge_hq_fw_proxy_data@<-->|"HTTPS"| HQ_FW_01
    HQ_CORE_SW_01 edge_hq_fw_core_data@<-->|"LAN transit"| HQ_FW_01
    HQ_PROXY_01 edge_hq_proxy_app_data@-->|"Upstream"| HQ_APP_01
    HQ_APP_01 edge_hq_core_app_data@<--> HQ_CORE_SW_01
    HQ_DB_01 edge_hq_app_db_data@<-->|"SQL"| HQ_APP_01
    HQ_ADMIN_01 edge_hq_admin_fw_management@-.->|"SSH"| HQ_FW_01
    HQ_ADMIN_01 edge_hq_admin_core_management@-.->|"SSH"| HQ_CORE_SW_01

    BR_CLIENT_01 edge_br_sw_client_data@<--> BR_SW_01
    BR_SW_01 edge_br_fw_sw_data@<-->|"LAN transit"| BR_FW_01

    BR_FW_01 edge_hq_br_ipsec@<-->|"IPsec, branch"| HQ_FW_01
    VPC_GW_01 edge_hq_vpc_ipsec@<-->|"IPsec, VPC"| HQ_FW_01
    VPC_BACKUP_01 edge_vpc_gw_backup_planned@---|"Planned"| VPC_GW_01
  end

  classDef nodeNetwork fill:#eff6ff,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
  classDef nodeServer fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeStorage fill:#f5f3ff,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
  classDef nodeOperator fill:#ecfeff,stroke:#0e7490,color:#164e63,stroke-width:2px
  classDef nodeExternal fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:2px
  classDef statePending stroke-dasharray:6 4
  classDef edgeData stroke:#64748b,stroke-width:2px
  classDef edgeEncrypted stroke:#2563eb,stroke-width:3px
  classDef edgeManagement stroke:#0e7490,stroke-width:2px
  classDef edgePlanned stroke:#b45309,stroke-width:2px,stroke-dasharray:6 4
  classDef groupCard fill:#ffffff,stroke:none
  classDef groupSite fill:#f8fafc,stroke:#64748b,stroke-width:1px
  classDef groupZone fill:#fefce8,stroke:#a16207,stroke-width:1px

  class HQ_FW_01,HQ_CORE_SW_01,BR_FW_01,BR_SW_01,VPC_GW_01 nodeNetwork
  class HQ_PROXY_01,HQ_APP_01,VPC_BACKUP_01 nodeServer
  class HQ_DB_01 nodeStorage
  class HQ_ADMIN_01,BR_CLIENT_01 nodeOperator
  class INTERNET nodeExternal
  class VPC_BACKUP_01 statePending
  class SG_CARD groupCard
  class SG_HQ,SG_BRANCH,SG_VPC groupSite
  class SG_HQ_DMZ groupZone
  class edge_internet_hq_fw_data,edge_internet_br_fw_data,edge_internet_vpc_gw_data edgeData
  class edge_hq_fw_proxy_data,edge_hq_fw_core_data,edge_hq_proxy_app_data edgeData
  class edge_hq_core_app_data,edge_hq_app_db_data,edge_br_fw_sw_data,edge_br_sw_client_data edgeData
  class edge_hq_br_ipsec,edge_hq_vpc_ipsec edgeEncrypted
  class edge_hq_admin_fw_management,edge_hq_admin_core_management edgeManagement
  class edge_vpc_gw_backup_planned edgePlanned
```

## 03 elk

```mermaid
---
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
---
%% systemd-style service lifecycle; RUNNING has two concurrent regions.
stateDiagram-v2
  state "Inactive" as SVC_INACTIVE
  state "Starting" as SVC_STARTING
  state "Stopping" as SVC_STOPPING
  state "Failed" as SVC_FAILED
  state "Running" as SG_RUNNING {
    state "Health: OK" as HEALTH_OK
    state "Health: degraded" as HEALTH_DEGRADED
    [*] --> HEALTH_OK
    HEALTH_OK --> HEALTH_DEGRADED: probe fails
    HEALTH_DEGRADED --> HEALTH_OK: probe passes
    --
    state "Load: normal" as LOAD_NORMAL
    state "Load: throttled" as LOAD_THROTTLED
    [*] --> LOAD_NORMAL
    LOAD_NORMAL --> LOAD_THROTTLED: queue over limit
    LOAD_THROTTLED --> LOAD_NORMAL: queue drained
  }

  [*] --> SVC_INACTIVE
  SVC_INACTIVE --> SVC_STARTING: start
  SVC_STARTING --> SG_RUNNING: ready
  SVC_STARTING --> SVC_FAILED: exit before ready
  SG_RUNNING --> SVC_STOPPING: stop
  SG_RUNNING --> SVC_FAILED: crash
  SVC_STOPPING --> SVC_INACTIVE: stopped
  SVC_FAILED --> SVC_STARTING: restart, backoff
  SVC_FAILED --> SVC_INACTIVE: reset-failed

  classDef stateError fill:#fef2f2,stroke:#dc2626,color:#7f1d1d
  classDef stateWarning fill:#fefce8,stroke:#a16207,color:#713f12
  class SVC_FAILED stateError
  class HEALTH_DEGRADED,LOAD_THROTTLED stateWarning
```

## 03 dagre

```mermaid
---
config:
  theme: base
  look: classic
  layout: dagre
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
---
%% systemd-style service lifecycle; RUNNING has two concurrent regions.
stateDiagram-v2
  state "Inactive" as SVC_INACTIVE
  state "Starting" as SVC_STARTING
  state "Stopping" as SVC_STOPPING
  state "Failed" as SVC_FAILED
  state "Running" as SG_RUNNING {
    state "Health: OK" as HEALTH_OK
    state "Health: degraded" as HEALTH_DEGRADED
    [*] --> HEALTH_OK
    HEALTH_OK --> HEALTH_DEGRADED: probe fails
    HEALTH_DEGRADED --> HEALTH_OK: probe passes
    --
    state "Load: normal" as LOAD_NORMAL
    state "Load: throttled" as LOAD_THROTTLED
    [*] --> LOAD_NORMAL
    LOAD_NORMAL --> LOAD_THROTTLED: queue over limit
    LOAD_THROTTLED --> LOAD_NORMAL: queue drained
  }

  [*] --> SVC_INACTIVE
  SVC_INACTIVE --> SVC_STARTING: start
  SVC_STARTING --> SG_RUNNING: ready
  SVC_STARTING --> SVC_FAILED: exit before ready
  SG_RUNNING --> SVC_STOPPING: stop
  SG_RUNNING --> SVC_FAILED: crash
  SVC_STOPPING --> SVC_INACTIVE: stopped
  SVC_FAILED --> SVC_STARTING: restart, backoff
  SVC_FAILED --> SVC_INACTIVE: reset-failed

  classDef stateError fill:#fef2f2,stroke:#dc2626,color:#7f1d1d
  classDef stateWarning fill:#fefce8,stroke:#a16207,color:#713f12
  class SVC_FAILED stateError
  class HEALTH_DEGRADED,LOAD_THROTTLED stateWarning
```

## 05 elk

```mermaid
---
config:
  theme: base
  look: classic
  layout: elk
  # Opaque relationship labels for dark host pages (default is translucent gray).
  themeCSS: ".labelBkg, .edgeLabel { background-color: white; }"
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eff6ff"
    mainBkg: "#eff6ff"
    nodeBorder: "#2563eb"
    primaryTextColor: "#0f172a"
    textColor: "#0f172a"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    attributeBackgroundColorOdd: "#ffffff"
    attributeBackgroundColorEven: "#f1f5f9"
---
%% Asset inventory: sites hold racks, racks hold hosts, hosts run services.
erDiagram
  SITE ||--o{ RACK : contains
  RACK ||--o{ HOST : mounts
  HOST ||--o{ SERVICE : runs
  HOST }o--o{ VLAN : "member of"
  SERVICE }o--|| OWNER_TEAM : "owned by"
  SITE {
    string site_code PK
    string city
  }
  RACK {
    string rack_id PK
    string site_code FK
  }
  HOST {
    string hostname PK
    string rack_id FK
    string os_release
  }
  SERVICE {
    string service_id PK
    string hostname FK
    int port
  }
  VLAN {
    int vlan_id PK
    string purpose
  }
  OWNER_TEAM {
    string team_id PK
    string on_call
  }
```

## 05 dagre

```mermaid
---
config:
  theme: base
  look: classic
  layout: dagre
  # Opaque relationship labels for dark host pages (default is translucent gray).
  themeCSS: ".labelBkg, .edgeLabel { background-color: white; }"
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eff6ff"
    mainBkg: "#eff6ff"
    nodeBorder: "#2563eb"
    primaryTextColor: "#0f172a"
    textColor: "#0f172a"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    attributeBackgroundColorOdd: "#ffffff"
    attributeBackgroundColorEven: "#f1f5f9"
---
%% Asset inventory: sites hold racks, racks hold hosts, hosts run services.
erDiagram
  SITE ||--o{ RACK : contains
  RACK ||--o{ HOST : mounts
  HOST ||--o{ SERVICE : runs
  HOST }o--o{ VLAN : "member of"
  SERVICE }o--|| OWNER_TEAM : "owned by"
  SITE {
    string site_code PK
    string city
  }
  RACK {
    string rack_id PK
    string site_code FK
  }
  HOST {
    string hostname PK
    string rack_id FK
    string os_release
  }
  SERVICE {
    string service_id PK
    string hostname FK
    int port
  }
  VLAN {
    int vlan_id PK
    string purpose
  }
  OWNER_TEAM {
    string team_id PK
    string on_call
  }
```

## 06 elk

```mermaid
---
config:
  theme: base
  look: classic
  layout: elk
  themeCSS: ".edgeTerminals .edgeLabel p { background-color: white; color: #0f172a; }"
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eef2ff"
    mainBkg: "#eef2ff"
    nodeBorder: "#64748b"
    primaryTextColor: "#0f172a"
    textColor: "#0f172a"
    lineColor: "#64748b"
---
%% Backup jobs, their targets, schedules, and retention policies.
classDiagram
  class BACKUP_JOB["Backup job"] {
    +string name
    +run()
  }
  class SCHEDULE["Schedule"]
  class RETENTION["Retention policy"]
  class TARGET["Target"]
  class DISK_TARGET["Disk target"]
  class OBJECT_TARGET["Object store target"]
  class TAPE_TARGET["Tape target"]
  class SNAPSHOT["Snapshot"]

  BACKUP_JOB --> "1" SCHEDULE : runs on
  BACKUP_JOB --> "1" RETENTION : keeps by
  BACKUP_JOB --> "1..*" TARGET : writes to
  BACKUP_JOB *-- "0..*" SNAPSHOT : produces
  TARGET <|-- DISK_TARGET
  TARGET <|-- OBJECT_TARGET
  TARGET <|-- TAPE_TARGET
  SNAPSHOT --> "1" TARGET : stored on
```

## 06 dagre

```mermaid
---
config:
  theme: base
  look: classic
  layout: dagre
  themeCSS: ".edgeTerminals .edgeLabel p { background-color: white; color: #0f172a; }"
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eef2ff"
    mainBkg: "#eef2ff"
    nodeBorder: "#64748b"
    primaryTextColor: "#0f172a"
    textColor: "#0f172a"
    lineColor: "#64748b"
---
%% Backup jobs, their targets, schedules, and retention policies.
classDiagram
  class BACKUP_JOB["Backup job"] {
    +string name
    +run()
  }
  class SCHEDULE["Schedule"]
  class RETENTION["Retention policy"]
  class TARGET["Target"]
  class DISK_TARGET["Disk target"]
  class OBJECT_TARGET["Object store target"]
  class TAPE_TARGET["Tape target"]
  class SNAPSHOT["Snapshot"]

  BACKUP_JOB --> "1" SCHEDULE : runs on
  BACKUP_JOB --> "1" RETENTION : keeps by
  BACKUP_JOB --> "1..*" TARGET : writes to
  BACKUP_JOB *-- "0..*" SNAPSHOT : produces
  TARGET <|-- DISK_TARGET
  TARGET <|-- OBJECT_TARGET
  TARGET <|-- TAPE_TARGET
  SNAPSHOT --> "1" TARGET : stored on
```

## 07 elk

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

## 07 dagre

```mermaid
---
# Light default palette from r1.1.2. Export on white.
config:
  theme: base
  look: classic
  layout: dagre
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
