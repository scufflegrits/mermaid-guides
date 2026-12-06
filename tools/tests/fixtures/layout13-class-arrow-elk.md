# Class association with itself under ELK

A self-relationship with no diamond (here a directed association) drew
attached under ELK in 13 of 13 diagrams, so the diamond requirement in
MMD-LAYOUT-13 does not apply. The render check still measures the loop, which
must be inspected for collapse.

<!-- expect: MMD-FM-04 -->
<!-- forbid: MMD-LAYOUT-13 -->

```mermaid
---
config:
  theme: base
  look: classic
  layout: elk
---
classDiagram
  DEVICE "0..*" --> "0..1" DEVICE : uplink
```
