# TLS certificate inventory (new diagram)

Tests an ER diagram under the dagre default with an entity related to itself (an issuer signed by a parent issuer), labelled, and five other relationships whose markers must stay clear of their labels. From outside review 02. Exercises MMD-LAYOUT-01, MMD-LAYOUT-06, MMD-REL-07, MMD-TYPE-01, and MMD-STY-05.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  # Dagre keeps cardinality markers clear of relationship labels; ELK lets a
  # label cover a marker on short lines (MMD-LAYOUT-01).
  layout: dagre
  # Opaque relationship labels on dark pages (the default is translucent gray).
  themeCSS: ".labelBkg, .edgeLabel { background-color: white; }"
  # Full light set for entities, attribute rows, and relationship lines.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryColor: "#eff6ff"
    primaryTextColor: "#0f172a"
    primaryBorderColor: "#2563eb"
    mainBkg: "#eff6ff"
    nodeBorder: "#2563eb"
    textColor: "#0f172a"
    lineColor: "#64748b"
    edgeLabelBackground: "#ffffff"
    attributeBackgroundColorOdd: "#ffffff"
    attributeBackgroundColorEven: "#f1f5f9"
---
%% Inventory schema with a nullable issuer hierarchy.
erDiagram
  %% Keep the card top to bottom under dagre.
  subgraph SG_CARD[" "]
    direction TB
    %% Independent primary keys make these relationships non-identifying.
    HOST ||..o{ SERVICE : runs
    ISSUER |o..o{ ISSUER : signs
    ISSUER ||..o{ CERTIFICATE : issues
    CERTIFICATE ||..o{ SERVICE : serves
    CERTIFICATE ||..|{ SAN_NAME : names
    CERTIFICATE ||..o{ RENEWAL_EVENT : tracks

    %% A null parent_issuer_id identifies an issuer with no parent.
    ISSUER {
      int issuer_id PK
      int parent_issuer_id FK "Nullable"
      string common_name
    }
    CERTIFICATE {
      int certificate_id PK
      int issuer_id FK
      date not_after
    }
    SAN_NAME {
      int san_id PK
      int certificate_id FK
      string name
    }
    SERVICE {
      int service_id PK
      int certificate_id FK
      int host_id FK
      string name
    }
    HOST {
      int host_id PK
      string hostname
    }
    RENEWAL_EVENT {
      int event_id PK
      int certificate_id FK
      datetime renewed_at
    }
  end

  %% Card style and assignment.
  classDef groupCard fill:#ffffff,stroke:none
  class SG_CARD groupCard
```

**Legend.** A circle permits zero, a bar marks one, and a crow’s foot marks many. Dashed lines show relationships that leave the dependent’s primary key independent. On the issuer loop, the zero-or-one parent signs zero or more child issuers.

## Facts

The source of truth this diagram was drawn from, as outside review 02 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

An inventory of TLS certificates.

- An ISSUER issues zero or more CERTIFICATEs; every certificate is issued by
  exactly one issuer.
- An ISSUER is signed by zero or one parent ISSUER (a root has none); a parent
  signs zero or more issuers.
- A CERTIFICATE has one or more SAN_NAMEs; every SAN name belongs to exactly
  one certificate.
- A SERVICE uses exactly one certificate; a certificate is used by zero or more
  services.
- A HOST runs zero or more SERVICEs; every service runs on exactly one host.
- A CERTIFICATE has zero or more RENEWAL_EVENTs; every renewal event belongs to
  exactly one certificate.
- Give each entity a primary key and the foreign keys these relationships need,
  plus at least one descriptive attribute (for example, a certificate's
  `not_after` date and a host's `hostname`).

Meaning checks:

- All six entities are drawn, each with its keys.
- Every relationship has the cardinality above at both ends, including the
  issuer's relationship to itself.
- Every foreign key matches a relationship, and no relationship lacks one.
- Every cardinality marker is visible and whole on both screenshots.
