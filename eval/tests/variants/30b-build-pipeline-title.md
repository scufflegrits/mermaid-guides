# Build pipeline, edges into a titled group (variant)

A rendering reproduction from the lint-only trial of 2026-12-06: an agent in a fictitious project, `widgetcoder`, drew this from the project's build script in lint-only mode. It lints clean, but the edges from the git server and the package mirror, written from outside the titled `Release build` group to stages inside it, run through the group's title under ELK (2) and dagre (1): MMD-LAYOUT-09, which only a render can check. The example makes no claim about a real system.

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
%% widgetcoder release build, from src/build.py release(): five stages in
%% order, the internal servers each stage uses, and the stop on test failure.
%% Update it when a stage, a server, or the failure handling changes there.
flowchart TB
  %% 0. White card behind everything, so the diagram reads on a dark page.
  %% Presentational only: it carries no ownership meaning.
  subgraph SG_CARD[" "]
    %% Repeat the flowchart's direction: dagre turns a wrapper without one.
    direction TB

    %% Sources the build reads from; they are outside the build itself.
    GIT_SERVER_01["Git server<br/>git.example.internal"]
    PKG_MIRROR_01["Package mirror<br/>mirror.example.internal"]

    %% 1. The build: one node per stage of release(tag), in run order.
    subgraph SG_BUILD["Release build - src/build.py"]
      BUILD_CHECKOUT_01["1 Checkout tag"]
      BUILD_INSTALL_01["2 Install dependencies"]
      BUILD_TEST_01["3 Run tests"]
      BUILD_PACKAGE_01["4 Build wheel"]
      BUILD_PUBLISH_01["5 Publish wheel"]
    end

    %% Destinations the build writes to.
    PKG_INDEX_01["Package index<br/>pypi.example.internal"]
    TEAM_CHAT_01["Team chat<br/>#widget-builds"]

    %% 2. Inputs: arrows point from what is consumed to the stage consuming it.
    GIT_SERVER_01 edge_git_checkout_input@-->|"git clone tagged release"| BUILD_CHECKOUT_01
    PKG_MIRROR_01 edge_mirror_install_input@-->|"pip install requirements"| BUILD_INSTALL_01

    %% 3. Stage order: each stage runs only after the one before it.
    BUILD_CHECKOUT_01 edge_checkout_install_flow@--> BUILD_INSTALL_01
    BUILD_INSTALL_01 edge_install_test_flow@--> BUILD_TEST_01
    BUILD_TEST_01 edge_test_package_flow@-->|"Tests pass"| BUILD_PACKAGE_01
    BUILD_PACKAGE_01 edge_package_publish_flow@--> BUILD_PUBLISH_01

    %% 4. Outputs.
    BUILD_PUBLISH_01 edge_publish_index_output@-->|"twine upload"| PKG_INDEX_01

    %% 5. Failure: drawn as an edge, not an outcome node. The build stops here;
    %% nothing is packaged or published.
    BUILD_TEST_01 edge_test_chat_failure@-->|"Tests fail: post, then stop"| TEAM_CHAT_01
  end

  %% 6. Layout helpers: none. Add them only after rendering.

  %% 7. Node roles: pale fill, dark text, mid-tone border.
  classDef nodeStage fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeExternal fill:#f1f5f9,stroke:#64748b,color:#1e293b,stroke-width:2px

  %% Edge meaning: patterns carry the meaning, so it survives without color.
  classDef edgeData stroke:#64748b,stroke-width:2px
  classDef edgeFailure stroke:#dc2626,stroke-width:2px,stroke-dasharray:6 4
  classDef groupCard fill:#ffffff,stroke:none
  classDef groupSite fill:#f8fafc,stroke:#64748b,stroke-width:1px

  %% 8. Assignments: keep these synchronized when deleting or renaming elements.
  class BUILD_CHECKOUT_01,BUILD_INSTALL_01,BUILD_TEST_01,BUILD_PACKAGE_01,BUILD_PUBLISH_01 nodeStage
  class GIT_SERVER_01,PKG_MIRROR_01,PKG_INDEX_01,TEAM_CHAT_01 nodeExternal
  class SG_CARD groupCard
  class SG_BUILD groupSite

  class edge_git_checkout_input,edge_mirror_install_input,edge_publish_index_output edgeData
  class edge_checkout_install_flow,edge_install_test_flow,edge_test_package_flow,edge_package_publish_flow edgeData
  class edge_test_chat_failure edgeFailure
```

**Legend:** Solid arrows show data or control moving forward through the build; the dashed red arrow is the failure path, where a failed test run posts to the team chat and the build stops. Teal boxes are build stages; grey boxes are servers the build uses.
