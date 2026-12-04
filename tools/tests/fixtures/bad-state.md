# Bad state diagram

<!-- expect: MMD-FM-04 MMD-LAYOUT-01 MMD-ID-01 MMD-ID-02 MMD-TYPE-04 MMD-STY-05 MMD-SRC-06 -->

```mermaid
---
config:
  theme: base
  look: classic
---
stateDiagram-v2
  state "Idle" as idle_state
  state "Busy" as BusyGroup {
    state "Working" as WORKING
  [*] --> idle_state
  idle_state --> UNDECLARED: go
```
