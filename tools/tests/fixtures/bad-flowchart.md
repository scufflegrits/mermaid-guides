# Bad flowchart

Deliberate violations for test_lint.py.

<!-- expect: MMD-FM-02 MMD-FM-03 MMD-FM-04 MMD-FM-05 MMD-LAYOUT-03 MMD-LAYOUT-05 MMD-ID-01 MMD-ID-02 MMD-ID-03 MMD-ID-05 MMD-ID-06 MMD-ID-07 MMD-SRC-01 MMD-SRC-02 MMD-SRC-03 MMD-REL-01 MMD-REL-07 MMD-STY-01 MMD-STY-03 MMD-STY-04 MMD-STY-05 MMD-STY-07 MMD-STY-08 MMD-LAYOUT-10 -->

```mermaid
---
config:
  theme: default
  look: classic
  layout: dagre
  themeCSS: ".a > .b { fill: white; }"
  themeVariables:
    darkMode: true
    primaryColor: #eff6ff
    lineColor: "steelblue"
   textColor: "#0f172a"
---
flowchart LR
  subgraph Site["Site"]
    node1[Unlabelled quote]
    end_node["End"]
    node1["Again"]
  end
  node1 e1@-->|plain| end_node
  node1 edge_a@-->|"same"| B["B"]
  end_node edge_b@-->|"same"| node1
  node1 ~~~ B
  A:::x --> B;
%%
  linkStyle 0 stroke:red
  classDef redLine stroke:rgb(255,0,0)
  classDef nodeFaint fill:#ffffff,color:#eeeeee,stroke:#f0f0f0
  class node1 nodeFaint,redLine
  class GHOST nodeFaint
  B --> end_node
```
