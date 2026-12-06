# Directed class self-loop under ELK (variant)

A focused rendering reproduction: Host has a directed association to itself. The example makes no claim about a real system.

Playbooks run roles against inventory groups, whose hosts can be reached through a parent host.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  # This variant exposes the ELK self-loop result.
  layout: elk
  # Opaque cardinality labels with dark text. The namespace is the white card:
  # its rectangle is filled white with no border, and its title is hidden.
  themeCSS: ".edgeTerminals .edgeLabel p { background-color: white; color: #0f172a; } .cluster rect { fill: #ffffff; stroke: none; } .cluster-label { display: none; }"
  # Full light set for class boxes and relationship lines.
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
%% A role aggregates dependencies and hosts can have an upstream host.
classDiagram
  namespace SG_CARD {
    class HOST["Host"]
  }
  HOST "0..*" --> "0..1" HOST : via
```
