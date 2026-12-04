# State template with a wrapper composite

r2.0.0 background test: the `state` template with a white card.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  # ELK routes transitions around composites. It fails on Mermaid 11 hosts
  # without ELK; if the diagram must render there, see MMD-LAYOUT-04.
  layout: elk
  # Full light set: a state diagram has no white card, so these colors and the
  # white edge-label background keep it readable on a dark page.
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
%% Service lifecycle. Running has two regions that change independently:
%% health and load. Replace with the states the real system has.
stateDiagram-v2
  state " " as SG_CARD {
    %% 1. States: an uppercase ID and a quoted label, declared once.
    state "Inactive" as SVC_INACTIVE
    state "Starting" as SVC_STARTING
    state "Stopping" as SVC_STOPPING
    state "Failed" as SVC_FAILED

    %% 2. A composite is named like a subgraph. Parallel regions go inside one
    %% composite, separated by --. Never aim an outside transition at a state
    %% inside it; aim it at the composite (MMD-TYPE-04).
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

    %% 3. Transitions, happy path first, then failure paths. Label each with its
    %% trigger; no two neighboring transitions share a label.
    [*] --> SVC_INACTIVE
    SVC_INACTIVE --> SVC_STARTING: start
    SVC_STARTING --> SG_RUNNING: ready
    SG_RUNNING --> SVC_STOPPING: stop
    SVC_STOPPING --> SVC_INACTIVE: stopped
    SVC_STARTING --> SVC_FAILED: exit before ready
    SG_RUNNING --> SVC_FAILED: crash
    SVC_FAILED --> SVC_STARTING: restart, backoff
    SVC_FAILED --> SVC_INACTIVE: reset-failed
  }

  %% 4. Status classes only; the theme colors every other state.
  classDef stateError fill:#fef2f2,stroke:#dc2626,color:#7f1d1d
  classDef stateWarning fill:#fefce8,stroke:#a16207,color:#713f12

  %% 5. Assignments.
  class SVC_FAILED stateError
  class HEALTH_DEGRADED,LOAD_THROTTLED stateWarning
  classDef groupCard fill:#ffffff,stroke:none
  class SG_CARD groupCard
```
