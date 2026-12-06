# State self-transition in a parallel region, under ELK

Inside a parallel region no direction kept the loop, so the diagram uses dagre (MMD-LAYOUT-14).

<!-- expect: MMD-LAYOUT-14 -->

```mermaid
---
config:
  theme: base
  layout: elk
---
stateDiagram-v2
  state "Running" as SG_RUNNING {
    direction LR
    state "Load: normal" as LOAD_NORMAL
    [*] --> LOAD_NORMAL
    LOAD_NORMAL --> LOAD_NORMAL: sample
    --
    state "Health: OK" as HEALTH_OK
    [*] --> HEALTH_OK
  }
  [*] --> SG_RUNNING
```
