# Three-site network with DMZ

**r1.1.4:** copied from `../eval-r1.1.3/01-three-site-network.md` and rewritten to r1.1.4: layout: elk; otherwise unchanged.

Evaluation diagram for mermaid-best-practices r1.1.3: flowchart TB, three site
subgraphs plus a DMZ, cross-group edges, a management path, a planned link, and an
in-diagram legend.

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

**Legend:** thick blue lines are IPsec tunnels; dotted lines are management
sessions from the admin workstation; the dashed line is a planned attachment.
