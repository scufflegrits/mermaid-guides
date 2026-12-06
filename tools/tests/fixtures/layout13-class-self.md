# Class composition with itself under ELK

ELK draws a composition or aggregation self-relationship with its diamond
pointing away from the class, so the loop looks unattached (13 of 13 measured).
A class diagram with one uses dagre (MMD-LAYOUT-13).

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
