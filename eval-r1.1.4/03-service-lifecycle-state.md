# Service lifecycle (state diagram)

**r1.1.4:** copied from `../eval-r1.1.3/03-service-lifecycle-state.md` and rewritten to r1.1.4: layout: elk, with the Running composite kept: ELK routed around it on GitHub, so the dagre split (r1.1.3 variant 03g) is not used.

Evaluation diagram for r1.1.3: `stateDiagram-v2` with descriptive IDs, a composite
state, parallel regions with `--`, failure states, and a status class.

```mermaid
---
config:
  theme: base
  look: classic
  layout: elk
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

  classDef stateError fill:#fef2f2,stroke:#dc2626,color:#7f1d1d
  classDef stateWarning fill:#fefce8,stroke:#a16207,color:#713f12
  class SVC_FAILED stateError
  class HEALTH_DEGRADED,LOAD_THROTTLED stateWarning
```
