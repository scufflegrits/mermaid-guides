# Change-management records (new diagram)

Tests an ER diagram with a self-relationship drawn through a junction entity (CHANGE_DEPENDENCY relates to CHANGE_REQUEST twice, once per role) and a many-to-many through CHANGE_ITEM, drawn with dagre. From outside review 03. Exercises MMD-LAYOUT-01, MMD-LAYOUT-06, MMD-REL-07, and MMD-TYPE-01.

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
%% Change dependencies use two role-specific foreign keys to CHANGE_REQUEST.
erDiagram
  %% Keep the card top to bottom under dagre.
  subgraph SG_CARD[" "]
    direction TB
    %% Each junction and approval has an independent primary key.
    PERSON ||..o{ CHANGE_REQUEST : requests
    PERSON ||..o{ APPROVAL : gives
    CHANGE_REQUEST ||..o{ APPROVAL : receives
    CHANGE_REQUEST ||..o{ CHANGE_DEPENDENCY : "depends via"
    CHANGE_REQUEST ||..o{ CHANGE_DEPENDENCY : "required by"
    CHANGE_REQUEST ||..|{ CHANGE_ITEM : lists
    CONFIGURATION_ITEM ||..o{ CHANGE_ITEM : "appears in"

    %% Keys identify the dependent change and the required change separately.
    PERSON {
      int person_id PK
      string name
    }
    CHANGE_REQUEST {
      int change_id PK
      int requester_id FK
      string title
    }
    CONFIGURATION_ITEM {
      int item_id PK
      string name
    }
    CHANGE_ITEM {
      int change_item_id PK
      int change_id FK
      int item_id FK
      string impact
    }
    APPROVAL {
      int approval_id PK
      int change_id FK
      int approver_id FK
      string decision
    }
    CHANGE_DEPENDENCY {
      int dependency_id PK
      int dependent_change_id FK
      int required_change_id FK
      string reason
    }
  end

  %% Card style and assignment.
  classDef groupCard fill:#ffffff,stroke:none
  class SG_CARD groupCard
```

**Legend.** A circle permits zero, a bar marks one, and a crow’s foot marks many. Dashed lines show relationships whose parent keys are outside the dependent’s primary key. “Depends via” uses the dependent change key, and “required by” uses the required change key.

## Facts

The source of truth this diagram was drawn from, as outside review 03 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

A change-management database.

- A CHANGE_REQUEST has exactly one requester, a PERSON; a person requests zero
  or more changes.
- A CHANGE_REQUEST touches one or more CONFIGURATION_ITEMs, and a configuration
  item is touched by zero or more changes: record each pairing as a CHANGE_ITEM
  row, which belongs to exactly one change and exactly one configuration item.
- A CHANGE_REQUEST has zero or more APPROVALs; every approval belongs to exactly
  one change and is given by exactly one PERSON; a person gives zero or more
  approvals.
- A change can depend on other changes: record each dependency as a
  CHANGE_DEPENDENCY row naming the dependent change and the change it waits
  for. A change has zero or more dependencies in each role.
- Give each entity a primary key, the foreign keys these relationships need,
  and at least one descriptive attribute.

Meaning checks:

- All six entities are drawn, each with its keys.
- Every relationship has the cardinality above at both ends.
- CHANGE_DEPENDENCY relates to CHANGE_REQUEST twice, once per role, and the
  two relationships' labels say which role is which.
- Every foreign key matches a relationship, and no relationship lacks one.

Rendering checks (as prompt 03 gave them):

- Every cardinality marker is visible and whole, in both screenshots of the
  as-written render; the render check reports no covered marker on it.
- The two relationships between CHANGE_DEPENDENCY and CHANGE_REQUEST are
  separate lines whose labels can each be read.
