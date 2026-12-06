# Class aggregation with itself, written right to left, under ELK

The diamond may sit on either end of the arrow; `--o` is an aggregation too
(MMD-LAYOUT-13).

<!-- expect: MMD-LAYOUT-13 -->

```mermaid
---
config:
  theme: base
  look: classic
  layout: elk
---
classDiagram
  SCHEDULER "0..*" --o "0..1" SCHEDULER : delegates to
```
