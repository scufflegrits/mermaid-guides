# SSH certificate login (new diagram)

Tests a sequence diagram with an optional block followed by alternatives, one of them holding two refusals, and self-messages on the client and the server. From outside review 02. Exercises MMD-TYPE-03, MMD-LAYOUT-02, and MMD-STY-05.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  # No layout key: sequence diagrams do not use the layout engines.
  # Keep labels legible where a lifeline runs behind message or branch text.
  themeCSS: ".messageText, .loopText { paint-order: stroke; stroke: #ffffff; stroke-width: 4px; stroke-linejoin: round; }"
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
%% Sign only when needed, then check the presented certificate locally.
sequenceDiagram
  %% Keep all participants and lifelines on white.
  box rgb(255,255,255)
    participant IDP as idp
    participant CLIENT as client
    participant CA as ca
    participant SSHD as sshd
  end

  %% Certificate acquisition is optional. The SSH attempt happens either way.
  rect rgb(255,255,255)
    CLIENT->>CLIENT: Check agent for a valid certificate
    opt No valid certificate held
      CLIENT->>IDP: Send user to sign in
      IDP-->>CLIENT: Identity token
      CLIENT->>CA: Submit token and public key
      CA-->>CLIENT: Certificate valid 16 hours<br/>with user principals
    end
    CLIENT->>SSHD: Connect and present certificate
    SSHD->>SSHD: Check trusted CA key
    SSHD->>SSHD: Check principals
    alt Both checks pass and certificate is current
      SSHD-->>CLIENT: Open session
    else Login refused
      alt Certificate expired
        SSHD-->>CLIENT: Refuse expired certificate
        CLIENT->>CLIENT: Report "certificate expired"
      else Principal does not match
        SSHD-->>CLIENT: Refuse principal
        CLIENT->>CLIENT: Report "principal not allowed"
      end
    end
  end
```

**Legend.** Solid message arrows show requests or local actions. Dashed arrows show responses.

## Facts

The source of truth this diagram was drawn from, as outside review 02 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

A user logs in to a server with a short-lived SSH certificate.

- Participants: the user's SSH client (`client`), the identity provider
  (`idp`), the SSH certificate authority (`ca`), and the server's SSH daemon
  (`sshd`).
- First, `client` checks its agent for a certificate that is still valid.
- Only when it has none: `client` sends the user to `idp` to sign in; `idp`
  returns an identity token; `client` sends the token and its public key to
  `ca`; `ca` returns a certificate valid for 16 hours, with the user's
  principals.
- `client` connects to `sshd` and presents the certificate.
- `sshd` checks the certificate against its trusted CA key and the allowed
  principals. It never contacts `ca` or `idp`.
- If both checks pass, `sshd` opens the session.
- If the certificate has expired, `sshd` refuses the login and `client` reports
  "certificate expired". If a principal does not match, `sshd` refuses the
  login and `client` reports "principal not allowed".

Meaning checks:

- The sign-in and signing messages happen only when no valid certificate is
  held, and are shown as optional.
- The session and the two refusals are shown as alternatives, each with its
  own report.
- `sshd` sends nothing to `ca` or `idp`.
- Every message is between the right participants, in order.
