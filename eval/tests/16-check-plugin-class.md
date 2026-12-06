# Monitoring check plugin model (new diagram)

Tests a class diagram with an abstract parent, three subclasses, an enumeration, and an aggregation with cardinalities at both ends. From outside review 01. Exercises MMD-TYPE-02, MMD-REL-07, and MMD-STY-05.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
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
%% Plugin inheritance, scheduling, and the typed result.
classDiagram
  %% The white namespace encloses each class.
  namespace SG_CARD {
    %% Interval values are in seconds.
    class CHECK["Check"] {
      <<Abstract>>
      +string name
      +int interval
      +run()* Result
    }
    class PING_CHECK["PingCheck"] {
      +string host
    }
    class HTTP_CHECK["HttpCheck"] {
      +string url
      +int expectedStatus
    }
    class DISK_CHECK["DiskCheck"] {
      +string mountPoint
      +number thresholdPercent
    }
    class RESULT["Result"] {
      +Status status
      +string message
      +DateTime timestamp
    }
    class STATUS["Status"] {
      <<Enumeration>>
      OK
      WARN
      CRIT
      UNKNOWN
    }
    class SCHEDULER["Scheduler"]
  }

  %% Checks can also exist independently of a scheduler.
  SCHEDULER "0..1" o-- "0..*" CHECK : holds and runs at interval

  %% Inheritance reads from the abstract parent to each implementation.
  CHECK <|-- PING_CHECK
  CHECK <|-- HTTP_CHECK
  CHECK <|-- DISK_CHECK
```

**Legend.** The open diamond marks scheduler aggregation. Hollow triangles point to the superclass. `Check.interval` is measured in seconds.

## Facts

The source of truth this diagram was drawn from, as outside review 01 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

The plugin model of a small monitoring tool.

- `Check` is abstract. It has a `name`, an `interval` in seconds, and a
  `run()` method that returns a `Result`.
- `PingCheck`, `HttpCheck`, and `DiskCheck` extend `Check`. `PingCheck` has a
  `host`; `HttpCheck` has a `url` and an `expectedStatus`; `DiskCheck` has a
  `mountPoint` and a `thresholdPercent`.
- A `Result` has a `status` (one of `OK`, `WARN`, `CRIT`, `UNKNOWN`, shown as an
  enumeration), a `message`, and a `timestamp`.
- A `Scheduler` holds zero or more checks and runs each at its interval. A check
  belongs to at most one scheduler.

Meaning checks:

- `Check` is marked abstract, and the three checks inherit from it.
- `Result.status` uses an enumeration with the four values.
- The scheduler-to-check relationship shows its multiplicity at both ends.
- `run()` is shown returning a `Result`.
