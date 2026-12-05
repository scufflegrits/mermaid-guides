# Asset inventory (ER diagram)

Tests an ER diagram under ELK: one-to-many and many-to-many relationships, keys, opaque relationship labels, and the white `subgraph` card. Exercises MMD-FM-04, MMD-TYPE-01, and MMD-STY-05; the card needs Mermaid 11.17.0 or later, so this fails on 11.16.1 by design.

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
    primaryBorderColor: "#2563eb"
    textColor: "#0f172a"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    attributeBackgroundColorOdd: "#ffffff"
    attributeBackgroundColorEven: "#f1f5f9"
---
%% Asset inventory: sites hold racks, racks hold hosts, hosts run services.
erDiagram
  %% White card behind everything; needs Mermaid 11.17.0 or later (MMD-TYPE-01).
  subgraph SG_CARD[" "]
    %% The card repeats the direction, or dagre draws left to right (MMD-LAYOUT-06).
    direction TB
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
  end

  classDef groupCard fill:#ffffff,stroke:none
  class SG_CARD groupCard
```
