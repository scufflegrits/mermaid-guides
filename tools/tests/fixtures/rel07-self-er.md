# ER self-relationship with a label

A labeled self-relationship is one edge with one end: it must not count as a
repeated label (outside review 02). The entity ID is lowercase so the fixture
also raises a rule.

<!-- expect: MMD-ID-01 -->

<!-- forbid: MMD-REL-07 -->

```mermaid
erDiagram
  ISSUER |o--o{ ISSUER : "signs"
  ISSUER ||--o{ CERTIFICATE : "issues"
  host ||--o{ CERTIFICATE : "presents"
```
