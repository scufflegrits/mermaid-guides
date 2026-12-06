# Scheduled backup job lifecycle (new diagram)

Tests a state diagram with four return paths to one state (succeeded, failed, cancelled, and a retry back to queued) under ELK and the dagre copy. From outside review 01. Exercises MMD-TYPE-04, MMD-LAYOUT-04, and MMD-STY-05.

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
%% Lifecycle of one scheduled backup job.
stateDiagram-v2
  %% Keep the initial marker and all transitions on the white card.
  state " " as SG_CARD {
    %% States are declared once per run.
    state "Scheduled" as JOB_SCHEDULED
    state "Queued" as JOB_QUEUED
    state "Running" as JOB_RUNNING
    state "Verifying" as JOB_VERIFYING
    state "Succeeded" as JOB_SUCCEEDED
    state "Failed" as JOB_FAILED
    state "Cancelled" as JOB_CANCELLED

    %% Normal run and recovery paths.
    [*] --> JOB_SCHEDULED
    JOB_SCHEDULED --> JOB_QUEUED: Start time arrives
    JOB_QUEUED --> JOB_RUNNING: Worker free
    JOB_RUNNING --> JOB_VERIFYING: Upload complete
    JOB_VERIFYING --> JOB_SUCCEEDED: Checksum matches
    JOB_SUCCEEDED --> JOB_SCHEDULED: Next<br/>run
    JOB_RUNNING --> JOB_FAILED: Job error
    JOB_VERIFYING --> JOB_FAILED: Checksum mismatch
    JOB_FAILED --> JOB_QUEUED: Auto-retry before third failure
    JOB_FAILED --> JOB_SCHEDULED: Reset
    JOB_QUEUED --> JOB_CANCELLED: Operator cancels queued job
    JOB_RUNNING --> JOB_CANCELLED: Operator cancels running job
    JOB_CANCELLED --> JOB_SCHEDULED: Schedule run after cancellation
  }

  %% Card style and assignment.
  classDef groupCard fill:#ffffff,stroke:none
  class SG_CARD groupCard
```

**Legend.** The dot marks the initial state. Arrows are transitions labeled with their triggers. After the third failure, the job stays Failed until an operator resets it.

## Facts

The source of truth this diagram was drawn from, as outside review 01 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

The lifecycle of one scheduled backup job.

- States: Scheduled, Queued, Running, Verifying, Succeeded, Failed, Cancelled.
- The job starts in Scheduled. At its start time it moves to Queued. When a
  worker is free it moves to Running.
- From Running: on finishing the upload it moves to Verifying; on an error it
  moves to Failed; an operator can cancel it, which moves it to Cancelled.
- From Verifying: a matching checksum moves it to Succeeded; a mismatch moves it
  to Failed.
- From Failed: an automatic retry moves it back to Queued, at most three times;
  after the third failure it stays Failed until an operator resets it, which
  moves it to Scheduled.
- Succeeded and Cancelled return to Scheduled for the next run.
- An operator can cancel only from Queued or Running.

Meaning checks:

- Every state and transition above is drawn, with the event on its label.
- Cancel appears only from Queued and Running.
- The retry limit and the operator reset are both shown.
- The diagram has a start state, and nothing is drawn as an end state that
  the facts above say returns to Scheduled.
