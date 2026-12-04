# CI/CD pipeline (TB)

**r2.0.0:** `../../eval-r1.1.3/open-items/02b-title-entity-nbsp.md` with `layout: elk`, to test one-sided `#nbsp;` title padding (MMD-LAYOUT-09) on GitHub and in VS Code.

Evaluation diagram for mermaid-best-practices r1.1.3: flowchart TB pipeline with
stage subgraphs, two decisions, and failure paths that run back to one node.
Nodes are declared in pipeline order.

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

**Legend:** dashed red lines are failure paths; diamonds are gates.
