# Asset inventory (ER diagram)

**r1.1.4:** copied from `../eval-r1.1.3/05-inventory-er.md` and rewritten to r1.1.4: layout: elk; otherwise unchanged.

Evaluation diagrams for r1.1.3: ER with and without the Mermaid 11.17+ `subgraph`
card.

## Without subgraph (works on older hosts)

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
