# Home-lab monitoring (new diagram)

Tests a second hub, after 09, under ELK and the dagre fallback: one metrics store with a two-way exchange to each of three scraped hosts, and the failure path drawn as edges, not nodes. Exercises MMD-LAYOUT-01, MMD-LAYOUT-07 to 09, MMD-REL-02, MMD-REL-03, MMD-REL-07, and MMD-STY-05 to 06.

```mermaid
---
# Light default palette from the r2.0.0 flowchart template. Export on white.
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
%% Home-lab monitoring: the operator reads Grafana; Grafana queries Prometheus;
%% only Prometheus scrapes the three hosts. A host that stops answering is
%% marked down, and Grafana's alert rule notifies the operator. Evaluation
%% topology, not a real site.
flowchart TB
  subgraph SG_CARD[" "]
    direction TB

    %% Monitoring: the operator and the two services on the monitoring VM.
    subgraph SG_MON["Home-lab monitoring"]
      MON_OPERATOR_01["Operator"]
      MON_GRAFANA_01["Dashboards and alerts: Grafana"]
      MON_PROM_01["Metrics store: Prometheus"]
    end

    %% Untitled (MMD-LAYOUT-09): every edge enters it from Prometheus above.
    %% The labels say each node is a scraped host.
    subgraph SG_HOSTS[" "]
      HOST_PVE_01["Host: pve1, node_exporter"]
      HOST_PVE_02["Host: pve2, node_exporter"]
      HOST_NAS_01["Host: nas1, node_exporter"]
    end

    subgraph SG_LEGEND["Node roles"]
      direction TB
      LEGEND_OPERATOR["Operator"]
      LEGEND_DASHBOARD["Dashboards and alerts"]
      LEGEND_METRICS["Metrics store"]
      LEGEND_HOST["Scraped host"]
    end

    %% 1. Normal path: one two-way exchange per pair.
    %% Prometheus pulls from each host; the hosts never talk to each other.
    MON_OPERATOR_01 edge_operator_grafana_view@<-->|"open dashboard / panels"| MON_GRAFANA_01
    MON_GRAFANA_01 edge_grafana_prom_query@<-->|"PromQL query / series"| MON_PROM_01
    MON_PROM_01 edge_prom_pve1_scrape@<-->|"scrape :9100 every 15 s / pve1 samples"| HOST_PVE_01
    MON_PROM_01 edge_prom_pve2_scrape@<-->|"scrape :9100 every 15 s / pve2 samples"| HOST_PVE_02
    MON_PROM_01 edge_prom_nas1_scrape@<-->|"scrape :9100 every 15 s / nas1 samples"| HOST_NAS_01

    %% 2. Failure path: one-way, drawn apart from the normal path.
    %% A scrape that times out sets up to 0; Grafana's rule fires on it.
    MON_PROM_01 edge_prom_grafana_down@-->|"scrape timeout: up == 0"| MON_GRAFANA_01
    MON_GRAFANA_01 edge_grafana_operator_alert@-->|"alert: host down"| MON_OPERATOR_01
  end

  classDef nodeOperator fill:#ecfeff,stroke:#0e7490,color:#164e63,stroke-width:2px
  classDef nodeDashboard fill:#eff6ff,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
  classDef nodeMetrics fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeHost fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:2px
  classDef edgeData stroke:#64748b,stroke-width:2px
  classDef edgeFailure stroke:#dc2626,stroke-width:2px,stroke-dasharray:6 4
  classDef groupCard fill:#ffffff,stroke:none
  classDef groupSite fill:#f8fafc,stroke:#64748b,stroke-width:1px
  classDef groupLegend fill:#ffffff,stroke:#64748b,stroke-width:1px

  class MON_OPERATOR_01 nodeOperator
  class MON_GRAFANA_01 nodeDashboard
  class MON_PROM_01 nodeMetrics
  class HOST_PVE_01,HOST_PVE_02,HOST_NAS_01 nodeHost
  class SG_CARD groupCard
  class SG_MON,SG_HOSTS groupSite
  class LEGEND_OPERATOR nodeOperator
  class LEGEND_DASHBOARD nodeDashboard
  class LEGEND_METRICS nodeMetrics
  class LEGEND_HOST nodeHost
  class SG_LEGEND groupLegend

  class edge_operator_grafana_view,edge_grafana_prom_query edgeData
  class edge_prom_pve1_scrape,edge_prom_pve2_scrape,edge_prom_nas1_scrape edgeData
  class edge_prom_grafana_down,edge_grafana_operator_alert edgeFailure
```

**Legend:** solid two-way arrows are one request and its reply; Prometheus
scrapes each host's `node_exporter` on port 9100. Red dashed arrows are the
failure path: a scrape that times out sets `up` to 0 for that host, and
Grafana's alert rule notifies the operator.
