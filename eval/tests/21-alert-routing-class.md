# Alert routing model (new diagram)

Tests a class diagram with a labelled self-composition (a route owns child routes), an interface realized by an abstract class, and two subclasses, drawn with dagre because ELK draws the loop unattached. From outside review 02. Exercises MMD-LAYOUT-13, MMD-REL-07, MMD-TYPE-02, and MMD-STY-05.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  # Dagre keeps both arms of the Route loop attached (MMD-LAYOUT-13); ELK drew
  # its marker pointing away from Route.
  layout: dagre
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

## Facts

The source of truth this diagram was drawn from, as outside review 02 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

The routing model of an alert manager.

- `Notifier` is an interface with one method, `send(alert: Alert)`, returning
  a `bool`.
- `Receiver` is abstract and implements `Notifier`. It has a `name`.
  `EmailReceiver` (with `to` and `smtpHost`) and `WebhookReceiver` (with `url`
  and `timeoutSeconds`) extend `Receiver`.
- An `Alert` has `labels` (a map of string to string), a `severity` (one of
  `info`, `warning`, `critical`, shown as an enumeration), and `startsAt`.
- A `Route` has `matchers` (a list of strings). A route owns zero or more child
  routes; a child route belongs to exactly one parent, and is deleted with it.
- Each route sends to exactly one `Receiver`; a receiver is used by one or more
  routes.

Meaning checks:

- `Notifier` is marked as an interface and `Receiver` as abstract, and the
  realization is drawn differently from the inheritance.
- `Alert.severity` uses an enumeration with the three values.
- The route-to-route relationship is a composition with multiplicity at
  both ends.
- The route-to-receiver relationship shows its multiplicity at both ends.
