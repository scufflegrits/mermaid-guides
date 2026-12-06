# Bastion host access (new diagram)

Tests a hub whose spokes are reached only through it: an administrator laptop, an identity provider, and a recording store on one side of a bastion, and three servers it opens SSH to on the other, with two failure paths that end at the laptop, one riding on the login exchange and one on its own edge. From outside review 02. Exercises MMD-LAYOUT-07, MMD-LAYOUT-12, MMD-REL-03, and MMD-STY-05.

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
%% The bastion alone brokers server SSH and writes session recordings.
flowchart TB
  %% The white card is presentational.
  subgraph SG_CARD[" "]
    direction TB

    %% Give labels at the outside of the hub extra room on white.
    subgraph SG_BODY[" "]
      direction TB
      %% Rank the managed servers together on the opposite side of the hub.
      subgraph SG_SERVERS[" "]
        ACCESS_DB_01["db1<br/>Database server"]
        ACCESS_WEB_01["web1<br/>Web server"]
        ACCESS_CI_01["ci1<br/>CI server"]
      end
      ACCESS_BASTION_01["bastion1<br/>Bastion host"]
      ACCESS_LAPTOP_01["laptop1<br/>Administrator laptop"]
      ACCESS_IDP_01["idp1<br/>Identity provider"]
      ACCESS_RECORDINGS_01[("rec1<br/>Recording store")]

      %% Each double arrow is one exchange. The label names its initiator.
      ACCESS_DB_01 edge_db1_bastion_ssh@<-->|"bastion1 opens SSH to db1"| ACCESS_BASTION_01
      ACCESS_WEB_01 edge_web1_bastion_ssh@<-->|"bastion1 opens SSH to web1"| ACCESS_BASTION_01
      ACCESS_CI_01 edge_ci1_bastion_ssh@<-->|"bastion1 opens SSH to ci1"| ACCESS_BASTION_01

      %% Denial is an outcome of the login exchange. A recorder outage is a
      %% separate notice that also applies when existing sessions remain open.
      ACCESS_BASTION_01 edge_bastion_laptop_login@<-->|"laptop1 starts<br/>WireGuard, then SSH<br/>Deny: close laptop SSH"| ACCESS_LAPTOP_01
      ACCESS_BASTION_01 edge_bastion_idp_factor@<-->|"bastion1 asks for second factor<br/>idp1 allows or denies"| ACCESS_IDP_01
      ACCESS_BASTION_01 edge_bastion_laptop_recorder@-.->|"rec1 unreachable<br/>No new server SSH<br/>Open SSH continues"| ACCESS_LAPTOP_01
      ACCESS_BASTION_01 -->|"Writes recordings"| ACCESS_RECORDINGS_01
    end
  end

  %% Roles and edge patterns.
  classDef nodeServer fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeStorage fill:#f5f3ff,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
  classDef nodeOperator fill:#ecfeff,stroke:#0e7490,color:#164e63,stroke-width:2px
  classDef edgeData stroke:#64748b,stroke-width:2px
  classDef edgeFailure stroke:#dc2626,stroke-width:2px,stroke-dasharray:6 4
  classDef groupCard fill:#ffffff,stroke:none
  classDef groupSite fill:#f8fafc,stroke:#64748b,stroke-width:1px

  %% Keep the same server role for the managed hosts and access services.
  class ACCESS_DB_01,ACCESS_WEB_01,ACCESS_CI_01,ACCESS_BASTION_01,ACCESS_IDP_01 nodeServer
  class ACCESS_RECORDINGS_01 nodeStorage
  class ACCESS_LAPTOP_01 nodeOperator
  class edge_db1_bastion_ssh,edge_web1_bastion_ssh,edge_ci1_bastion_ssh,edge_bastion_laptop_login,edge_bastion_idp_factor edgeData
  class edge_bastion_laptop_recorder edgeFailure
  class SG_CARD,SG_BODY groupCard
  class SG_SERVERS groupSite
```

**Legend.** Green boxes are servers or access services, the cyan box is the administrator’s laptop, and the purple cylinder is storage. Double arrows show an exchange opened by the endpoint named in the label. Each login requires the second factor. Only after an allow and while the recorder is reachable does the bastion open SSH to the selected server, which replies on that exchange. Denial closes laptop SSH before a server session opens. The solid single arrow carries recordings, and the dashed single arrow carries the recording outage notice back to the laptop.

## Facts

The source of truth this diagram was drawn from, as outside review 02 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

Administrators reach three servers only through a bastion host.

- An administrator's laptop, `laptop1`, connects to the bastion, `bastion1`,
  over WireGuard, then opens an SSH session on it. The laptop never connects to
  the servers directly.
- `bastion1` asks the identity provider, `idp1`, for a second factor on every
  login. `idp1` answers allow or deny. `idp1` never connects to anything else.
- After an allow, `bastion1` opens an SSH session to the server the
  administrator chose: `db1`, `web1`, or `ci1`. Each server answers only the
  bastion; the servers never connect to each other or to the bastion first.
- `bastion1` records every session and sends the recordings to `rec1`, a
  recording store. Only the bastion writes to `rec1`.
- Failure path 1: when `idp1` denies the second factor, `bastion1` closes the
  administrator's session on `laptop1` and opens no server session.
- Failure path 2: when `rec1` is unreachable, `bastion1` refuses to open any new
  server session and tells `laptop1` why. Sessions already open continue.

Meaning checks:

- `laptop1` reaches the servers only through `bastion1`.
- Each server has one exchange with `bastion1`, started by the bastion, and
  none with another server.
- The second-factor exchange is between `bastion1` and `idp1` only.
- Only `bastion1` writes to `rec1`.
- Both failure paths are drawn, and each ends at `laptop1`.
- Every node's style matches its role, and every legend entry describes
  exactly the nodes that use its style.
