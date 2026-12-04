# Incident triage (new diagram)

**r1.1.4:** copied from `../eval-r1.1.3/08-incident-triage.md` and rewritten to r1.1.4: layout: elk; otherwise unchanged.

New evaluation diagram for r1.1.3, written from scratch: a decision flow with
three gates, an escalation branch, and a loop back. TB, ELK.

```mermaid
---
# Light default palette from r1.1.2. Export on white.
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
  flowchart:
    nodeSpacing: 35
    rankSpacing: 55
---
%% On-call triage: classify, contain, escalate, and close with a review.
flowchart TB
  subgraph SG_CARD[" "]
    direction TB
    ALERT_RECEIVED["Alert received"]
    TRIAGE_ACK["Acknowledge within 5 min"]
    GATE_REAL{"Real incident?"}
    CLOSE_NOISE["Close as noise,<br/>tune the alert"]
    GATE_SEVERITY{"Customer impact?"}
    SEV_2_HANDLE["SEV-2: on-call fixes"]
    SEV_1_DECLARE["SEV-1: declare,<br/>open bridge"]
    CONTAIN_ACTION["Contain: roll back<br/>or fail over"]
    GATE_RESOLVED{"Service restored?"}
    ESCALATE_VENDOR["Escalate to vendor"]
    REVIEW_POSTMORTEM["Post-incident review"]

    ALERT_RECEIVED edge_alert_ack@--> TRIAGE_ACK
    TRIAGE_ACK edge_ack_gate_real@--> GATE_REAL
    GATE_REAL edge_real_no@-->|"no"| CLOSE_NOISE
    GATE_REAL edge_real_yes@-->|"yes"| GATE_SEVERITY
    GATE_SEVERITY edge_severity_minor@-->|"minor or none"| SEV_2_HANDLE
    GATE_SEVERITY edge_severity_major@-->|"major"| SEV_1_DECLARE
    SEV_1_DECLARE edge_sev1_contain@--> CONTAIN_ACTION
    SEV_2_HANDLE edge_sev2_contain@--> CONTAIN_ACTION
    CONTAIN_ACTION edge_contain_gate_resolved@--> GATE_RESOLVED
    GATE_RESOLVED edge_resolved_no@-->|"not yet"| ESCALATE_VENDOR
    ESCALATE_VENDOR edge_vendor_retry@-->|"vendor fix"| CONTAIN_ACTION
    GATE_RESOLVED edge_resolved_yes@-->|"restored"| REVIEW_POSTMORTEM
  end

  classDef nodeStep fill:#eff6ff,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
  classDef nodeDecision fill:#fefce8,stroke:#a16207,color:#713f12,stroke-width:2px
  classDef stateOk fill:#f0fdf4,stroke:#15803d,color:#14532d,stroke-width:2px
  classDef stateError fill:#fef2f2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
  classDef edgeEscalation stroke:#dc2626,stroke-width:2px,stroke-dasharray:6 4
  classDef groupCard fill:#ffffff,stroke:none

  class ALERT_RECEIVED,TRIAGE_ACK,SEV_2_HANDLE,CONTAIN_ACTION,CLOSE_NOISE nodeStep
  class GATE_REAL,GATE_SEVERITY,GATE_RESOLVED nodeDecision
  class SEV_1_DECLARE,ESCALATE_VENDOR stateError
  class REVIEW_POSTMORTEM stateOk
  class SG_CARD groupCard
  class edge_resolved_no,edge_vendor_retry edgeEscalation
```

**Legend:** red dashed lines are the escalation loop; diamonds are decisions.
