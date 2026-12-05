# Home-lab DNS resolution, failures as nodes (variant)

Variant of 09 with the failure replies drawn as outcome nodes instead of edges, and no other change: the blocked reply and SERVFAIL are nodes in the home-lab group, reached by edges from Pi-hole and Unbound. Compared with 09 under the dagre fallback for the hub-and-outcome evidence. Exercises MMD-LAYOUT-01 and MMD-LAYOUT-08.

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
%% Home-lab DNS: the client asks only Pi-hole; Pi-hole answers blocked names
%% itself and forwards the rest to Unbound; only Unbound queries the root, TLD,
%% and authoritative servers. Evaluation topology, not a real site.
flowchart TB
  subgraph SG_CARD[" "]
    direction TB

    %% Home lab: everything the lab owns. Edges inside it stay inside it.
    subgraph SG_HOMELAB["Home lab"]
      LAB_CLIENT_01["Client"]
      LAB_PIHOLE_01["Local resolver: Pi-hole"]
      LAB_UNBOUND_01["Recursive resolver: Unbound"]
      LAB_BLOCKED_01["Blocked: Pi-hole answers 0.0.0.0"]
      LAB_SERVFAIL_01["SERVFAIL after upstream timeout"]
    end

    %% Untitled (MMD-LAYOUT-09): every edge enters it from Unbound above, so a
    %% title would sit in their path. The labels say the servers are public.
    subgraph SG_PUBLIC[" "]
      PUB_ROOT_01["Public: root server"]
      PUB_TLD_01["Public: .com TLD server"]
      PUB_AUTH_01["Public: authoritative server<br/>for example.com"]
    end

    subgraph SG_LEGEND["Node roles"]
      direction TB
      LEGEND_CLIENT["Client"]
      LEGEND_LOCAL["Local resolver"]
      LEGEND_RECURSIVE["Recursive resolver"]
      LEGEND_PUBLIC["Public DNS server"]
      LEGEND_FAILURE["Failure reply"]
    end

    %% 1. Resolution path: one two-way exchange per pair, numbered in order.
    %% Unbound talks to each public server once; the public servers never talk
    %% to each other.
    LAB_CLIENT_01 edge_client_pihole_query@<-->|"1 query / 10 answer"| LAB_PIHOLE_01
    LAB_PIHOLE_01 edge_pihole_unbound_forward@<-->|"2 forward if not blocked / 9 answer"| LAB_UNBOUND_01
    LAB_UNBOUND_01 edge_unbound_root_query@<-->|"3 query / 4 referral to .com"| PUB_ROOT_01
    LAB_UNBOUND_01 edge_unbound_tld_query@<-->|"5 query / 6 referral to example.com"| PUB_TLD_01
    LAB_UNBOUND_01 edge_unbound_auth_query@<-->|"7 query / 8 A record"| PUB_AUTH_01

    %% 2. Failure paths as outcome nodes (the variant's one change from 09).
    %% A blocked name is answered by Pi-hole and never reaches Unbound.
    LAB_PIHOLE_01 edge_pihole_blocked@-->|"blocked name, not forwarded"| LAB_BLOCKED_01
    LAB_BLOCKED_01 edge_blocked_client@-->|"0.0.0.0 reply"| LAB_CLIENT_01
    %% An upstream timeout ends in SERVFAIL, relayed back through Pi-hole.
    LAB_UNBOUND_01 edge_unbound_servfail@-->|"upstream timeout"| LAB_SERVFAIL_01
    LAB_SERVFAIL_01 edge_servfail_pihole@-->|"SERVFAIL to Pi-hole"| LAB_PIHOLE_01
    LAB_PIHOLE_01 edge_pihole_client_servfail@-->|"SERVFAIL relayed"| LAB_CLIENT_01
  end

  classDef nodeClient fill:#ecfeff,stroke:#0e7490,color:#164e63,stroke-width:2px
  classDef nodeLocalResolver fill:#eff6ff,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
  classDef nodeRecursiveResolver fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeExternal fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:2px
  classDef stateError fill:#fef2f2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
  classDef edgeData stroke:#64748b,stroke-width:2px
  classDef edgeFailure stroke:#dc2626,stroke-width:2px,stroke-dasharray:6 4
  classDef groupCard fill:#ffffff,stroke:none
  classDef groupSite fill:#f8fafc,stroke:#64748b,stroke-width:1px
  classDef groupLegend fill:#ffffff,stroke:#64748b,stroke-width:1px

  class LAB_CLIENT_01 nodeClient
  class LAB_PIHOLE_01 nodeLocalResolver
  class LAB_UNBOUND_01 nodeRecursiveResolver
  class PUB_ROOT_01,PUB_TLD_01,PUB_AUTH_01 nodeExternal
  class LAB_BLOCKED_01,LAB_SERVFAIL_01 stateError
  class SG_CARD groupCard
  class SG_HOMELAB,SG_PUBLIC groupSite
  class LEGEND_CLIENT nodeClient
  class LEGEND_LOCAL nodeLocalResolver
  class LEGEND_RECURSIVE nodeRecursiveResolver
  class LEGEND_PUBLIC nodeExternal
  class LEGEND_FAILURE stateError
  class SG_LEGEND groupLegend

  class edge_client_pihole_query,edge_pihole_unbound_forward edgeData
  class edge_unbound_root_query,edge_unbound_tld_query,edge_unbound_auth_query edgeData
  class edge_pihole_blocked,edge_blocked_client,edge_unbound_servfail edgeFailure
  class edge_servfail_pihole,edge_pihole_client_servfail edgeFailure
```

**Legend:** solid two-way arrows are one query and its reply, numbered in the
order a successful lookup takes. Red boxes are failure replies, reached by red
dashed arrows: a blocked name answered by Pi-hole itself, and SERVFAIL after an
upstream timeout, relayed by Unbound and then Pi-hole. Only the authoritative server returns the record;
the root and TLD servers return referrals.
