# Class template with a namespace card

r2.0.0 background test: the `class` template with a white card.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  layout: elk
  # Opaque cardinality labels with dark text, readable on dark pages.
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
%% Backup jobs, their schedules, retention, targets, and snapshots.
%% Replace with the real model.
classDiagram
  namespace SG_CARD {
    %% 1. Classes: an uppercase ID and a quoted display name. Members only where
    %% they help the reader.
    class BACKUP_JOB["Backup job"] {
      +string name
      +run()
    }
    class SCHEDULE["Schedule"]
    class RETENTION["Retention policy"]
    class TARGET["Target"]
    class DISK_TARGET["Disk target"]
    class OBJECT_TARGET["Object store target"]
    class SNAPSHOT["Snapshot"]
  }

  %% 2. Relationships, each with a cardinality and a label that says what it means.
  BACKUP_JOB --> "1" SCHEDULE : runs on
  BACKUP_JOB --> "1" RETENTION : keeps by
  BACKUP_JOB --> "1..*" TARGET : writes to
  BACKUP_JOB *-- "0..*" SNAPSHOT : produces
  SNAPSHOT --> "1" TARGET : stored on

  %% 3. Inheritance, written from parent to child.
  TARGET <|-- DISK_TARGET
  TARGET <|-- OBJECT_TARGET
```
