# Asset inventory (ER diagram)

Evaluation diagrams for r1.1.2: ER with and without the Mermaid 11.17+ `subgraph`
card.

## Without subgraph (works on older hosts)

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
    mainBkg: "#eff6ff"
    nodeBorder: "#2563eb"
    primaryTextColor: "#0f172a"
    textColor: "#0f172a"
    lineColor: "#64748b"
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

## With subgraph card (Mermaid 11.17.0+)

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
    mainBkg: "#eff6ff"
    nodeBorder: "#2563eb"
    primaryTextColor: "#0f172a"
    textColor: "#0f172a"
    lineColor: "#64748b"
    clusterBkg: "#ffffff"
    clusterBorder: "#ffffff"
    attributeBackgroundColorOdd: "#ffffff"
    attributeBackgroundColorEven: "#f1f5f9"
---
%% ER subgraph needs Mermaid 11.17.0+.
erDiagram
  subgraph SG_CARD[" "]
    SITE ||--o{ RACK : contains
    RACK ||--o{ HOST : mounts
    HOST ||--o{ SERVICE : runs
    SITE {
      string site_code PK
    }
    RACK {
      string rack_id PK
    }
    HOST {
      string hostname PK
    }
    SERVICE {
      string service_id PK
    }
  end
```
