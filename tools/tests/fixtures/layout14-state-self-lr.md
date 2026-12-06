# State self-transition in a left-to-right composite, under ELK

The composite that holds the state is laid out left to right, so ELK draws the loop (MMD-LAYOUT-14). Direction on an outer block would not count.

<!-- expect: MMD-FM-04 -->
<!-- forbid: MMD-LAYOUT-14 -->

```mermaid
---
config:
  theme: base
  layout: elk
---
stateDiagram-v2
  state "Stop" as SG_STOP {
    direction LR
    state "Stopping" as SVC_STOPPING
    [*] --> SVC_STOPPING
    SVC_STOPPING --> SVC_STOPPING: timeout, SIGKILL
  }
  [*] --> SG_STOP
```
