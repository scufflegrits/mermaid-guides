# Class self-composition with a label

A labeled self-composition is one edge with one end: it must not count as a
repeated label (outside review 02). The fixture has no front matter, so it
raises MMD-FM-01.

<!-- expect: MMD-FM-01 -->

<!-- forbid: MMD-REL-07 -->

```mermaid
classDiagram
  ROUTE "1" *-- "0..*" ROUTE : owns children
  ROUTE "1..*" --> "1" RECEIVER : sends to
```
