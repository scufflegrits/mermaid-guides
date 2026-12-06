# Class self-relationship under ELK

ELK draws a class self-relationship with its marker pointing away from the
class, so the loop looks unattached (outside review 02, and four more
diagrams). A class diagram with one uses dagre (MMD-LAYOUT-13).

<!-- expect: MMD-LAYOUT-13 -->

```mermaid
---
config:
  theme: base
  look: classic
  layout: elk
---
classDiagram
  ROUTE "1" *-- "0..*" ROUTE : owns children
```
