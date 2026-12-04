# ER template with a subgraph card

r2.0.0 background test: the `er` template with a white card.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  layout: elk
  # Opaque relationship labels on dark pages (the default is translucent gray).
  themeCSS: ".labelBkg, .edgeLabel { background-color: white; }"
  # Full light set for entities, attribute rows, and relationship lines.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eff6ff"
    primaryTextColor: "#0f172a"
    primaryBorderColor: "#2563eb"
    mainBkg: "#eff6ff"
    nodeBorder: "#2563eb"
    textColor: "#0f172a"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    attributeBackgroundColorOdd: "#ffffff"
    attributeBackgroundColorEven: "#f1f5f9"
---
%% Asset inventory: sites hold racks, racks hold hosts, hosts run services.
%% Replace with the real schema.
erDiagram
  subgraph SG_CARD[" "]
    %% 1. Relationships, parent first, each labelled with a verb.
    SITE ||--o{ RACK : contains
    RACK ||--o{ HOST : mounts
    HOST ||--o{ SERVICE : runs
    HOST }o--o{ VLAN : "member of"
    SERVICE }o--|| OWNER_TEAM : "owned by"

    %% 2. Entities with their keys first.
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
