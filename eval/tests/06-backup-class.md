# Backup job model (class diagram)

Tests a class diagram under ELK: cardinalities, composition, three-way inheritance, the `.edgeTerminals` label backing, and the white namespace card. Exercises MMD-FM-04 and MMD-STY-05.

```mermaid
---
config:
  theme: base
  look: classic
  layout: elk
  themeCSS: ".edgeTerminals .edgeLabel p { background-color: white; color: #0f172a; } .cluster rect { fill: #ffffff; stroke: none; } .cluster-label { display: none; }"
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
%% Backup jobs, their targets, schedules, and retention policies.
classDiagram
  %% White card behind every class, so the diagram reads on a dark page (MMD-STY-05).
  namespace SG_CARD {
    class BACKUP_JOB["Backup job"] {
      +string name
      +run()
    }
    class SCHEDULE["Schedule"]
    class RETENTION["Retention policy"]
    class TARGET["Target"]
    class DISK_TARGET["Disk target"]
    class OBJECT_TARGET["Object store target"]
    class TAPE_TARGET["Tape target"]
    class SNAPSHOT["Snapshot"]
  }

  BACKUP_JOB --> "1" SCHEDULE : runs on
  BACKUP_JOB --> "1" RETENTION : keeps by
  BACKUP_JOB --> "1..*" TARGET : writes to
  BACKUP_JOB *-- "0..*" SNAPSHOT : produces
  TARGET <|-- DISK_TARGET
  TARGET <|-- OBJECT_TARGET
  TARGET <|-- TAPE_TARGET
  SNAPSHOT --> "1" TARGET : stored on
```
