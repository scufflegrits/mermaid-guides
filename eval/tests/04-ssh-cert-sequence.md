# SSH certificate login (sequence diagram)

Tests a sequence diagram: `alt`/`opt` failure paths, a note, the white participant `box`, and a white `rect` message region, with short text on the rightmost participant. Exercises MMD-LAYOUT-02, MMD-TYPE-03, and MMD-STY-05.

```mermaid
---
config:
  theme: base
  look: classic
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
%% User obtains a short-lived SSH certificate, then logs in to a host.
sequenceDiagram
  %% White box behind the participants and lifelines: the card (MMD-STY-05).
  box rgb(255,255,255)
    participant USER as Admin
    participant IDP as Identity provider
    participant CA as SSH CA
    participant HOST as Linux host
  end
  rect rgb(255,255,255)
    USER->>IDP: Sign in with MFA
    alt MFA accepted
      IDP-->>USER: ID token
      USER->>CA: Request cert with token and public key
      CA->>CA: Check group and principal policy
      break Policy denies the principal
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
