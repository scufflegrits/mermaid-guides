# Host patch lifecycle (new diagram)

Tests a state diagram with a composite (Maintenance) that one transition leaves as a whole, an inner start state, and the state card with its body composite. From outside review 02. Exercises MMD-TYPE-04, MMD-STY-05, and MMD-LAYOUT-01.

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
%% Maintenance is one abortable phase of the host patch lifecycle.
stateDiagram-v2
  %% Put the body inside the white card to contain outer transition labels.
  state " " as SG_CARD {
    state " " as SG_BODY {
      %% Lifecycle states are peers of the Maintenance composite.
      state "Pending" as HOST_PENDING
      state "Validating" as HOST_VALIDATING
      state "In service" as HOST_IN_SERVICE
      state "Rolled back" as HOST_ROLLED_BACK
      state "Quarantined" as HOST_QUARANTINED

      %% Entry is through the composite and starts with draining.
      state "Maintenance" as SG_MAINTENANCE {
        state "Draining" as HOST_DRAINING
        state "Patching" as HOST_PATCHING
        state "Rebooting" as HOST_REBOOTING

        [*] --> HOST_DRAINING
        HOST_DRAINING --> HOST_PATCHING: workloads moved
        HOST_PATCHING --> HOST_REBOOTING: packages installed
      }

      %% The abort is scoped to Maintenance as a whole.
      [*] --> HOST_PENDING
      HOST_PENDING --> SG_MAINTENANCE: Window opens
      SG_MAINTENANCE --> HOST_VALIDATING: Host back up after Rebooting
      HOST_VALIDATING --> HOST_IN_SERVICE: checks pass
      SG_MAINTENANCE --> HOST_ROLLED_BACK: abort
      HOST_VALIDATING --> HOST_ROLLED_BACK: checks fail
      HOST_ROLLED_BACK --> HOST_IN_SERVICE: rollback succeeds
      HOST_ROLLED_BACK --> HOST_QUARANTINED: rollback fails
      HOST_QUARANTINED --> HOST_PENDING: operator release
      HOST_IN_SERVICE --> [*]
    }
  }

  %% Plain white wrappers keep transitions on the card.
  classDef groupCard fill:#ffffff,stroke:none
  class SG_CARD,SG_BODY groupCard
```

**Legend.** Solid dots mark entry, the circled dot marks the end, and arrows carry transition events. The Maintenance box scopes its abort to any of its three substates.

## Facts

The source of truth this diagram was drawn from, as outside review 02 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

The patch lifecycle of one host in a cluster.

- States: Pending, Draining, Patching, Rebooting, Validating, In service,
  Rolled back, Quarantined.
- Draining, Patching, and Rebooting together form one composite state,
  Maintenance. Inside it the host moves Draining, then Patching, then Rebooting,
  in that order: "workloads moved", then "packages installed".
- The host starts in Pending. "Window opens" moves it into Maintenance, where it
  starts in Draining.
- "Host back up" moves it from Maintenance (after Rebooting) to Validating.
- From any state inside Maintenance, "abort" moves it to Rolled back.
- From Validating: "checks pass" moves it to In service; "checks fail" moves it
  to Rolled back.
- From Rolled back: "rollback succeeds" moves it to In service; "rollback
  fails" moves it to Quarantined.
- Quarantined leaves only on "operator release", which moves it to Pending.
- In service is the end of this lifecycle.

Meaning checks:

- Every state and transition above is drawn, with the event on its label.
- Maintenance is a composite holding Draining, Patching, and Rebooting, with
  its own start state.
- "abort" leaves Maintenance as a whole, not one state inside it, and no
  transition from outside targets a state inside Maintenance.
- In service is drawn as reaching the end state; nothing else is.
