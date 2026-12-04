# Template preview check

```mermaid
info
```

## class as-written

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  layout: elk
  # Opaque cardinality labels with dark text. The namespace is the white card:
  # its rectangle is filled white with no border, and its title is hidden.
  themeCSS: ".edgeTerminals .edgeLabel p { background-color: white; color: #0f172a; } .cluster rect { fill: #ffffff; stroke: none; } .cluster-label { display: none; }"
  # Full light set for class boxes and relationship lines.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eef2ff"
    primaryTextColor: "#0f172a"
    primaryBorderColor: "#64748b"
    secondaryColor: "#f1f5f9"
    tertiaryColor: "#f8fafc"
    mainBkg: "#eef2ff"
    nodeBorder: "#64748b"
    textColor: "#0f172a"
    titleColor: "#0f172a"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    noteBkgColor: "#fefce8"
    noteTextColor: "#0f172a"
    noteBorderColor: "#a16207"
---
%% Backup jobs, their schedules, retention, targets, and snapshots.
%% Replace with the real model.
classDiagram
  %% 0. White card behind every class, so the diagram reads on a dark page.
  %% Presentational only: declare every class inside it (MMD-STY-05).
  namespace SG_CARD {
    %% 1. Classes: an uppercase ID and a quoted display name. Members only where
    %% they help the reader.
    class BACKUP_JOB["Backup job"] {
      +string name
      +run()
    }
    class SCHEDULE["Schedule"]
    class RETENTION["Retention policy"]
    class TARGET["Target"]
    class DISK_TARGET["Disk target"]
    class OBJECT_TARGET["Object store target"]
    class SNAPSHOT["Snapshot"]
  }

  %% 2. Relationships, each with a cardinality and a label that says what it means.
  BACKUP_JOB --> "1" SCHEDULE : runs on
  BACKUP_JOB --> "1" RETENTION : keeps by
  BACKUP_JOB --> "1..*" TARGET : writes to
  BACKUP_JOB *-- "0..*" SNAPSHOT : produces
  SNAPSHOT --> "1" TARGET : stored on

  %% 3. Inheritance, written from parent to child.
  TARGET <|-- DISK_TARGET
  TARGET <|-- OBJECT_TARGET
```

## er as-written

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  layout: elk
  # Opaque relationship labels on dark pages (the default is translucent gray).
  themeCSS: ".labelBkg, .edgeLabel { background-color: white; }"
  # Full light set for entities, attribute rows, and relationship lines.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eff6ff"
    primaryTextColor: "#0f172a"
    primaryBorderColor: "#2563eb"
    mainBkg: "#eff6ff"
    nodeBorder: "#2563eb"
    textColor: "#0f172a"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    attributeBackgroundColorOdd: "#ffffff"
    attributeBackgroundColorEven: "#f1f5f9"
---
%% Asset inventory: sites hold racks, racks hold hosts, hosts run services.
%% Replace with the real schema.
erDiagram
  %% 0. White card behind everything, so the diagram reads on a dark page.
  %% Needs Mermaid 11.17.0 or later (MMD-TYPE-01).
  subgraph SG_CARD[" "]
    %% 1. Relationships, parent first, each labelled with a verb.
    SITE ||--o{ RACK : contains
    RACK ||--o{ HOST : mounts
    HOST ||--o{ SERVICE : runs
    HOST }o--o{ VLAN : "member of"
    SERVICE }o--|| OWNER_TEAM : "owned by"

    %% 2. Entities with their keys first.
    SITE {
      string site_code PK
      string city
    }
    RACK {
      string rack_id PK
      string site_code FK
    }
    HOST {
      string hostname PK
      string rack_id FK
      string os_release
    }
    SERVICE {
      string service_id PK
      string hostname FK
      int port
    }
    VLAN {
      int vlan_id PK
      string purpose
    }
    OWNER_TEAM {
      string team_id PK
      string on_call
    }
  end

  %% 3. The card style and its assignment.
  classDef groupCard fill:#ffffff,stroke:none
  class SG_CARD groupCard
```

## flowchart as-written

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
%% Two sites joined by a carrier network, with a management path and a
%% planned backup server. Replace with verified topology before use.
flowchart TB
  %% 0. White card behind everything, so the diagram reads on a dark page.
  %% Presentational only: it carries no ownership or network meaning.
  subgraph SG_CARD[" "]
    %% Repeat the flowchart's direction: dagre turns a wrapper without one.
    direction TB

    %% 1. Ownership: declare each full node label once inside its site.
    %% Change quoted labels freely; keep IDs stable for edges and class assignments.
    %% SG_ identifies a boundary, not another device or a security guarantee.
    subgraph SG_SITE_A["Site A - application services"]
      SITE_A_ADMIN_01["Admin workstation"]
      SITE_A_SW_01["Access switch"]
      SITE_A_FW_01["Edge firewall / router"]
      SITE_A_APP_01["Application server"]
      SITE_A_DB_01[("Application database")]
    end

    %% The carrier is outside both sites; its internal topology is out of scope.
    WAN_CARRIER["Carrier network"]

    subgraph SG_SITE_B["Site B - backup services"]
      SITE_B_FW_01["Edge firewall / router"]
      SITE_B_SW_01["Access switch"]
      SITE_B_BACKUP_01["Backup server - PLANNED"]
    end

    %% Legend swatches reuse the device role classes below. No invisible chain:
    %% under dagre a chain stretched the legend across every rank; without one
    %% the swatches packed compactly under both engines.
    subgraph SG_LEGEND["Node roles"]
      direction TB
      LEGEND_NETWORK["Network"]
      LEGEND_SERVER["Server"]
      LEGEND_STORAGE[("Storage")]
      LEGEND_OPERATOR["Operator"]
      LEGEND_EXTERNAL["External"]
    end

    %% 2. Data path: solid double arrows mean bidirectional connectivity.
    %% Labels describe link purpose, not measured speed or verified access policy.
    %% Name edges that share styles; names survive unrelated edge insertions.
    %% Each chain is written from inside a site toward the carrier, so both WAN
    %% links leave through the bottom of their site and never cross a site title.
    SITE_A_APP_01 edge_site_a_app_sw_data@<-->|"Service network"| SITE_A_SW_01
    SITE_A_DB_01 edge_site_a_db_sw_data@<-->|"Database network"| SITE_A_SW_01
    SITE_A_SW_01 edge_site_a_sw_fw_data@<-->|"LAN transit"| SITE_A_FW_01
    SITE_A_FW_01 edge_site_a_fw_carrier_data@<-->|"WAN uplink"| WAN_CARRIER
    SITE_B_FW_01 edge_site_b_fw_carrier_data@<-->|"WAN uplink"| WAN_CARRIER
    SITE_B_SW_01 edge_site_b_sw_fw_data@<-->|"LAN transit"| SITE_B_FW_01

    %% 3. Logical management path: dotted arrow identifies the initiating host.
    %% It does not imply a separate cable or the absence of return traffic.
    SITE_A_ADMIN_01 edge_site_a_admin_fw_management@-.->|"HTTPS / SSH management"| SITE_A_FW_01

    %% 4. Planned connection: the dashed line and label both indicate future work.
    %% Do not imply that backups already run merely because this node is present.
    SITE_B_BACKUP_01 edge_site_b_backup_sw_planned@---|"Planned attachment"| SITE_B_SW_01
  end

  %% 5. Layout helpers: none are needed here. Add them only after rendering.
  %% Keep any future ~~~ links in the owning group, name them layout_*, and
  %% assign classDef layoutOnly opacity:0 if global strokes make them visible.
  %% A layout link must never substitute for an actual prerequisite or data path.

  %% 6. Node roles: pale fill, dark text (8.7:1 or better), mid-tone border.
  %% Status is separate below; role classes deliberately leave dash patterns unset.
  classDef nodeNetwork fill:#eff6ff,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
  classDef nodeServer fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeStorage fill:#f5f3ff,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
  classDef nodeOperator fill:#ecfeff,stroke:#0e7490,color:#164e63,stroke-width:2px
  classDef nodeExternal fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:2px

  %% Status changes the border pattern without replacing the server's role colors.
  %% When commissioned, remove both this class assignment and the PLANNED label.
  classDef statePending stroke-dasharray:6 4

  %% Edge meaning: preserve labels and patterns so meaning does not rely on color.
  %% Mid-tone strokes stay 3:1 or better on white and on a #0d1117 dark page.
  classDef edgeData stroke:#64748b,stroke-width:2px
  classDef edgeManagement stroke:#0e7490,stroke-width:2px
  classDef edgePlanned stroke:#b45309,stroke-width:2px,stroke-dasharray:6 4
  classDef groupCard fill:#ffffff,stroke:none
  classDef groupSite fill:#f8fafc,stroke:#64748b,stroke-width:1px
  classDef groupLegend fill:#ffffff,stroke:#64748b,stroke-width:1px

  %% 7. Assignments: keep these synchronized when deleting or renaming elements.
  %% A node may have a role and a status, each in its own class statement.
  class SITE_A_SW_01,SITE_A_FW_01,SITE_B_FW_01,SITE_B_SW_01 nodeNetwork
  class SITE_A_APP_01,SITE_B_BACKUP_01 nodeServer
  class SITE_A_DB_01 nodeStorage
  class SITE_A_ADMIN_01 nodeOperator
  class WAN_CARRIER nodeExternal
  class SITE_B_BACKUP_01 statePending
  class SG_CARD groupCard
  class SG_SITE_A,SG_SITE_B groupSite
  class LEGEND_NETWORK nodeNetwork
  class LEGEND_SERVER nodeServer
  class LEGEND_STORAGE nodeStorage
  class LEGEND_OPERATOR nodeOperator
  class LEGEND_EXTERNAL nodeExternal
  class SG_LEGEND groupLegend

  class edge_site_a_app_sw_data,edge_site_a_db_sw_data,edge_site_a_sw_fw_data edgeData
  class edge_site_a_fw_carrier_data,edge_site_b_fw_carrier_data,edge_site_b_sw_fw_data edgeData
  class edge_site_a_admin_fw_management edgeManagement
  class edge_site_b_backup_sw_planned edgePlanned
```

## sequence as-written

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  # No layout key: sequence diagrams do not use the layout engines.
  # Full light set for actors, lifelines, messages, boxes, and notes.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryTextColor: "#0f172a"
    textColor: "#0f172a"
    actorBkg: "#eff6ff"
    actorTextColor: "#0f172a"
    actorBorder: "#2563eb"
    actorLineColor: "#64748b"
    signalColor: "#64748b"
    signalTextColor: "#0f172a"
    labelBoxBkgColor: "#f8fafc"
    labelBoxBorderColor: "#64748b"
    labelTextColor: "#0f172a"
    loopTextColor: "#0f172a"
    noteBkgColor: "#fefce8"
    noteTextColor: "#0f172a"
    noteBorderColor: "#a16207"
---
%% An admin obtains a short-lived SSH certificate, then logs in to a host.
%% Replace with the real exchange.
sequenceDiagram
  %% 1. Participants: an uppercase ID and a readable name, in left-to-right order.
  %% The white box behind them is the card: it paints every participant and
  %% lifeline (MMD-STY-05).
  box rgb(255,255,255)
    participant USER as Admin
    participant IDP as Identity provider
    participant CA as SSH CA
    participant HOST as Linux host
  end

  %% 2. Messages, inside a white region. Keep text on the rightmost participant
  %% short: a wider label stretches the frames past the white box. Message text
  %% cannot be quoted, so it never contains a semicolon.
  rect rgb(255,255,255)
    USER->>IDP: Sign in with MFA
    alt MFA accepted
      IDP-->>USER: ID token
      USER->>CA: Request cert with token and public key
      CA->>CA: Check group and principal policy
      opt Policy denies the principal
        CA-->>USER: Refused, principal not allowed
      end
      CA-->>USER: Certificate valid 8 hours
      USER->>HOST: SSH with certificate
      HOST->>HOST: Verify certificate
      alt Certificate valid
        HOST-->>USER: Shell session
      else Expired or wrong principal
        HOST-->>USER: Permission denied
      end
    else MFA rejected
      IDP-->>USER: Sign-in failed
    end
    Note over USER,HOST: No long-lived keys are stored on the host
  end
```

## state as-written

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
%% Service lifecycle. Running has two regions that change independently:
%% health and load. Replace with the states the real system has.
stateDiagram-v2
  %% 0. White card behind everything, so the diagram reads on a dark page.
  %% Presentational only: every state goes inside it (MMD-STY-05).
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

  %% 4. Status classes and the card; the theme colors every other state.
  classDef stateError fill:#fef2f2,stroke:#dc2626,color:#7f1d1d
  classDef stateWarning fill:#fefce8,stroke:#a16207,color:#713f12
  classDef groupCard fill:#ffffff,stroke:none

  %% 5. Assignments.
  class SVC_FAILED stateError
  class HEALTH_DEGRADED,LOAD_THROTTLED stateWarning
  class SG_CARD groupCard
```

## 02b-title-nbsp-elk as-written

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
  flowchart:
    nodeSpacing: 35
    rankSpacing: 55
---
%% CI/CD pipeline: build, test, deploy with canary gate; failures notify the team.
flowchart TB
  subgraph SG_CARD[" "]
    direction TB
    SRC_PUSH["Push to main"]
    subgraph SG_BUILD["Build#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;"]
      BUILD_COMPILE["Compile"]
      BUILD_UNIT["Unit tests"]
    end
    subgraph SG_TEST["Test"]
      TEST_INTEGRATION["Integration tests"]
      TEST_SECURITY["Security scan"]
      GATE_TESTS{"All passed?"}
    end
    subgraph SG_DEPLOY["Deploy#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;#nbsp;"]
      DEPLOY_STAGING["Staging"]
      DEPLOY_CANARY["Canary 5%"]
      GATE_CANARY{"Error rate OK?"}
      DEPLOY_PROD["Production"]
      ROLLBACK_PROD["Roll back canary"]
    end
    DONE_RELEASED["Released"]
    FAIL_NOTIFY["Notify team"]

    SRC_PUSH edge_push_compile@--> BUILD_COMPILE
    BUILD_COMPILE edge_compile_unit@--> BUILD_UNIT
    BUILD_UNIT edge_unit_integration@-->|"pass"| TEST_INTEGRATION
    BUILD_UNIT edge_unit_security@-->|"pass"| TEST_SECURITY
    TEST_INTEGRATION edge_integration_gate@--> GATE_TESTS
    TEST_SECURITY edge_security_gate@--> GATE_TESTS
    GATE_TESTS edge_gate_tests_staging@-->|"yes"| DEPLOY_STAGING
    DEPLOY_STAGING edge_staging_canary@--> DEPLOY_CANARY
    DEPLOY_CANARY edge_canary_gate@--> GATE_CANARY
    GATE_CANARY edge_gate_canary_prod@-->|"yes"| DEPLOY_PROD
    DEPLOY_PROD edge_prod_released@--> DONE_RELEASED
    BUILD_UNIT edge_unit_fail@-->|"fail"| FAIL_NOTIFY
    GATE_TESTS edge_gate_tests_fail@-->|"no"| FAIL_NOTIFY
    GATE_CANARY edge_gate_canary_fail@-->|"no"| ROLLBACK_PROD
    ROLLBACK_PROD edge_rollback_notify@--> FAIL_NOTIFY
  end

  classDef nodeStep fill:#eff6ff,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
  classDef nodeDecision fill:#fefce8,stroke:#a16207,color:#713f12,stroke-width:2px
  classDef stateOk fill:#f0fdf4,stroke:#15803d,color:#14532d,stroke-width:2px
  classDef stateError fill:#fef2f2,stroke:#dc2626,color:#7f1d1d,stroke-width:2px
  classDef edgeFailure stroke:#dc2626,stroke-width:2px,stroke-dasharray:6 4
  classDef groupCard fill:#ffffff,stroke:none
  classDef groupStage fill:#f8fafc,stroke:#64748b,stroke-width:1px

  class SRC_PUSH,BUILD_COMPILE,BUILD_UNIT,TEST_INTEGRATION,TEST_SECURITY,DEPLOY_STAGING,DEPLOY_CANARY,DEPLOY_PROD nodeStep
  class GATE_TESTS,GATE_CANARY nodeDecision
  class DONE_RELEASED stateOk
  class FAIL_NOTIFY,ROLLBACK_PROD stateError
  class SG_CARD groupCard
  class SG_BUILD,SG_TEST,SG_DEPLOY groupStage
  class edge_unit_fail,edge_gate_tests_fail,edge_gate_canary_fail,edge_rollback_notify edgeFailure
```
