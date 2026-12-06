# State self-transition, top to bottom, under ELK

Top to bottom, ELK draws the loop as an 11 by 5 px stub (MMD-LAYOUT-14).

<!-- expect: MMD-LAYOUT-14 -->

```mermaid
---
config:
  theme: base
  layout: elk
---
stateDiagram-v2
  state "Stopping" as SVC_STOPPING
  [*] --> SVC_STOPPING
  SVC_STOPPING --> SVC_STOPPING: timeout, SIGKILL
```
