# Alert routing model, under ELK (variant)

Variant of 21 with `layout: elk` instead of `layout: dagre` and no other change. ELK draws the Route self-composition with its marker pointing away from Route, so the loop looks unattached; the render check reports it as `LOOK`, and the linter as MMD-LAYOUT-13. Exercises MMD-LAYOUT-13.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  # The variant's one change: ELK instead of dagre, against MMD-LAYOUT-13.
  layout: elk
  # Opaque cardinality labels with dark text. The namespace is the white card:
  # its rectangle is filled white with no border, and its title is hidden.
  themeCSS: ".edgeTerminals .edgeLabel p { background-color: white; color: #0f172a; } .cluster rect { fill: #ffffff; stroke: none; } .cluster-label { display: none; }"
  # Full light set for class boxes and relationship lines.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eef2ff"
    primaryTextColor: "#0f172a"
    primaryBorderColor: "#64748b"
    secondaryColor: "#f1f5f9"
    tertiaryColor: "#f8fafc"
    mainBkg: "#eef2ff"
    nodeBorder: "#64748b"
    textColor: "#0f172a"
    titleColor: "#0f172a"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    noteBkgColor: "#fefce8"
    noteTextColor: "#0f172a"
    noteBorderColor: "#a16207"
---
%% Receiver implementations, typed alert data, and route ownership.
classDiagram
  %% variant-breaks: MMD-LAYOUT-13
  %% Declare each class inside the white namespace.
  namespace SG_CARD {
    class NOTIFIER["Notifier"] {
      <<Interface>>
      +send(alert: Alert) bool
    }
    class RECEIVER["Receiver"] {
      <<Abstract>>
      +string name
    }
    class EMAIL_RECEIVER["EmailReceiver"] {
      +string to
      +string smtpHost
    }
    class WEBHOOK_RECEIVER["WebhookReceiver"] {
      +string url
      +int timeoutSeconds
    }
    class ALERT["Alert"] {
      +Map~string to string~ labels
      +Severity severity
      +DateTime startsAt
    }
    class SEVERITY["Severity"] {
      <<Enumeration>>
      info
      warning
      critical
    }
    class ROUTE["Route"] {
      +List~string~ matchers
    }
  }

  ROUTE "1" *-- "0..*" ROUTE : owns children
  RECEIVER "1" <-- "1..*" ROUTE : receives from

  %% A dashed triangle marks realization. Solid triangles mark inheritance.
  NOTIFIER <|.. RECEIVER
  RECEIVER <|-- EMAIL_RECEIVER
  RECEIVER <|-- WEBHOOK_RECEIVER
```

**Legend.** Hollow triangles point to the interface on a dashed line and to the superclass on solid lines. A filled diamond marks the parent route, which deletes its children when it is deleted. The open arrow shows where a route sends alerts.
