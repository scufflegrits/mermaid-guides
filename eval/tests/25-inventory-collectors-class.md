# Inventory collector model (new diagram)

Tests a class diagram with a directed association from a class to itself (a device's uplink), which keeps ELK under MMD-LAYOUT-13, an interface realized by an abstract class, and an enumeration. Known result: on Mermaid 11 the loop clips CredentialKind's corner (`LOOK`). From outside review 03, which drew it with dagre under r2.4.0. Exercises MMD-LAYOUT-01, MMD-LAYOUT-13, and MMD-TYPE-02.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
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
%% Collector implementations and the recursive Device uplink.
classDiagram
  %% Keep classes inside the white namespace and relations outside it.
  namespace SG_CARD {
    class CREDENTIAL_KIND["CredentialKind"] {
      <<Enumeration>>
      password
      key
      token
    }
    class COLLECTOR["Collector"] {
      <<Interface>>
      +collect(device: Device) List~Fact~
    }
    class BASE_COLLECTOR["BaseCollector"] {
      <<Abstract>>
      +int timeout
    }
    class SNMP_COLLECTOR["SnmpCollector"] {
      +string community
    }
    class SSH_COLLECTOR["SshCollector"] {
      +string command
    }
    class CREDENTIAL["Credential"] {
      +CredentialKind kind
      +string secretRef
    }
    class DEVICE["Device"] {
      +string hostname
    }
    class FACT["Fact"] {
      +string name
      +string value
    }
  }

  %% Use the interface for the credential rule shared by all collectors.
  CREDENTIAL "1" <-- "0..*" COLLECTOR : used by
  DEVICE "0..*" --> "0..1" DEVICE : uplink
  FACT "0..*" --> "1" DEVICE : describes

  %% Realization is dashed and class inheritance is solid.
  COLLECTOR <|.. BASE_COLLECTOR
  BASE_COLLECTOR <|-- SNMP_COLLECTOR
  BASE_COLLECTOR <|-- SSH_COLLECTOR
```

**Legend.** A dashed line with a hollow triangle points to an interface. A solid line with a hollow triangle points to a superclass. An open arrow points to the referenced class, including the upstream endpoint of the device loop. Timeout is measured in seconds.

## Facts

The source of truth this diagram was drawn from, as outside review 03 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

The collector model of an inventory tool.

- `Collector` is an interface with `collect(device: Device)` returning a list
  of `Fact`.
- `BaseCollector` is abstract, implements `Collector`, and has a `timeout` in
  seconds. `SnmpCollector` (with `community`) and `SshCollector` (with
  `command`) extend it.
- A `Credential` has a `kind` (one of `password`, `key`, `token`, shown as an
  enumeration) and a `secretRef`. Each collector uses exactly one credential;
  a credential is used by zero or more collectors.
- A `Device` has a `hostname`. A device is connected to zero or one upstream
  `Device` (its uplink); a device is the uplink of zero or more devices.
- A `Fact` has a `name` and a `value`, and describes exactly one device; a
  device has zero or more facts.

Meaning checks:

- `Collector` is marked as an interface and `BaseCollector` as abstract,
  and the realization is drawn differently from the inheritance.
- `Credential.kind` uses an enumeration with the three values.
- The uplink relationship goes from `Device` to `Device`, with multiplicity
  at both ends and a label.
- Every other relationship shows its multiplicity at both ends.

Rendering checks (as prompt 03 gave them):

- Every relationship marker touches the class it belongs to, including both
  ends of the uplink loop, in both screenshots of the as-written render.
- The fallback run was made, and any self-loop segment it reports through a
  class is reported.
