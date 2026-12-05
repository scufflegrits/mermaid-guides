# Service lifecycle (state diagram)

Variant of 03 for hosts that run Mermaid 11 without ELK: `layout: dagre`, with Running drawn as a simple state so no transition runs through a composite. Exercises MMD-LAYOUT-03 and 04 and MMD-STY-05.

```mermaid
---
config:
  theme: base
  look: classic
  # dagre, not ELK: this variant must render on Mermaid 11 hosts without
  # ELK, where a state diagram with layout: elk fails (MMD-LAYOUT-04).
  layout: dagre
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
%% systemd-style service lifecycle; Running's regions belong in a detail diagram.
stateDiagram-v2
  %% White card behind everything, so the diagram reads on a dark page (MMD-STY-05).
  state " " as SG_CARD {
    state "Inactive" as SVC_INACTIVE
    state "Starting" as SVC_STARTING
    state "Stopping" as SVC_STOPPING
    state "Failed" as SVC_FAILED
    state "Running<br/>(see detail diagram)" as SVC_RUNNING

    [*] --> SVC_INACTIVE
    SVC_INACTIVE --> SVC_STARTING: start
    SVC_STARTING --> SVC_RUNNING: ready
    SVC_STARTING --> SVC_FAILED: exit before ready
    SVC_RUNNING --> SVC_STOPPING: stop
    SVC_RUNNING --> SVC_FAILED: crash
    SVC_STOPPING --> SVC_INACTIVE: stopped
    SVC_FAILED --> SVC_STARTING: restart, backoff
    SVC_FAILED --> SVC_INACTIVE: reset-failed
  }

  classDef stateError fill:#fef2f2,stroke:#dc2626,color:#7f1d1d
  classDef stateWarning fill:#fefce8,stroke:#a16207,color:#713f12
  classDef groupCard fill:#ffffff,stroke:none
  class SVC_FAILED stateError
  class SG_CARD groupCard
```
