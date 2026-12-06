# Inbound mail delivery (new diagram)

Tests a flowchart whose two-way SMTP exchange carries both an acceptance and a rejection, with three filter outcomes routed to three places and an administrator release path. From outside review 03. Exercises MMD-REL-03, MMD-LAYOUT-12, and MMD-STY-05.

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
%% Keep SMTP outcomes on the relevant delivery or sender edge.
flowchart TB
  %% The two white wrappers provide room for labels near the outline.
  subgraph SG_CARD[" "]
    direction TB
    subgraph SG_BODY[" "]
      direction TB
      MAIL_SENDER_01["sender<br/>Internet mail server"]
      MAIL_GATEWAY_01["mx1<br/>Mail gateway"]
      MAIL_FILTER_01["filter1<br/>Message filter"]
      MAIL_SERVER_01["mail1<br/>Mail server"]
      MAIL_STORE_01[("store1<br/>Mailbox store")]
      MAIL_QUARANTINE_01[("quar1<br/>Quarantine")]
      MAIL_ADMIN_01["admin<br/>Administrator"]
      MAIL_USERS_01["Users"]

      %% SMTP acceptance and rejection are replies on the sender's connection.
      MAIL_SENDER_01 edge_sender_gateway_smtp@<-->|"sender offers mail by SMTP<br/>Accept spam, reject virus"| MAIL_GATEWAY_01
      MAIL_GATEWAY_01 edge_gateway_filter_score@<-->|"mx1 requests score<br/>Clean, spam, or virus"| MAIL_FILTER_01
      MAIL_GATEWAY_01 -->|"Clean: relay message"| MAIL_SERVER_01
      MAIL_GATEWAY_01 -->|"Spam: quarantine"| MAIL_QUARANTINE_01

      %% The store is reachable for writes only through the mail server.
      MAIL_QUARANTINE_01 -->|"Quarantined mail for review"| MAIL_ADMIN_01
      MAIL_ADMIN_01 -->|"Release reviewed mail"| MAIL_SERVER_01
      MAIL_SERVER_01 -->|"Write mailbox"| MAIL_STORE_01
      MAIL_SERVER_01 edge_server_users_imap@<-->|"Users read mail over IMAP"| MAIL_USERS_01
    end
  end

  %% Roles and exchange patterns.
  classDef nodeServer fill:#f0fdfa,stroke:#0f766e,color:#134e4a,stroke-width:2px
  classDef nodeStorage fill:#f5f3ff,stroke:#7c3aed,color:#4c1d95,stroke-width:2px
  classDef nodeOperator fill:#ecfeff,stroke:#0e7490,color:#164e63,stroke-width:2px
  classDef edgeData stroke:#64748b,stroke-width:2px
  classDef groupCard fill:#ffffff,stroke:none

  %% User-facing roles share a style while keeping separate labels.
  class MAIL_SENDER_01,MAIL_GATEWAY_01,MAIL_FILTER_01,MAIL_SERVER_01 nodeServer
  class MAIL_STORE_01,MAIL_QUARANTINE_01 nodeStorage
  class MAIL_ADMIN_01,MAIL_USERS_01 nodeOperator
  class edge_sender_gateway_smtp,edge_gateway_filter_score,edge_server_users_imap edgeData
  class SG_CARD,SG_BODY groupCard
```

**Legend.** Green boxes are mail services, purple cylinders are stores, and cyan boxes are people or user roles. Double arrows show exchanges. The sender initiates SMTP and receives the virus rejection on that connection. Single arrows show where a message goes or is written. Only the administrator can release mail from quarantine to mail1.

## Facts

The source of truth this diagram was drawn from, as outside review 03 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

How inbound mail reaches a mailbox.

- A sending server on the internet, `sender`, connects to the mail gateway,
  `mx1`, over SMTP and offers a message. `mx1` never connects to `sender` first.
- `mx1` asks the filter, `filter1`, to score the message. `filter1` answers
  clean, spam, or virus. `filter1` connects to nothing else.
- A clean message: `mx1` relays it to the mail server, `mail1`, which writes it
  to the mailbox store, `store1`. Only `mail1` writes to `store1`.
- A spam message: `mx1` puts it in quarantine, `quar1`, and accepts it from
  `sender`. An administrator, `admin`, reviews `quar1` and can release a message
  to `mail1`.
- A virus: `mx1` rejects it during the SMTP exchange, and `sender` gets the
  rejection.
- Users read mail from `mail1` over IMAP. Users never reach `mx1`, `filter1`,
  `quar1`, or `store1`.

Meaning checks:

- `sender` exchanges only with `mx1`, and the rejection reaches `sender` on
  that exchange.
- The three filter outcomes lead to three different places.
- Only `mail1` writes to `store1`; only `admin` releases from `quar1`, and
  the release goes to `mail1`.
- Users reach only `mail1`.

Rendering checks (as prompt 03 gave them):

- In the as-written render, the comparison copy, and the fallback run, no
  edge crosses a node, and the rejection's label does not overlap another
  label.
- Every edge label sits on the white card, its background as well as its
  text, in both screenshots of the as-written render.
