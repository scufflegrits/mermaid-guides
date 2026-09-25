```mermaid
%%{init: {
  "theme": "base",
  "themeVariables": {
    "darkMode": true,
    "background": "#0f172a",
    "primaryColor": "#1e293b",
    "primaryTextColor": "#f8fafc",
    "primaryBorderColor": "#94a3b8",
    "lineColor": "#cbd5e1",
    "textColor": "#f8fafc",
    "clusterBkg": "#111827",
    "clusterBorder": "#64748b",
    "titleColor": "#f8fafc",
    "edgeLabelBackground": "#1e293b"
  }
}}%%
flowchart TB
    %% Edit quoted labels to change displayed text; keep IDs stable for connections.
    %% Add nodes with a semantic class (:::requesterAction, :::trainingCourse, etc.).
    %% Class colors describe roles and outcomes, not live completion status.
    ORIENTATION["Orientation"]:::orientation

    subgraph LEVEL3_ACCESS["Level 3 badge access"]
        CLASS_101["Class 101 for Level 3 access"]:::trainingCourse
        LEVEL3_HAS_ACCESS{"Does the new employee already have Level 3 access?"}:::accessDecision
        LEVEL3_DOWNLOAD_FORMS["New employee downloads both PDF forms"]:::requesterAction
        LEVEL3_SIGN_FORMS["New employee completes and digitally signs both forms"]:::requesterAction
        LEVEL3_SUBMIT_MANAGER["New employee submits both forms to manager"]:::requesterAction
        LEVEL3_MANAGER_APPROVAL["Manager approves by digitally signing both forms"]:::approverAction
        LEVEL3_RETURN_FORMS["Manager emails both signed forms back to new employee"]:::approverAction
        LEVEL3_SUBMIT_SECURITY["New employee sends both signed forms to Security"]:::requesterAction
        LEVEL3_UPDATE_BADGE["Security updates new employee's badge to allow Level 3 access"]:::securityAction
        LEVEL3_ACCESS_READY["Level 3 access ready"]:::accessReady

        CLASS_101 --> LEVEL3_HAS_ACCESS
        LEVEL3_HAS_ACCESS -->|No| LEVEL3_DOWNLOAD_FORMS
        LEVEL3_HAS_ACCESS -->|Yes| LEVEL3_ACCESS_READY
        LEVEL3_DOWNLOAD_FORMS --> LEVEL3_SIGN_FORMS --> LEVEL3_SUBMIT_MANAGER
        LEVEL3_SUBMIT_MANAGER --> LEVEL3_MANAGER_APPROVAL --> LEVEL3_RETURN_FORMS
        LEVEL3_RETURN_FORMS --> LEVEL3_SUBMIT_SECURITY --> LEVEL3_UPDATE_BADGE
        LEVEL3_UPDATE_BADGE --> LEVEL3_ACCESS_READY
    end

    subgraph PROGRAM["Program training"]
        PROG_1["PROG_TRAINING 1"]:::trainingCourse
        PROG_2["PROG_TRAINING 2"]:::trainingCourse
        PROG_3["PROG_TRAINING 3"]:::trainingCourse
        PROG_4["PROG_TRAINING 4"]:::trainingCourse
        PROG_5["PROG_TRAINING 5"]:::trainingCourse
        PROG_6["PROG_TRAINING 6"]:::trainingCourse
        PROG_7["PROG_TRAINING 7"]:::trainingCourse
        PROG_8["PROG_TRAINING 8"]:::trainingCourse

        %% Two invisible chains create two columns, read across each row.
        %% Layout only: these links do not indicate completion order.
        PROG_1 prog_layout_13@~~~ PROG_3 prog_layout_35@~~~ PROG_5 prog_layout_57@~~~ PROG_7
        PROG_2 prog_layout_24@~~~ PROG_4 prog_layout_46@~~~ PROG_6 prog_layout_68@~~~ PROG_8
    end

    %% Lab101 applies to any requester, including existing employees.
    subgraph LAB101["Lab101 access"]
        LAB101_TRAINING_COMPLETE{"Program training 6, 7, and 8 all complete?"}:::accessDecision
        LAB101_WAIT["Complete remaining required training"]:::trainingCourse
        LAB101_REQUEST["Requester begins Lab101 access request"]:::requesterAction
        KM_HAS_ACCOUNT{"Does the requester have a Keymanager account?"}:::accessDecision
        KM_CREATE["Requester creates a Keymanager account"]:::requesterAction
        KM_REVIEW["Keymanager admins review account"]:::approverAction
        KM_APPROVED{"Account approved by admins?"}:::accessDecision
        KM_READY["Approved Keymanager account ready"]:::accessReady
        KM_NOT_APPROVED["Account not approved; Lab101 request cannot proceed"]:::accessBlocked
        %% Extend the request process here; this endpoint does not grant lab access.
        LAB101_CONTINUE["Requester continues Lab101 access request"]:::requesterAction

        LAB101_TRAINING_COMPLETE -->|Yes| LAB101_REQUEST
        LAB101_TRAINING_COMPLETE -->|No| LAB101_WAIT
        LAB101_WAIT --> LAB101_TRAINING_COMPLETE
        LAB101_REQUEST --> KM_HAS_ACCOUNT
        KM_HAS_ACCOUNT -->|No| KM_CREATE
        KM_CREATE --> KM_REVIEW --> KM_APPROVED
        %% An existing account must also have approved status.
        KM_HAS_ACCOUNT -->|Yes| KM_APPROVED
        KM_APPROVED -->|Yes| KM_READY
        KM_APPROVED -->|No| KM_NOT_APPROVED
        KM_READY --> LAB101_CONTINUE
    end

    %% ALL three courses are required. Update these edges and the decision label together.
    PROG_6 --> LAB101_TRAINING_COMPLETE
    PROG_7 --> LAB101_TRAINING_COMPLETE
    PROG_8 --> LAB101_TRAINING_COMPLETE

    %% Parallel tracks: training can proceed while badge access is pending.
    ORIENTATION --> CLASS_101
    ORIENTATION --> CORPORATE
    ORIENTATION --> PROGRAM

    %% Use a named link text color: hex colors here caused a Mermaid parse error.
    %% Keep edge styling global; numeric edge indexes break when connections move.
    linkStyle default stroke:#cbd5e1,stroke-width:2px,color:whitesmoke;

    %% Hide layout links even when the global edge style supplies a stroke color.
    classDef layoutOnly opacity:0;
    class prog_layout_13,prog_layout_35,prog_layout_57,prog_layout_24,prog_layout_46,prog_layout_68 layoutOnly;

    %% Shared dark palette: edit each semantic style here, not individual nodes.
    classDef orientation fill:#3b2563,stroke:#c4b5fd,color:#f5f3ff,stroke-width:2px;
    classDef trainingCourse fill:#164e63,stroke:#67e8f9,color:#ecfeff,stroke-width:2px;
    classDef requesterAction fill:#1e3a5f,stroke:#93c5fd,color:#eff6ff,stroke-width:2px;
    classDef approverAction fill:#581c67,stroke:#e879f9,color:#fdf4ff,stroke-width:2px;
    classDef securityAction fill:#312e81,stroke:#a5b4fc,color:#eef2ff,stroke-width:2px;
    classDef accessDecision fill:#5c3b0a,stroke:#fcd34d,color:#fffbeb,stroke-width:2px;
    classDef accessReady fill:#14532d,stroke:#86efac,color:#f0fdf4,stroke-width:2px;
    classDef accessBlocked fill:#7f1d1d,stroke:#fca5a5,color:#fef2f2,stroke-width:2px;
    classDef workstream fill:#111827,stroke:#64748b,color:#f8fafc,stroke-width:2px;

    %% Add new subgraph IDs here to keep workstream containers consistently styled.
    class LEVEL3_ACCESS,CORPORATE,PROGRAM,LAB101 workstream;

    %% Layout: keep this block after the connections and other subgraphs.
    %% This ordering was rendered and checked with corporate training on the far left.
    %% Course lists do not imply an order; add arrows only for actual prerequisites.
    subgraph CORPORATE["Corporate training"]
        CORP_1["CORP_TRAINING 1"]:::trainingCourse
        CORP_2["CORP_TRAINING 2"]:::trainingCourse
        CORP_3["CORP_TRAINING 3"]:::trainingCourse
        CORP_4["CORP_TRAINING 4"]:::trainingCourse
        CORP_5["CORP_TRAINING 5"]:::trainingCourse
        CORP_6["CORP_TRAINING 6"]:::trainingCourse
        CORP_7["CORP_TRAINING 7"]:::trainingCourse
        CORP_8["CORP_TRAINING 8"]:::trainingCourse
        CORP_9["CORP_TRAINING 9"]:::trainingCourse
        CORP_10["CORP_TRAINING 10"]:::trainingCourse
        CORP_11["CORP_TRAINING 11"]:::trainingCourse
        CORP_12["CORP_TRAINING 12"]:::trainingCourse
    end
```
