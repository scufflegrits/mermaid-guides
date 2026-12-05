# Class diagram with a repeated label

Neighbouring associations at SCHEDULER repeat "runs", one with cardinalities.

<!-- expect: MMD-REL-07 -->

```mermaid
classDiagram
  SCHEDULER "0..1" o-- "0..*" CHECK : runs
  SCHEDULER --> REPORT : runs
  CHECK <|-- PING_CHECK
```
