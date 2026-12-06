# Patch rollout card overflow (variant)

Rendering reproduction only. The long Ring 0 pull label is deliberately restored to demonstrate card overflow; scheduler and gate wording is an example assumption.

A scheduler rolls out a mirrored patch through three rings with health checks and a pause path.

```mermaid
---
# Explicit class colors at the bottom supplement the theme; changing only
# the theme will not recolor those classes. Light default: export on white.
# Dark canvas only on request: MMD-STY-03.
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the selector/shape contract; Mermaid 12 defaults to neo.
  look: classic
  # ELK is the default; also check a dagre copy, which Mermaid 11 hosts
  # without ELK draw instead. No curve is set: ELK ignores it.
  layout: elk
  # Hex colors are quoted: an unquoted # starts a YAML comment.
  # Set every variable the diagram relies on: hosts such as VS Code pass their
  # own theme colors, and front matter overrides only the keys it names.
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
  flowchart:
    nodeSpacing: 35
    rankSpacing: 55
---
%% Rollout order and shared health decisions.
flowchart TB
  subgraph SG_CARD[" "]
    direction TB
    subgraph SG_BODY[" "]
      direction TB
    PATCH_01["Published patch"]
    MIRROR_01[("Internal mirror")]
    SCHEDULER_01["Scheduler"]
    RING_ZERO["Ring 0<br/>Lab hosts"]
    RING_ONE["Ring 1<br/>Internal services"]
    RING_TWO["Ring 2<br/>Customer services"]
    MONITOR_01["Monitoring"]
    GATE_01{"Health gate"}
    TICKET_01[("Ticket queue<br/>Paused rollout")]
    OPERATOR_01["Operator"]
    PATCH_01 -->|"Published and stored"| MIRROR_01
    SCHEDULER_01 -->|"Deploy first"| RING_ZERO
    RING_ZERO -->|"Ring 0 pulls the published patch from the internal mirror"| MIRROR_01
    RING_ONE -->|"Pull Ring 1 packages"| MIRROR_01
    RING_TWO -->|"Pull Ring 2 packages"| MIRROR_01
    RING_ZERO -->|"Report Ring 0"| MONITOR_01
    RING_ONE -->|"Report Ring 1"| MONITOR_01
    RING_TWO -->|"Report Ring 2"| MONITOR_01
    MONITOR_01 -->|"Error rate"| GATE_01
    GATE_01 -->|"Scheduler deploys Ring 1 after 24 hours and rate below threshold"| RING_ONE
    GATE_01 -->|"Scheduler deploys Ring 2 after Ring 1 rate below threshold"| RING_TWO
    GATE_01 -->|"Otherwise pause and open ticket"| TICKET_01
    TICKET_01 -->|"Operator resumes from ticket"| OPERATOR_01
    OPERATOR_01 -->|"Resume rollout"| SCHEDULER_01
    end
  end
  classDef nodeServer fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeStorage fill:#f5f3ff,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
  classDef nodeOperator fill:#ecfeff,stroke:#0e7490,color:#164e63,stroke-width:2px
  classDef groupCard fill:#ffffff,stroke:none
  class PATCH_01,SCHEDULER_01,RING_ZERO,RING_ONE,RING_TWO,MONITOR_01,GATE_01 nodeServer
  class MIRROR_01,TICKET_01 nodeStorage
  class OPERATOR_01 nodeOperator
  class SG_CARD,SG_BODY groupCard
```

**Legend.** Solid arrows show the labeled flow. Green shapes show rollout components, purple cylinders show stores, and the cyan box is the operator. The scheduler carries out each deployment after its applicable gate passes.
