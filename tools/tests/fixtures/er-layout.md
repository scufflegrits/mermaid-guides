# ER diagram on ELK with no reason and no card direction

ER diagrams default to dagre (MMD-LAYOUT-01); ELK needs a reason (MMD-LAYOUT-03),
and the card must repeat the direction (MMD-LAYOUT-06).

<!-- expect: MMD-LAYOUT-03 MMD-LAYOUT-06 -->

```mermaid
---
config:
  theme: base
  look: classic
  layout: elk
---
erDiagram
  subgraph SG_CARD[" "]
    SITE ||--o{ RACK : "contains"
  end
  classDef groupCard fill:#ffffff,stroke:none
  class SG_CARD groupCard
```
