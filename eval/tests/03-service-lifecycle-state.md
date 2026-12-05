# Service lifecycle (state diagram)

Tests a state diagram under ELK: a composite with parallel regions, failure paths, status classes, and the white card. Exercises MMD-LAYOUT-01 and 04, MMD-TYPE-04, and MMD-STY-05; fails on Mermaid 11 without ELK by design.

```mermaid
---
config:
  theme: base
  look: classic
  layout: elk
  themeCSS: ".groupCard rect.outer { stroke: none; fill: #ffffff; }"
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eff6ff"
    primaryTextColor: "#0f172a"
    primaryBorderColor: "#2563eb"
    secondaryColor: "#f1f5f9"
    tertiaryColor: "#f8fafc"
    mainBkg: "#eff6ff"
    nodeBorder: "#2563eb"
    textColor: "#0f172a"
    titleColor: "#0f172a"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    clusterBkg: "#f8fafc"
    clusterBorder: "#64748b"
    noteBkgColor: "#fefce8"
    noteTextColor: "#0f172a"
    noteBorderColor: "#a16207"
---
%% systemd-style service lifecycle; RUNNING has two concurrent regions.
stateDiagram-v2
  %% White card behind everything, so the diagram reads on a dark page (MMD-STY-05).
  state " " as SG_CARD {
    state " " as SG_BODY {
      state "Inactive" as SVC_INACTIVE
      state "Starting" as SVC_STARTING
      state "Stopping" as SVC_STOPPING
      state "Failed" as SVC_FAILED
      state "Running" as SG_RUNNING {
        state "Health: OK" as HEALTH_OK
        state "Health: degraded" as HEALTH_DEGRADED
        [*] --> HEALTH_OK
        HEALTH_OK --> HEALTH_DEGRADED: probe fails
        HEALTH_DEGRADED --> HEALTH_OK: probe passes
        --
        state "Load: normal" as LOAD_NORMAL
        state "Load: throttled" as LOAD_THROTTLED
        [*] --> LOAD_NORMAL
        LOAD_NORMAL --> LOAD_THROTTLED: queue over limit
        LOAD_THROTTLED --> LOAD_NORMAL: queue drained
      }

      [*] --> SVC_INACTIVE
      SVC_INACTIVE --> SVC_STARTING: start
      SVC_STARTING --> SG_RUNNING: ready
      SVC_STARTING --> SVC_FAILED: exit before ready
      SG_RUNNING --> SVC_STOPPING: stop
      SG_RUNNING --> SVC_FAILED: crash
      SVC_STOPPING --> SVC_INACTIVE: stopped
      SVC_FAILED --> SVC_STARTING: restart, backoff
      SVC_FAILED --> SVC_INACTIVE: reset-failed
    }
  }

  classDef stateError fill:#fef2f2,stroke:#dc2626,color:#7f1d1d
  classDef stateWarning fill:#fefce8,stroke:#a16207,color:#713f12
  classDef groupCard fill:#ffffff,stroke:none
  class SVC_FAILED stateError
  class HEALTH_DEGRADED,LOAD_THROTTLED stateWarning
  class SG_CARD,SG_BODY groupCard
```
