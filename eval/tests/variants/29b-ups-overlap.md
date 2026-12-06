# UPS power state fallback overlap (variant)s

Rendering reproduction only. Charging and Idle initial states and the guarded composite exit are example assumptions, not verified UPS requirements.

The UPS output mode, charger, and self-test evolve concurrently until a low battery shuts it down.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  # ELK routes transitions around composites. It fails on Mermaid 11 hosts
  # without ELK; if the diagram must render there, see MMD-LAYOUT-04.
  # Dagre renders the required self-loop in this diagram.
  layout: dagre
  # Full light set; hosts such as VS Code pass their own theme colors for any
  # key left out.
  # The card composites draw no border or title strip (MMD-STY-05).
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
%% The three regions run concurrently while output is active.
stateDiagram-v2
  state " " as SG_CARD {
    state " " as SG_BODY {
      state "Output active" as SG_OUTPUT {
        state "Online" as MODE_ONLINE
        state "On battery" as MODE_BATTERY
        [*] --> MODE_ONLINE
        MODE_ONLINE --> MODE_BATTERY: mains failure
        MODE_BATTERY --> MODE_ONLINE: mains restored
        --
        state "Charging" as CHARGER_CHARGING
        state "Float" as CHARGER_FLOAT
        [*] --> CHARGER_CHARGING
        CHARGER_CHARGING --> CHARGER_FLOAT: full
        CHARGER_FLOAT --> CHARGER_CHARGING: discharge [On battery]
        --
        state "Idle" as TEST_IDLE
        state "Testing" as TEST_TESTING
        state "Battery fault" as TEST_FAULT
        [*] --> TEST_IDLE
        TEST_IDLE --> TEST_TESTING: weekly timer
        TEST_TESTING --> TEST_TESTING: sample ok
        TEST_TESTING --> TEST_IDLE: pass
        TEST_TESTING --> TEST_FAULT: fail, report fault
        TEST_FAULT --> TEST_IDLE: technician clears
      }
      state "Shutdown" as UPS_SHUTDOWN
      [*] --> SG_OUTPUT
      SG_OUTPUT --> UPS_SHUTDOWN: battery low [On battery]
      UPS_SHUTDOWN --> [*]
    }
  }
  classDef groupCard fill:#ffffff,stroke:none
  class SG_CARD,SG_BODY groupCard
```

**Legend.** Concurrent regions show output mode, charger and self-test. Bracketed conditions restrict transitions. During Testing each 10-second sample within limits triggers sample ok. Solid dots mark entry and the circled dot marks the end.
