# Home-lab asset inventory, under ELK (variant)

Variant of 15 with `layout: elk` instead of `layout: dagre` and no other change. In review 01, ELK's render of an earlier draft was clean by every count but a relationship label covered part of an optionality marker; compared with 15 for that evidence. Exercises MMD-LAYOUT-03 and MMD-TYPE-01.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  # The variant's one change: ELK instead of dagre.
  layout: elk
  # Opaque relationship labels on dark pages (the default is translucent gray).
  themeCSS: ".labelBkg, .edgeLabel { background-color: white; }"
  # Give vertical relationship labels room between the cardinality markers.
  er:
    rankSpacing: 85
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
%% Inventory schema, including devices without racks.
erDiagram
  %% The ER white card needs Mermaid 11.17.0 or later.
  subgraph SG_CARD[" "]
    %% The card repeats the direction, or dagre draws left to right (MMD-LAYOUT-06).
    direction TB
    %% Each dependent has its own primary key, so these are non-identifying links.
    SITE ||..|{ RACK : "contains"
    RACK |o..o{ DEVICE : "holds"
    DEVICE ||..|{ NETWORK_INTERFACE : "has"
    NETWORK_INTERFACE ||..o{ IP_ADDRESS : "carries"
    VLAN ||..o{ IP_ADDRESS : "contains"

    %% Keys come first. DEVICE.rack_id is nullable for unracked devices.
    SITE {
      string site_code PK
      string city
    }
    RACK {
      string rack_id PK
      string site_code FK
      string label
    }
    DEVICE {
      string device_id PK
      string rack_id FK "Nullable"
      string hostname
      string serial_number
    }
    NETWORK_INTERFACE {
      string interface_id PK
      string device_id FK
      string interface_name
    }
    IP_ADDRESS {
      string assignment_id PK
      string interface_id FK
      int vlan_id FK
      string address
    }
    VLAN {
      int vlan_id PK
      string purpose
    }
  end

  %% Card style and assignment.
  classDef groupCard fill:#ffffff,stroke:none
  class SG_CARD groupCard
```

**Legend.** A circle means zero is allowed, a bar means one, and a crow's foot means many. Dashed lines show relationships whose parent keys are outside the dependent's primary key.
