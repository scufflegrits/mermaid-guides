# ER diagram with a repeated label

Neighbouring relationships at NETWORK_INTERFACE repeat "has", once identifying
(`--`) and once non-identifying (`..`); a lowercase entity appears only in a
non-identifying relationship.

<!-- expect: MMD-REL-07 MMD-ID-01 -->

```mermaid
erDiagram
  DEVICE ||--|{ NETWORK_INTERFACE : "has"
  NETWORK_INTERFACE ||..o{ IP_ADDRESS : "has"
  vlan ||..o{ IP_ADDRESS : "contains"
```
