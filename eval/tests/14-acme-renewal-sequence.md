# ACME HTTP-01 certificate renewal (new diagram)

Tests a sequence diagram with self-messages on the middle participant, an optional reply, success and failure branches, and a step after both: the token file is removed on either path. From outside review 01. Exercises MMD-TYPE-03, MMD-LAYOUT-02, MMD-SRC-05, and MMD-STY-05.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  # No layout key: sequence diagrams do not use the layout engines.
  # Separate label text from lifelines where an exchange spans multiple actors.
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
%% HTTP-01 authorization, finalization, and token cleanup.
sequenceDiagram
  %% Put certbot in the middle so its local actions stay within the white box.
  box rgb(255,255,255)
    participant NGINX as nginx
    participant CERTBOT as certbot
    participant CA as ca
  end

  %% Keep all messages on the white region and remove the file after either outcome.
  rect rgb(255,255,255)
    CERTBOT->>CA: New order for www.example.internal
    CA-->>CERTBOT: HTTP-01 challenge with token
    CERTBOT->>CERTBOT: Write token file to nginx webroot
    CERTBOT->>CA: Challenge ready
    CA->>NGINX: GET http://www.example.internal/<br/>.well-known/acme-challenge/{token}
    opt Fetch succeeds
      NGINX-->>CA: Token file
    end
    alt Fetch succeeds and token matches
      CA-->>CERTBOT: Challenge marked valid
      CERTBOT->>CA: Submit certificate signing request
      CA-->>CERTBOT: Return certificate
      CERTBOT->>CERTBOT: Install certificate
      CERTBOT->>NGINX: Reload
    else Fetch fails or token mismatches
      CA-->>CERTBOT: Challenge marked invalid
      CERTBOT->>CERTBOT: Report failure and keep old certificate
    end
    CERTBOT->>CERTBOT: Remove token file from nginx webroot
  end
```

**Legend.** Solid arrows show requests or local actions. Dashed arrows show responses or challenge status.

## Facts

The source of truth this diagram was drawn from, as outside review 01 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

A web server renews its TLS certificate with an ACME HTTP-01 challenge.

- Participants: the ACME client on the web server (`certbot`), the web server
  (`nginx`), and the certificate authority's ACME server (`ca`).
- `certbot` asks `ca` for a new order for `www.example.internal`. `ca` returns
  an HTTP-01 challenge with a token.
- `certbot` writes the token file into `nginx`'s webroot, then tells `ca` it is
  ready.
- `ca` fetches `http://www.example.internal/.well-known/acme-challenge/<token>`
  from `nginx`, and `nginx` returns the token file.
- If the token matches, `ca` marks the challenge valid, `certbot` sends its
  certificate signing request, `ca` returns the certificate, and `certbot`
  installs it and tells `nginx` to reload.
- Failure path: if the fetch fails or the token does not match, `ca` marks the
  challenge invalid, `certbot` reports the failure and keeps the old
  certificate, and `nginx` is not reloaded.
- In both cases, `certbot` removes the token file at the end.

Meaning checks:

- Every message above is drawn, in order, between the right participants.
- The success and failure paths are shown as alternatives, and the reload
  happens only on success.
- The token file is removed on both paths.
- No message goes to a participant that does not handle it.
