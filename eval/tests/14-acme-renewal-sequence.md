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
