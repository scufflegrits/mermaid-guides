# Bad class diagram

<!-- expect: MMD-TYPE-02 MMD-STY-05 MMD-ID-01 MMD-REL-01 -->

```mermaid
---
config:
  theme: base
  look: classic
  layout: elk
---
classDiagram
  class backupJob[Backup job]
  class TARGET["Target"]
  backupJob --> TARGET : writes to
```
