---
Template: sequenceDiagram
Standard: mermaid-standard-r2.0.0.md
Updated: 2026-12-04
Tested: clean on GitHub (Mermaid 12.3.0) and in VS Code 1.149.0 (Mermaid 12.2.0); see eval-r2.0.0
Rules: MMD-FM-01 to 06, MMD-LAYOUT-02, MMD-ID-01, MMD-SRC-01, 05, MMD-TYPE-03
---

# Sequence diagram template

Use for protocols, request flows, and authentication exchanges. Copy the whole
block, then replace the example: an admin gets a short-lived SSH certificate,
then logs in to a host.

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
  participant USER as Admin
  participant IDP as Identity provider
  participant CA as SSH CA
  participant HOST as Linux host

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

## Adapt it

1. **Replace the participants** with uppercase IDs and readable names, in the
   order the reader should scan them.
1. **Use `->>` for requests and `-->>` for responses.**
1. **Show the failure paths** the reader relies on with `alt`, `else`, and `opt`
   (MMD-TYPE-03).
1. **Keep every message inside the white `rect` region**, and keep `;` out of
   message text (MMD-SRC-05).
1. **Render and check** (MMD-VER-01 to 04).

## Checks for this type

- No `layout` key in the front matter (MMD-LAYOUT-02).
- No `;` in any message.
- Messages, notes, and `alt` labels are readable on `#0d1117`; lifelines and
  arrows outside the white region stay visible.
