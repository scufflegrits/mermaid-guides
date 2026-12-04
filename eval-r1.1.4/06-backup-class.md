# Backup job model (class diagram)

**r1.1.4:** copied from `../eval-r1.1.3/06-backup-class.md` and rewritten to r1.1.4: layout: elk; otherwise unchanged.

Evaluation diagram for r1.1.3: class diagram with cardinalities, inheritance, and
the `.edgeTerminals` label backing.

```mermaid
---
config:
  theme: base
  look: classic
  layout: elk
  themeCSS: ".edgeTerminals .edgeLabel p { background-color: white; color: #0f172a; }"
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eef2ff"
    mainBkg: "#eef2ff"
    nodeBorder: "#64748b"
    primaryTextColor: "#0f172a"
    textColor: "#0f172a"
    lineColor: "#64748b"
---
%% Backup jobs, their targets, schedules, and retention policies.
classDiagram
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

  BACKUP_JOB --> "1" SCHEDULE : runs on
  BACKUP_JOB --> "1" RETENTION : keeps by
  BACKUP_JOB --> "1..*" TARGET : writes to
  BACKUP_JOB *-- "0..*" SNAPSHOT : produces
  TARGET <|-- DISK_TARGET
  TARGET <|-- OBJECT_TARGET
  TARGET <|-- TAPE_TARGET
  SNAPSHOT --> "1" TARGET : stored on
```
