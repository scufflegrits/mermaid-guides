# TLS certificate lifecycle (new diagram)

Tests a state diagram with a self-transition (renewal failed) in a left-to-right body, one event leaving three states, and two final states. Known result: the as-written render keeps one crossing, Expiring to Expired over Renewing to Revoked, that no direction, order, or ELK setting tried removed; the two final arrows meet at a shared end, which is not a crossing (MMD-VER-02). From outside review 03. Exercises MMD-LAYOUT-14, MMD-REL-07, MMD-STY-05, and MMD-VER-02.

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
%% The retry is a Renewing self-transition, and both final outcomes terminate.
stateDiagram-v2
  %% The inner wrapper keeps labels on the white card.
  state " " as SG_CARD {
    state " " as SG_BODY {
      %% Give the renewal loop room above its state and keep labels on white.
      direction LR
      %% Lifecycle states.
      state "Requested" as CERT_REQUESTED
      state "Issued" as CERT_ISSUED
      state "Active" as CERT_ACTIVE
      state "Expiring" as CERT_EXPIRING
      state "Renewing" as CERT_RENEWING
      state "Expired" as CERT_EXPIRED
      state "Revoked" as CERT_REVOKED

      %% Parenthetical source names distinguish edges driven by the same event.
      [*] --> CERT_REQUESTED
      CERT_REQUESTED --> CERT_ISSUED: Signed
      CERT_ISSUED --> CERT_ACTIVE: deployed
      CERT_ACTIVE --> CERT_REVOKED: key compromised<br/>(Active)
      CERT_ACTIVE --> CERT_EXPIRING: 30 days left
      CERT_EXPIRING --> CERT_EXPIRED: expiry date<br/>passes (Expiring)
      CERT_EXPIRING --> CERT_REVOKED: key compromised<br/>(Expiring)
      CERT_EXPIRING --> CERT_RENEWING: renewal starts
      CERT_RENEWING --> CERT_ACTIVE: new certificate<br/>deployed
      CERT_RENEWING --> CERT_RENEWING: renewal<br/>failed
      CERT_RENEWING --> CERT_EXPIRED: expiry date<br/>passes (Renewing)
      CERT_RENEWING --> CERT_REVOKED: key compromised<br/>(Renewing)
      CERT_REVOKED --> [*]
      CERT_EXPIRED --> [*]
    }
  }

  %% Card style and assignment.
  classDef groupCard fill:#ffffff,stroke:none
  class SG_CARD,SG_BODY groupCard
```

**Legend.** A solid dot marks entry and a circled dot marks an end. Arrows carry transition events. A failed renewal retries in Renewing. Parentheses identify the source when several states share an event.

## Facts

The source of truth this diagram was drawn from, as outside review 03 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

The lifecycle of one TLS certificate.

- States: Requested, Issued, Active, Expiring, Renewing, Expired, Revoked.
- "Signed" moves Requested to Issued; "deployed" moves Issued to Active.
- "30 days left" moves Active to Expiring; "renewal starts" moves Expiring to
  Renewing.
- From Renewing: "new certificate deployed" moves it to Active (the renewed
  certificate); "renewal failed" keeps it in Renewing and tries again; "expiry
  date passes" moves it to Expired.
- "Expiry date passes" also moves Expiring to Expired.
- From Active, Expiring, or Renewing, "key compromised" moves it to Revoked.
- Expired and Revoked are both final.

Meaning checks:

- Every state and transition above is drawn, with the event on its label.
- "renewal failed" is drawn as a transition from Renewing to itself.
- "key compromised" leaves exactly Active, Expiring, and Renewing.
- Expired and Revoked each reach an end state, and nothing else does.

Rendering checks (as prompt 03 gave them):

- The Renewing self-transition attaches to Renewing at both ends, with its
  arrowhead visible, in both screenshots of the as-written render and of the
  comparison copy.
- No transition label overlaps another label or a state in the as-written
  render.
