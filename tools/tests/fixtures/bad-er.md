# Bad ER diagram

<!-- expect: MMD-TYPE-01 MMD-STY-05 MMD-ID-01 MMD-FM-01 -->

```mermaid
%% A comment above the front matter.
---
config:
  theme: base
---
erDiagram
  site ||--o{ RACK : contains
```
