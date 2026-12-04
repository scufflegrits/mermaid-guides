# Sequence template with a white participant box

r2.0.0 background test: the `sequence` template with a white card.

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
  box rgb(255,255,255)
    participant USER as Admin
    participant IDP as Identity provider
    participant CA as SSH CA
    participant HOST as Linux host
  end

  %% 2. A white region behind the messages keeps them readable on dark pages.
  %% Message text cannot be quoted, so it never contains a semicolon.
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
      HOST->>HOST: Verify CA signature and principals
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
