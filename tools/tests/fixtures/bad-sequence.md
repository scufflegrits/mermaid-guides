# Bad sequence diagram

<!-- expect: MMD-LAYOUT-02 MMD-ID-01 MMD-SRC-05 MMD-STY-05 MMD-TYPE-03 MMD-SRC-06 MMD-FM-06 -->

```mermaid
---
config:
  theme: base
  look: classic
  layout: elk
---
%%{init: {"theme": "base"}}%%
sequenceDiagram
  participant client as Client
  participant SERVER as Server
  client->>SERVER: strip suns; refuse if changed
  alt Works
    SERVER-->>client: OK
```
