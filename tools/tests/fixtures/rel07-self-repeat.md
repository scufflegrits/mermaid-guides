# Self-relationship sharing a label with a neighbour

The self-relationship and the edge to CERTIFICATE both say "signs" at ISSUER:
a real repeat, which must still fail.

<!-- expect: MMD-REL-07 -->

```mermaid
erDiagram
  ISSUER |o--o{ ISSUER : "signs"
  ISSUER ||--o{ CERTIFICATE : "signs"
```
