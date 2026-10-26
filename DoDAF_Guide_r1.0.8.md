# DoDAF 2.02 Guide — Viewpoints, Models, and Mermaid Examples

**Revision:** r1.0.8 · **Updated:** 2026-10-25 · **Framework baseline:** DoDAF v2.02 (approved August 2010)

A practical introduction to the Department of Defense Architecture Framework (DoDAF), its **eight viewpoints and 52 described models**, and the questions each viewpoint helps answer. A hypothetical, *unclassified* incident-coordination scenario illustrates architectural concepts through diagrams, tables, and traceability examples.

> **Scope and authority.** The names and intended purposes of the 52 DoDAF models are sourced from the official DoD CIO DoDAF 2.02 catalog. The diagrams, colors, scenario, matrices, and model-selection advice in this guide are **instructional examples**, not official DoD templates, approved designs, or proof of compliance. DoDAF is an architectural data framework; a collection of Mermaid pictures is not by itself a DoDAF-conformant architectural description.

## Contents

1. [What DoDAF is](#1-what-dodaf-is)
2. [Eight viewpoints at a glance](#2-eight-viewpoints-at-a-glance)
   - [2.1 DoDAF viewpoint and model maps](#21-dodaf-viewpoint-and-model-maps)
3. [A common example and diagram conventions](#3-a-common-example-and-diagram-conventions)
4. [Viewpoint details and example diagrams](#4-viewpoint-details-and-example-diagrams)
   - [4.1 All Viewpoint (AV)](#41-all-viewpoint-av)
   - [4.2 Capability Viewpoint (CV)](#42-capability-viewpoint-cv)
   - [4.3 Data and Information Viewpoint (DIV)](#43-data-and-information-viewpoint-div)
   - [4.4 Operational Viewpoint (OV)](#44-operational-viewpoint-ov)
   - [4.5 Project Viewpoint (PV)](#45-project-viewpoint-pv)
   - [4.6 Services Viewpoint (SvcV)](#46-services-viewpoint-svcv)
   - [4.7 Standards Viewpoint (StdV)](#47-standards-viewpoint-stdv)
   - [4.8 Systems Viewpoint (SV)](#48-systems-viewpoint-sv)
5. [How the viewpoints relate](#5-how-the-viewpoints-relate)
6. [Choosing models by question](#6-choosing-models-by-question)
7. [Architecture-development workflow](#7-architecture-development-workflow)
8. [Complete 52-model quick-reference index](#8-complete-52-model-quick-reference-index)
9. [References and diagram compatibility](#9-references-and-diagram-compatibility)

---

## 1. What DoDAF is

DoDAF organizes **architecture data** to help decision-makers understand *what capability is required; who performs which activities; what information is exchanged; which systems or services enable those activities; which standards constrain them; and which projects deliver them*.

- A **viewpoint** groups stakeholder concerns (for example, operational needs or technical services).
- A **view** is an actual representation of architectural data selected for a purpose.
- A **DoDAF-described model** (such as OV-2) is a named model type that can be represented graphically, textually, or in a matrix as appropriate.
- The **DoDAF Meta-model (DM2)** defines core architectural concepts, their relationships, and attributes. It is different from an individual project's **DIV-1 / DIV-2 / DIV-3** information models, although they are related.
- The **Physical Exchange Specification (PES)** supports exchange of architecture data. DoDAF conformance involves DM2-defined architectural data and exchange in accordance with the PES, not adopting one fixed diagramming notation.

**Important:** DoDAF is *fit-for-purpose*. Process owners may require particular architecture views, but the framework does not say that all 52 models must be built for every project. A Mermaid flowchart can be a good presentation while still omitting the machine-readable semantics, unique identifiers, attributes, rules, and traceability needed for rigorous architecture management.

## 2. Eight viewpoints at a glance

| Viewpoint | Prefix | Models | Main question |
|---|---|---:|---|
| All | AV | 2 | What is the architecture's scope, purpose, and shared vocabulary? |
| Capability | CV | 7 | What must the enterprise be able to do, when, and with what dependencies? |
| Data and Information | DIV | 3 | What information is needed, and what are its relationships and representations? |
| Operational | OV | 9 | Who does what, under which rules, and what resources are exchanged? |
| Project | PV | 3 | Which projects, milestones, and organizations deliver the capabilities? |
| Services | SvcV | 13 | Which services, service functions, and resource flows enable the operation? |
| Standards | StdV | 2 | Which standards apply now, and how might standards evolve? |
| Systems | SV | 13 | Which systems, functions, and interfaces enable the operation? |
| **Total** | | **52** | |

The Systems Viewpoint remains useful for systems-based and legacy descriptions; it is **not simply obsolete**. The DoDAF guidance emphasizes Services models as architectures transition toward service-oriented solutions, without implying that physical systems cease to matter.

### 2.1 DoDAF viewpoint and model maps

DoDAF 2.02 organizes **52 described models into eight viewpoints**. The first map shows all eight viewpoints at once. Each viewpoint then has a separate model tree, providing a readable way to locate a model before consulting the detailed descriptions in Section 4.

The connectors mean **belongs to**; they do not represent execution order, information exchange, system dependencies, or an architecture-development sequence. Labels inside the trees are deliberately short. The tables in Section 4 give each model's complete name and purpose.

#### 2.1.1 Viewpoint overview

The overview shows the eight viewpoints and their model counts.


```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 38
    wrappingWidth: 170
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeRoot: semantic node role, styled without classDef. */
    .node.nodeRoot .label-container {
      fill: aliceblue !important;
      stroke: steelblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeRoot .nodeLabel,
    .node.nodeRoot text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 19px !important;
      font-weight: 700 !important;
    }
    /* nodeCategory: semantic node role, styled without classDef. */
    .node.nodeCategory .label-container {
      fill: lightcyan !important;
      stroke: darkcyan !important;
      stroke-width: 2px !important;
    }
    .node.nodeCategory .nodeLabel,
    .node.nodeCategory text {
      color: darkslategray !important;
      fill: darkslategray !important;
      font-size: 15px !important;
      font-weight: 600 !important;
    }
---
%% Classification of all eight DoDAF viewpoints; lines mean membership.
flowchart TD
  DODAF_ROOT["DoDAF 2.02"]

  AV["AV: 2 models"]
  CV["CV: 7 models"]
  DIV["DIV: 3 models"]
  OV["OV: 9 models"]
  PV["PV: 3 models"]
  SVCV["SvcV: 13 models"]
  STDV["StdV: 2 models"]
  SV["SV: 13 models"]

  DODAF_ROOT --- AV
  DODAF_ROOT --- CV
  DODAF_ROOT --- DIV
  DODAF_ROOT --- OV
  DODAF_ROOT --- PV
  DODAF_ROOT --- SVCV
  DODAF_ROOT --- STDV
  DODAF_ROOT --- SV

  class DODAF_ROOT nodeRoot
  class AV,CV,DIV,OV,PV,SVCV,STDV,SV nodeCategory
```


#### 2.1.2 All Viewpoint (AV)

Each child belongs directly to this viewpoint.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 38
    wrappingWidth: 170
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeRoot: semantic node role, styled without classDef. */
    .node.nodeRoot .label-container {
      fill: aliceblue !important;
      stroke: steelblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeRoot .nodeLabel,
    .node.nodeRoot text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 19px !important;
      font-weight: 700 !important;
    }
    /* nodeModel: semantic node role, styled without classDef. */
    .node.nodeModel .label-container {
      fill: whitesmoke !important;
      stroke: slategray !important;
      stroke-width: 1.5px !important;
    }
    .node.nodeModel .nodeLabel,
    .node.nodeModel text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 14px !important;
    }
---
%% Classification tree for AV; editorial group names are navigation aids.
flowchart TD
  VIEWPOINT_AV["AV: All Viewpoint"]

  MODEL_AV_1["AV-1: Overview and summary"]
  MODEL_AV_2["AV-2: Integrated dictionary"]

  VIEWPOINT_AV --- MODEL_AV_1
  VIEWPOINT_AV --- MODEL_AV_2

  class VIEWPOINT_AV nodeRoot
  class MODEL_AV_1,MODEL_AV_2 nodeModel
```


#### 2.1.3 Capability Viewpoint (CV)

The intermediate headings organize related model types for easier reading; **they are editorial categories, not additional DoDAF viewpoints or official model levels**.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 38
    wrappingWidth: 170
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeRoot: semantic node role, styled without classDef. */
    .node.nodeRoot .label-container {
      fill: aliceblue !important;
      stroke: steelblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeRoot .nodeLabel,
    .node.nodeRoot text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 19px !important;
      font-weight: 700 !important;
    }
    /* nodeCategory: semantic node role, styled without classDef. */
    .node.nodeCategory .label-container {
      fill: lightcyan !important;
      stroke: darkcyan !important;
      stroke-width: 2px !important;
    }
    .node.nodeCategory .nodeLabel,
    .node.nodeCategory text {
      color: darkslategray !important;
      fill: darkslategray !important;
      font-size: 15px !important;
      font-weight: 600 !important;
    }
    /* nodeModel: semantic node role, styled without classDef. */
    .node.nodeModel .label-container {
      fill: whitesmoke !important;
      stroke: slategray !important;
      stroke-width: 1.5px !important;
    }
    .node.nodeModel .nodeLabel,
    .node.nodeModel text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 14px !important;
    }
---
%% Classification tree for CV; editorial group names are navigation aids.
flowchart TD
  VIEWPOINT_CV["CV: Capability Viewpoint"]

  CATEGORY_CV_01["Vision and structure"]
  MODEL_CV_1["CV-1: Vision"]
  MODEL_CV_2["CV-2: Capability taxonomy"]

  CATEGORY_CV_02["Phasing and dependencies"]
  MODEL_CV_3["CV-3: Capability phasing"]
  MODEL_CV_4["CV-4: Dependencies"]
  MODEL_CV_5["CV-5: Organization mapping"]

  CATEGORY_CV_03["Capability mappings"]
  MODEL_CV_6["CV-6: Operational activities"]
  MODEL_CV_7["CV-7: Services"]

  VIEWPOINT_CV --- CATEGORY_CV_01
  CATEGORY_CV_01 --- MODEL_CV_1
  CATEGORY_CV_01 --- MODEL_CV_2
  VIEWPOINT_CV --- CATEGORY_CV_02
  CATEGORY_CV_02 --- MODEL_CV_3
  CATEGORY_CV_02 --- MODEL_CV_4
  CATEGORY_CV_02 --- MODEL_CV_5
  VIEWPOINT_CV --- CATEGORY_CV_03
  CATEGORY_CV_03 --- MODEL_CV_6
  CATEGORY_CV_03 --- MODEL_CV_7

  class VIEWPOINT_CV nodeRoot
  class CATEGORY_CV_01,CATEGORY_CV_02,CATEGORY_CV_03 nodeCategory
  class MODEL_CV_1,MODEL_CV_2,MODEL_CV_3,MODEL_CV_4,MODEL_CV_5,MODEL_CV_6,MODEL_CV_7 nodeModel
```


#### 2.1.4 Data and Information Viewpoint (DIV)

Each child belongs directly to this viewpoint.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 38
    wrappingWidth: 170
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeRoot: semantic node role, styled without classDef. */
    .node.nodeRoot .label-container {
      fill: aliceblue !important;
      stroke: steelblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeRoot .nodeLabel,
    .node.nodeRoot text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 19px !important;
      font-weight: 700 !important;
    }
    /* nodeModel: semantic node role, styled without classDef. */
    .node.nodeModel .label-container {
      fill: whitesmoke !important;
      stroke: slategray !important;
      stroke-width: 1.5px !important;
    }
    .node.nodeModel .nodeLabel,
    .node.nodeModel text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 14px !important;
    }
---
%% Classification tree for DIV; editorial group names are navigation aids.
flowchart TD
  VIEWPOINT_DIV["DIV: Data and Information Viewpoint"]

  MODEL_DIV_1["DIV-1: Conceptual model"]
  MODEL_DIV_2["DIV-2: Logical model"]
  MODEL_DIV_3["DIV-3: Physical model"]

  VIEWPOINT_DIV --- MODEL_DIV_1
  VIEWPOINT_DIV --- MODEL_DIV_2
  VIEWPOINT_DIV --- MODEL_DIV_3

  class VIEWPOINT_DIV nodeRoot
  class MODEL_DIV_1,MODEL_DIV_2,MODEL_DIV_3 nodeModel
```


#### 2.1.5 Operational Viewpoint (OV)

The intermediate headings organize related model types for easier reading; **they are editorial categories, not additional DoDAF viewpoints or official model levels**.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 38
    wrappingWidth: 170
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeRoot: semantic node role, styled without classDef. */
    .node.nodeRoot .label-container {
      fill: aliceblue !important;
      stroke: steelblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeRoot .nodeLabel,
    .node.nodeRoot text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 19px !important;
      font-weight: 700 !important;
    }
    /* nodeCategory: semantic node role, styled without classDef. */
    .node.nodeCategory .label-container {
      fill: lightcyan !important;
      stroke: darkcyan !important;
      stroke-width: 2px !important;
    }
    .node.nodeCategory .nodeLabel,
    .node.nodeCategory text {
      color: darkslategray !important;
      fill: darkslategray !important;
      font-size: 15px !important;
      font-weight: 600 !important;
    }
    /* nodeModel: semantic node role, styled without classDef. */
    .node.nodeModel .label-container {
      fill: whitesmoke !important;
      stroke: slategray !important;
      stroke-width: 1.5px !important;
    }
    .node.nodeModel .nodeLabel,
    .node.nodeModel text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 14px !important;
    }
---
%% Classification tree for OV; editorial group names are navigation aids.
flowchart LR
  VIEWPOINT_OV["OV: Operational Viewpoint"]

  CATEGORY_OV_01["Concepts and interactions"]
  MODEL_OV_1["OV-1: Operational concept"]
  MODEL_OV_2["OV-2: Resource flows"]
  MODEL_OV_3["OV-3: Flow matrix"]
  MODEL_OV_4["OV-4: Organizations"]

  CATEGORY_OV_02["Activities"]
  MODEL_OV_5A["OV-5a: Activity decomposition"]
  MODEL_OV_5B["OV-5b: Activity model"]

  CATEGORY_OV_03["Rules and behavior"]
  MODEL_OV_6A["OV-6a: Rules"]
  MODEL_OV_6B["OV-6b: State transitions"]
  MODEL_OV_6C["OV-6c: Event trace"]

  VIEWPOINT_OV --- CATEGORY_OV_01
  CATEGORY_OV_01 --- MODEL_OV_1
  CATEGORY_OV_01 --- MODEL_OV_2
  CATEGORY_OV_01 --- MODEL_OV_3
  CATEGORY_OV_01 --- MODEL_OV_4
  VIEWPOINT_OV --- CATEGORY_OV_02
  CATEGORY_OV_02 --- MODEL_OV_5A
  CATEGORY_OV_02 --- MODEL_OV_5B
  VIEWPOINT_OV --- CATEGORY_OV_03
  CATEGORY_OV_03 --- MODEL_OV_6A
  CATEGORY_OV_03 --- MODEL_OV_6B
  CATEGORY_OV_03 --- MODEL_OV_6C

  class VIEWPOINT_OV nodeRoot
  class CATEGORY_OV_01,CATEGORY_OV_02,CATEGORY_OV_03 nodeCategory
  class MODEL_OV_1,MODEL_OV_2,MODEL_OV_3,MODEL_OV_4,MODEL_OV_5A,MODEL_OV_5B,MODEL_OV_6A,MODEL_OV_6B,MODEL_OV_6C nodeModel
```


#### 2.1.6 Project Viewpoint (PV)

Each child belongs directly to this viewpoint.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 38
    wrappingWidth: 170
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeRoot: semantic node role, styled without classDef. */
    .node.nodeRoot .label-container {
      fill: aliceblue !important;
      stroke: steelblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeRoot .nodeLabel,
    .node.nodeRoot text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 19px !important;
      font-weight: 700 !important;
    }
    /* nodeModel: semantic node role, styled without classDef. */
    .node.nodeModel .label-container {
      fill: whitesmoke !important;
      stroke: slategray !important;
      stroke-width: 1.5px !important;
    }
    .node.nodeModel .nodeLabel,
    .node.nodeModel text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 14px !important;
    }
---
%% Classification tree for PV; editorial group names are navigation aids.
flowchart TD
  VIEWPOINT_PV["PV: Project Viewpoint"]

  MODEL_PV_1["PV-1: Project relationships"]
  MODEL_PV_2["PV-2: Timelines"]
  MODEL_PV_3["PV-3: Capability mapping"]

  VIEWPOINT_PV --- MODEL_PV_1
  VIEWPOINT_PV --- MODEL_PV_2
  VIEWPOINT_PV --- MODEL_PV_3

  class VIEWPOINT_PV nodeRoot
  class MODEL_PV_1,MODEL_PV_2,MODEL_PV_3 nodeModel
```


#### 2.1.7 Services Viewpoint (SvcV)

The intermediate headings organize related model types for easier reading; **they are editorial categories, not additional DoDAF viewpoints or official model levels**.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 38
    wrappingWidth: 170
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeRoot: semantic node role, styled without classDef. */
    .node.nodeRoot .label-container {
      fill: aliceblue !important;
      stroke: steelblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeRoot .nodeLabel,
    .node.nodeRoot text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 19px !important;
      font-weight: 700 !important;
    }
    /* nodeCategory: semantic node role, styled without classDef. */
    .node.nodeCategory .label-container {
      fill: lightcyan !important;
      stroke: darkcyan !important;
      stroke-width: 2px !important;
    }
    .node.nodeCategory .nodeLabel,
    .node.nodeCategory text {
      color: darkslategray !important;
      fill: darkslategray !important;
      font-size: 15px !important;
      font-weight: 600 !important;
    }
    /* nodeModel: semantic node role, styled without classDef. */
    .node.nodeModel .label-container {
      fill: whitesmoke !important;
      stroke: slategray !important;
      stroke-width: 1.5px !important;
    }
    .node.nodeModel .nodeLabel,
    .node.nodeModel text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 14px !important;
    }
---
%% Classification tree for SvcV; editorial group names are navigation aids.
flowchart LR
  VIEWPOINT_SVCV["SvcV: Services Viewpoint"]

  CATEGORY_SVCV_01["Service context and flows"]
  MODEL_SVCV_1["SvcV-1: Service context"]
  MODEL_SVCV_2["SvcV-2: Resource flows"]
  MODEL_SVCV_3A["SvcV-3a: Systems / services"]
  MODEL_SVCV_3B["SvcV-3b: Services / services"]

  CATEGORY_SVCV_02["Functions and mapping"]
  MODEL_SVCV_4["SvcV-4: Functions"]
  MODEL_SVCV_5["SvcV-5: Activity mapping"]
  MODEL_SVCV_6["SvcV-6: Flow matrix"]

  CATEGORY_SVCV_03["Measures and change"]
  MODEL_SVCV_7["SvcV-7: Measures"]
  MODEL_SVCV_8["SvcV-8: Evolution"]
  MODEL_SVCV_9["SvcV-9: Technology forecast"]

  CATEGORY_SVCV_04["Rules and behavior"]
  MODEL_SVCV_10A["SvcV-10a: Rules"]
  MODEL_SVCV_10B["SvcV-10b: State transitions"]
  MODEL_SVCV_10C["SvcV-10c: Event trace"]

  VIEWPOINT_SVCV --- CATEGORY_SVCV_01
  CATEGORY_SVCV_01 --- MODEL_SVCV_1
  CATEGORY_SVCV_01 --- MODEL_SVCV_2
  CATEGORY_SVCV_01 --- MODEL_SVCV_3A
  CATEGORY_SVCV_01 --- MODEL_SVCV_3B
  VIEWPOINT_SVCV --- CATEGORY_SVCV_02
  CATEGORY_SVCV_02 --- MODEL_SVCV_4
  CATEGORY_SVCV_02 --- MODEL_SVCV_5
  CATEGORY_SVCV_02 --- MODEL_SVCV_6
  VIEWPOINT_SVCV --- CATEGORY_SVCV_03
  CATEGORY_SVCV_03 --- MODEL_SVCV_7
  CATEGORY_SVCV_03 --- MODEL_SVCV_8
  CATEGORY_SVCV_03 --- MODEL_SVCV_9
  VIEWPOINT_SVCV --- CATEGORY_SVCV_04
  CATEGORY_SVCV_04 --- MODEL_SVCV_10A
  CATEGORY_SVCV_04 --- MODEL_SVCV_10B
  CATEGORY_SVCV_04 --- MODEL_SVCV_10C

  class VIEWPOINT_SVCV nodeRoot
  class CATEGORY_SVCV_01,CATEGORY_SVCV_02,CATEGORY_SVCV_03,CATEGORY_SVCV_04 nodeCategory
  class MODEL_SVCV_1,MODEL_SVCV_2,MODEL_SVCV_3A,MODEL_SVCV_3B,MODEL_SVCV_4,MODEL_SVCV_5,MODEL_SVCV_6,MODEL_SVCV_7,MODEL_SVCV_8,MODEL_SVCV_9,MODEL_SVCV_10A,MODEL_SVCV_10B,MODEL_SVCV_10C nodeModel
```


#### 2.1.8 Standards Viewpoint (StdV)

Each child belongs directly to this viewpoint.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 38
    wrappingWidth: 170
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeRoot: semantic node role, styled without classDef. */
    .node.nodeRoot .label-container {
      fill: aliceblue !important;
      stroke: steelblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeRoot .nodeLabel,
    .node.nodeRoot text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 19px !important;
      font-weight: 700 !important;
    }
    /* nodeModel: semantic node role, styled without classDef. */
    .node.nodeModel .label-container {
      fill: whitesmoke !important;
      stroke: slategray !important;
      stroke-width: 1.5px !important;
    }
    .node.nodeModel .nodeLabel,
    .node.nodeModel text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 14px !important;
    }
---
%% Classification tree for StdV; editorial group names are navigation aids.
flowchart TD
  VIEWPOINT_STDV["StdV: Standards Viewpoint"]

  MODEL_STDV_1["StdV-1: Standards profile"]
  MODEL_STDV_2["StdV-2: Standards forecast"]

  VIEWPOINT_STDV --- MODEL_STDV_1
  VIEWPOINT_STDV --- MODEL_STDV_2

  class VIEWPOINT_STDV nodeRoot
  class MODEL_STDV_1,MODEL_STDV_2 nodeModel
```


#### 2.1.9 Systems Viewpoint (SV)

The intermediate headings organize related model types for easier reading; **they are editorial categories, not additional DoDAF viewpoints or official model levels**.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 38
    wrappingWidth: 170
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeRoot: semantic node role, styled without classDef. */
    .node.nodeRoot .label-container {
      fill: aliceblue !important;
      stroke: steelblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeRoot .nodeLabel,
    .node.nodeRoot text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 19px !important;
      font-weight: 700 !important;
    }
    /* nodeCategory: semantic node role, styled without classDef. */
    .node.nodeCategory .label-container {
      fill: lightcyan !important;
      stroke: darkcyan !important;
      stroke-width: 2px !important;
    }
    .node.nodeCategory .nodeLabel,
    .node.nodeCategory text {
      color: darkslategray !important;
      fill: darkslategray !important;
      font-size: 15px !important;
      font-weight: 600 !important;
    }
    /* nodeModel: semantic node role, styled without classDef. */
    .node.nodeModel .label-container {
      fill: whitesmoke !important;
      stroke: slategray !important;
      stroke-width: 1.5px !important;
    }
    .node.nodeModel .nodeLabel,
    .node.nodeModel text {
      color: midnightblue !important;
      fill: midnightblue !important;
      font-size: 14px !important;
    }
---
%% Classification tree for SV; editorial group names are navigation aids.
flowchart LR
  VIEWPOINT_SV["SV: Systems Viewpoint"]

  CATEGORY_SV_01["Systems and flows"]
  MODEL_SV_1["SV-1: Interfaces"]
  MODEL_SV_2["SV-2: Resource flows"]
  MODEL_SV_3["SV-3: System matrix"]

  CATEGORY_SV_02["Functions and mapping"]
  MODEL_SV_4["SV-4: Functions"]
  MODEL_SV_5A["SV-5a: Activity / function"]
  MODEL_SV_5B["SV-5b: Activity / system"]
  MODEL_SV_6["SV-6: Flow matrix"]

  CATEGORY_SV_03["Measures and change"]
  MODEL_SV_7["SV-7: Measures"]
  MODEL_SV_8["SV-8: Evolution"]
  MODEL_SV_9["SV-9: Technology forecast"]

  CATEGORY_SV_04["Rules and behavior"]
  MODEL_SV_10A["SV-10a: Rules"]
  MODEL_SV_10B["SV-10b: State transitions"]
  MODEL_SV_10C["SV-10c: Event trace"]

  VIEWPOINT_SV --- CATEGORY_SV_01
  CATEGORY_SV_01 --- MODEL_SV_1
  CATEGORY_SV_01 --- MODEL_SV_2
  CATEGORY_SV_01 --- MODEL_SV_3
  VIEWPOINT_SV --- CATEGORY_SV_02
  CATEGORY_SV_02 --- MODEL_SV_4
  CATEGORY_SV_02 --- MODEL_SV_5A
  CATEGORY_SV_02 --- MODEL_SV_5B
  CATEGORY_SV_02 --- MODEL_SV_6
  VIEWPOINT_SV --- CATEGORY_SV_03
  CATEGORY_SV_03 --- MODEL_SV_7
  CATEGORY_SV_03 --- MODEL_SV_8
  CATEGORY_SV_03 --- MODEL_SV_9
  VIEWPOINT_SV --- CATEGORY_SV_04
  CATEGORY_SV_04 --- MODEL_SV_10A
  CATEGORY_SV_04 --- MODEL_SV_10B
  CATEGORY_SV_04 --- MODEL_SV_10C

  class VIEWPOINT_SV nodeRoot
  class CATEGORY_SV_01,CATEGORY_SV_02,CATEGORY_SV_03,CATEGORY_SV_04 nodeCategory
  class MODEL_SV_1,MODEL_SV_2,MODEL_SV_3,MODEL_SV_4,MODEL_SV_5A,MODEL_SV_5B,MODEL_SV_6,MODEL_SV_7,MODEL_SV_8,MODEL_SV_9,MODEL_SV_10A,MODEL_SV_10B,MODEL_SV_10C nodeModel
```


Use the diagrams to locate a model by its identifier, then consult the corresponding table in [Section 4](#4-viewpoint-details-and-example-diagrams) for the formal name, explanation, and examples.

## 3. A common example and diagram conventions

### Hypothetical use case: multi-site incident coordination

A reporter at **Site A** submits an incident report. An **operations center** reviews it and sends an approved notification to a **responder at Site B**, who acknowledges receipt. The architecture needs submission, review, delivery, and an audit trail. The example is deliberately generic: no real unit, system, network, authority, required security control, or compliance assertion is depicted.

The eight viewpoints will describe different aspects of this *same* scenario so they can be compared directly.

**How to read the diagrams:** Solid arrows mean the *labeled* direction of an activity, dependency, message, or flow; simple lines mean association; dotted arrows mean an illustrative constraint or cross-reference (not a data flow). Blue boxes identify the diagram's main subjects, teal boxes show supporting elements, amber boxes highlight constraints or context, and gray boxes are neutral. **Colors are learning aids, not DoDAF symbology.** When a label states TLS, it is an *example design choice*, not a statement about deployed or approved security. A box enclosing nodes shows grouping, not necessarily a security boundary.

**Reading order:** Flowcharts are arranged from top to bottom. Follow the labels on each arrow to distinguish operational flows, dependencies, architectural mappings, and constraints; arrows have different meanings in different models.

---

## 4. Viewpoint details and example diagrams

### 4.1 All Viewpoint (AV)

**Question:** What architectural effort are we describing, why, for whom, and using what vocabulary?

| Model | Official name | What it covers |
|---|---|---|
| AV-1 | Overview and Summary Information | Purpose, scope, stakeholders, objectives, assumptions, context, and high-level summary |
| AV-2 | Integrated Dictionary | Defined names and terms used by the architecture; coherent architectural vocabulary |

**Example — AV-1-style architecture framing:** The central description is scoped and bounded by stakeholder needs; this is *not* a network or data-flow diagram.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeFocus: semantic node role, styled without classDef. */
    .node.nodeFocus .label-container {
      fill: aliceblue !important;
      stroke: royalblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeFocus .nodeLabel,
    .node.nodeFocus text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
    /* nodeSupport: semantic node role, styled without classDef. */
    .node.nodeSupport .label-container {
      fill: honeydew !important;
      stroke: teal !important;
      stroke-width: 2px !important;
    }
    .node.nodeSupport .nodeLabel,
    .node.nodeSupport text {
      color: darkslategray !important;
      fill: darkslategray !important;
    }
    /* nodeConstraint: semantic node role, styled without classDef. */
    .node.nodeConstraint .label-container {
      fill: lemonchiffon !important;
      stroke: darkgoldenrod !important;
      stroke-width: 2px !important;
    }
    .node.nodeConstraint .nodeLabel,
    .node.nodeConstraint text {
      color: saddlebrown !important;
      fill: saddlebrown !important;
    }
---
%% AV-1-style scope, objective and vocabulary for the example.
flowchart TD
  STAKEHOLDER["Stakeholder: Operations leadership"]
  ARCH_DESCRIPTION["Architecture: Cross-site incident coordination"]
  MISSION_GOAL["Goal: Timely, accountable incident coordination"]
  ARCH_SCOPE["In scope: Report, review, notify, acknowledge"]
  SCOPE_EXCLUSION["Out of scope: Sensor acquisition and physical response"]
  VOCABULARY["AV-2 definitions: Incident, Report, Notice, Acknowledgement"]

  STAKEHOLDER -->|"Sets decision questions"| ARCH_DESCRIPTION
  ARCH_DESCRIPTION -->|"Pursues"| MISSION_GOAL
  ARCH_DESCRIPTION -->|"Includes"| ARCH_SCOPE
  ARCH_DESCRIPTION -.->|"Excludes"| SCOPE_EXCLUSION
  ARCH_DESCRIPTION ---|"Uses defined terms"| VOCABULARY

  class ARCH_DESCRIPTION,MISSION_GOAL nodeFocus
  class STAKEHOLDER,ARCH_SCOPE,VOCABULARY nodeSupport
  class SCOPE_EXCLUSION nodeConstraint
```

**Reading it:** AV-1 helps a reviewer judge whether other views answer the right decision question. AV-2 should maintain stable, approved definitions outside the diagram; a short label is not a complete dictionary entry. Record the architectural baseline (`As-Is`, `To-Be`, or transition) and revision status in the real AV-1.

### 4.2 Capability Viewpoint (CV)

**Question:** Which capabilities are required, when are they required, what depends on what, and which services or organizations relate to them?

| Model | Official name | What it covers |
|---|---|---|
| CV-1 | Vision | Strategic goals and the scope of transformational capabilities |
| CV-2 | Capability Taxonomy | Hierarchical decomposition of capabilities |
| CV-3 | Capability Phasing | Capability increments across phases or dates; gaps/overlaps can be analyzed |
| CV-4 | Capability Dependencies | Dependency relationships between capabilities |
| CV-5 | Capability to Organizational Development Mapping | Capabilities planned for fielding to organizations in a particular phase |
| CV-6 | Capability to Operational Activities Mapping | Which operational activities are supported by which capabilities |
| CV-7 | Capability to Services Mapping | Which services are enabled by capabilities |

**Example — CV-2 capability taxonomy:** The links here mean **is decomposed into**, not message traffic or execution order.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeFocus: semantic node role, styled without classDef. */
    .node.nodeFocus .label-container {
      fill: aliceblue !important;
      stroke: royalblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeFocus .nodeLabel,
    .node.nodeFocus text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
    /* nodeSupport: semantic node role, styled without classDef. */
    .node.nodeSupport .label-container {
      fill: honeydew !important;
      stroke: teal !important;
      stroke-width: 2px !important;
    }
    .node.nodeSupport .nodeLabel,
    .node.nodeSupport text {
      color: darkslategray !important;
      fill: darkslategray !important;
    }
---
%% CV-2-style taxonomy; parent capability decomposed into subordinate capabilities.
flowchart LR
  CAP_COORDINATE["Secure incident coordination capability"]
  CAP_SUBMIT["Submit incident reports"]
  CAP_REVIEW["Review and authorize reports"]
  CAP_NOTIFY["Distribute approved notices"]
  CAP_AUDIT["Maintain accountability records"]

  CAP_COORDINATE -->|"Includes"| CAP_SUBMIT
  CAP_COORDINATE -->|"Includes"| CAP_REVIEW
  CAP_COORDINATE -->|"Includes"| CAP_NOTIFY
  CAP_COORDINATE -->|"Includes"| CAP_AUDIT

  class CAP_COORDINATE nodeFocus
  class CAP_SUBMIT,CAP_REVIEW,CAP_NOTIFY,CAP_AUDIT nodeSupport
```

**How the capability models differ:** **CV-2** breaks a broad capability into its constituent capabilities, while **CV-4** records dependencies between capabilities—for example, *Distribute approved notices* depends on *Review and authorize reports*. **CV-3** shows when capabilities become available; **CV-5** identifies the organizations to which capabilities are planned to be fielded. Taken together, these models can help reveal capability gaps and overlaps.

Illustrative relationships in this scenario:

| Relationship | Model | Example |
|---|---|---|
| Capability → operational activity | CV-6 | Submit reports → Record incoming incident |
| Capability → service | CV-7 | Distribute notices → Notification service |
| Capability → organizational fielding | CV-5 | Operations center → Review capability in planned phase |

### 4.3 Data and Information Viewpoint (DIV)

**Question:** What information is understood by the business, what are its rules and attributes, and how will its logical information be physically represented?

| Model | Official name | What it covers |
|---|---|---|
| DIV-1 | Conceptual Data Model | High-level information concepts and relationships |
| DIV-2 | Logical Data Model | Detailed entities, attributes, structural rules, and relationships independently of technology |
| DIV-3 | Physical Data Model | Concrete exchange formats, file structures, database schemas, or other implementations |

The progression is **conceptual → logical → physical**. These are three levels *within one viewpoint*, not three separate DoDAF viewpoints. The diagrams below show the *same* information at increasing levels of specificity.

#### DIV-1 — Conceptual level

**Example:** An incident may have one or more reports; an incident can receive acknowledgements. We focus on concepts rather than column types.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeFocus: semantic node role, styled without classDef. */
    .node.nodeFocus .label-container {
      fill: aliceblue !important;
      stroke: royalblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeFocus .nodeLabel,
    .node.nodeFocus text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
    /* nodeSupport: semantic node role, styled without classDef. */
    .node.nodeSupport .label-container {
      fill: honeydew !important;
      stroke: teal !important;
      stroke-width: 2px !important;
    }
    .node.nodeSupport .nodeLabel,
    .node.nodeSupport text {
      color: darkslategray !important;
      fill: darkslategray !important;
    }
---
%% DIV-1 conceptual information relationships, not implementation schema.
flowchart TD
  INCIDENT["Incident"]
  REPORT["Report"]
  ACKNOWLEDGEMENT["Acknowledgement"]

  INCIDENT ---|"Is described by"| REPORT
  INCIDENT ---|"Is acknowledged through"| ACKNOWLEDGEMENT

  class INCIDENT nodeFocus
  class REPORT,ACKNOWLEDGEMENT nodeSupport
```

#### DIV-2 — Logical level

**Example:** Business-level fields and cardinalities are explicit, without choosing a database engine or wire format. The `one-to-zero-or-many` relations below are **illustrative business rules**, not DoDAF-mandated rules.

```mermaid
---
# Diagram configuration is self-contained; ELK is specific to flowcharts.
config:
  theme: base
  look: classic
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryTextColor: "#0f172a"
    textColor: "#0f172a"
    lineColor: "#475569"
  # Entity and attribute colors are CSS named colors; only theme-variable
  # calculations retain their required quoted hex values.
  er:
    fill: whitesmoke
    stroke: slategray
  themeCSS: |
    /* Explicit opaque canvas: themeVariables.background is not SVG paint. */
    svg {
      background-color: white !important;
    }
    /* Classic ER entity headers, attributes, labels, and connectors. */
    .er.entityBox {
      fill: aliceblue !important;
      stroke: steelblue !important;
    }
    .er.attributeBoxEven {
      fill: whitesmoke !important;
      stroke: slategray !important;
    }
    .er.attributeBoxOdd {
      fill: white !important;
      stroke: slategray !important;
    }
    .er.entityLabel,
    .er.relationshipLabel,
    .er text {
      fill: midnightblue !important;
      color: midnightblue !important;
    }
    .er.relationshipLabelBox {
      fill: white !important;
    }
    .er.relationshipLine {
      stroke: slategray !important;
    }
---
%% DIV-2 illustrative logical entities and relationships.
erDiagram
  INCIDENT ||--o{ REPORT : "has reports"
  INCIDENT ||--o{ ACKNOWLEDGEMENT : "receives acknowledgements"
  INCIDENT {
    string incident_identifier
    datetime occurred_at
    string incident_status
  }
  REPORT {
    string report_identifier
    string incident_identifier
    string author_role
    string narrative
  }
  ACKNOWLEDGEMENT {
    string acknowledgement_identifier
    string incident_identifier
    string responder_role
    datetime acknowledged_at
  }
```

#### DIV-3 — Physical level

**Example:** This model *chooses* a hypothetical relational implementation. The types, names, primary keys, and foreign keys below are **sample design decisions**. DIV-3 could instead depict a message schema or file format.

```mermaid
---
# Diagram configuration is self-contained; ELK is specific to flowcharts.
config:
  theme: base
  look: classic
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryTextColor: "#0f172a"
    textColor: "#0f172a"
    lineColor: "#475569"
  # Entity and attribute colors are CSS named colors; only theme-variable
  # calculations retain their required quoted hex values.
  er:
    fill: whitesmoke
    stroke: slategray
  themeCSS: |
    /* Explicit opaque canvas: themeVariables.background is not SVG paint. */
    svg {
      background-color: white !important;
    }
    /* Classic ER entity headers, attributes, labels, and connectors. */
    .er.entityBox {
      fill: aliceblue !important;
      stroke: steelblue !important;
    }
    .er.attributeBoxEven {
      fill: whitesmoke !important;
      stroke: slategray !important;
    }
    .er.attributeBoxOdd {
      fill: white !important;
      stroke: slategray !important;
    }
    .er.entityLabel,
    .er.relationshipLabel,
    .er text {
      fill: midnightblue !important;
      color: midnightblue !important;
    }
    .er.relationshipLabelBox {
      fill: white !important;
    }
    .er.relationshipLine {
      stroke: slategray !important;
    }
---
%% DIV-3 illustrative physical relational design; types and keys are not normative.
erDiagram
  INCIDENT_RECORD ||--o{ REPORT_RECORD : "incident_id"
  INCIDENT_RECORD ||--o{ ACK_RECORD : "incident_id"
  INCIDENT_RECORD {
    uuid incident_id PK
    timestamp occurred_at
    varchar status_code
  }
  REPORT_RECORD {
    uuid report_id PK
    uuid incident_id FK
    varchar author_role
    text narrative
  }
  ACK_RECORD {
    uuid acknowledgement_id PK
    uuid incident_id FK
    varchar responder_role
    timestamp acknowledged_at
  }
```

**Critical distinction:** DIV-1/2/3 describe information **in the architecture being modeled**. DM2 itself also has conceptual/logical levels plus a **PES for exchange of architecture metadata**. A project's incident-report SQL schema is **not** the DM2 PES. Physical design refinements should remain traceable to the logical meanings; physical optimization should not silently change business semantics.

### 4.4 Operational Viewpoint (OV)

**Question:** How do people and organizations accomplish the mission, exchange resources, and respond to events—without prematurely fixing a particular system design?

| Model | Official name | What it covers |
|---|---|---|
| OV-1 | High-Level Operational Concept Graphic | Broad concept of the operation |
| OV-2 | Operational Resource Flow Description | Operational activities/performers and resource flows |
| OV-3 | Operational Resource Flow Matrix | Resource exchanges and their characteristics in a matrix |
| OV-4 | Organizational Relationships Chart | Organizational roles and relationships |
| OV-5a | Operational Activity Decomposition Tree | Hierarchy of activities |
| OV-5b | Operational Activity Model | Activities, inputs, outputs, and their relationships |
| OV-6a | Operational Rules Model | Mission/business rules that constrain activities |
| OV-6b | State Transition Description | Operational-state changes resulting from events |
| OV-6c | Event-Trace Description | Time-ordered operational interactions |

**Example — OV-1-like operational concept:** The performers and exchanged items are operationally defined; do **not** mistake each performer for a specific server or software product.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeFocus: semantic node role, styled without classDef. */
    .node.nodeFocus .label-container {
      fill: aliceblue !important;
      stroke: royalblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeFocus .nodeLabel,
    .node.nodeFocus text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
    /* nodeSupport: semantic node role, styled without classDef. */
    .node.nodeSupport .label-container {
      fill: honeydew !important;
      stroke: teal !important;
      stroke-width: 2px !important;
    }
    .node.nodeSupport .nodeLabel,
    .node.nodeSupport text {
      color: darkslategray !important;
      fill: darkslategray !important;
    }
    /* groupScope: grouping, not a security boundary. */
    .cluster.groupScope rect {
      fill: white !important;
      stroke: slategray !important;
      stroke-width: 1px !important;
    }
    .cluster.groupScope .nodeLabel,
    .cluster.groupScope text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
---
%% OV-1-style operational concept across three participant roles.
flowchart TD
  subgraph SG_SITE_A["Site A"]
    SITE_A_REPORTER["Reporter"]
  end
  subgraph SG_OPERATIONS["Operations center"]
    OPERATIONS_REVIEWER["Operations reviewer"]
  end
  subgraph SG_SITE_B["Site B"]
    SITE_B_RESPONDER["Responder"]
  end

  SITE_A_REPORTER -->|"Incident report"| OPERATIONS_REVIEWER
  OPERATIONS_REVIEWER -->|"Approved notice"| SITE_B_RESPONDER
  SITE_B_RESPONDER -->|"Acknowledgement"| OPERATIONS_REVIEWER

  class OPERATIONS_REVIEWER nodeFocus
  class SITE_A_REPORTER,SITE_B_RESPONDER nodeSupport
  class SG_SITE_A,SG_OPERATIONS,SG_SITE_B groupScope
```

**Example — OV-5b-like activity behavior:** These boxes are **operational activities**, not software services. The rule is illustrative: a report is approved only if sufficient for distribution.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeFocus: semantic node role, styled without classDef. */
    .node.nodeFocus .label-container {
      fill: aliceblue !important;
      stroke: royalblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeFocus .nodeLabel,
    .node.nodeFocus text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
    /* nodeSupport: semantic node role, styled without classDef. */
    .node.nodeSupport .label-container {
      fill: honeydew !important;
      stroke: teal !important;
      stroke-width: 2px !important;
    }
    .node.nodeSupport .nodeLabel,
    .node.nodeSupport text {
      color: darkslategray !important;
      fill: darkslategray !important;
    }
    /* nodeConstraint: semantic node role, styled without classDef. */
    .node.nodeConstraint .label-container {
      fill: lemonchiffon !important;
      stroke: darkgoldenrod !important;
      stroke-width: 2px !important;
    }
    .node.nodeConstraint .nodeLabel,
    .node.nodeConstraint text {
      color: saddlebrown !important;
      fill: saddlebrown !important;
    }
---
%% OV-5b-style operational activity path with a decision rule.
flowchart TD
  ACT_RECORD["Record report"]
  ACT_REVIEW["Review report"]
  RULE_SUFFICIENT{"Sufficient information?"}
  ACT_CORRECT["Request clarification"]
  ACT_APPROVE["Approve notice"]
  ACT_DISTRIBUTE["Distribute notice"]
  ACT_ACK["Record acknowledgement"]

  ACT_RECORD --> ACT_REVIEW
  ACT_REVIEW --> RULE_SUFFICIENT
  RULE_SUFFICIENT -->|"No"| ACT_CORRECT
  ACT_CORRECT -->|"Updated report"| ACT_REVIEW
  RULE_SUFFICIENT -->|"Yes"| ACT_APPROVE
  ACT_APPROVE --> ACT_DISTRIBUTE
  ACT_DISTRIBUTE --> ACT_ACK

  class ACT_RECORD,ACT_REVIEW,ACT_APPROVE,ACT_DISTRIBUTE nodeFocus
  class ACT_CORRECT,ACT_ACK nodeSupport
  class RULE_SUFFICIENT nodeConstraint
```

**Example — OV-6c-like operational event trace:** It follows an ordered *business exchange*, without claiming particular protocols, software, or elapsed times.

```mermaid
---
# Diagram configuration is self-contained; ELK is specific to flowcharts.
config:
  theme: base
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryTextColor: "#0f172a"
    textColor: "#0f172a"
    lineColor: "#475569"
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
---
%% OV-6c operational participants and time-ordered messages.
sequenceDiagram
  autonumber
  participant SITE_A_REPORTER as Site A reporter
  participant OPERATIONS_REVIEWER as Operations reviewer
  participant SITE_B_RESPONDER as Site B responder
  SITE_A_REPORTER->>OPERATIONS_REVIEWER: Submit incident report
  OPERATIONS_REVIEWER->>OPERATIONS_REVIEWER: Review and authorize
  OPERATIONS_REVIEWER->>SITE_B_RESPONDER: Send approved notice
  SITE_B_RESPONDER-->>OPERATIONS_REVIEWER: Acknowledge receipt
```

**Related forms:** OV-3 is more naturally a table of exchange attributes (sender, receiver, resource, condition, timeliness); OV-6a is often a written rule set; OV-6b is well suited to a state diagram. No one drawing replaces all OV models.

### 4.5 Project Viewpoint (PV)

**Question:** Which projects deliver needed capabilities, when do they deliver them, and what dependencies/organizational relationships affect execution?

| Model | Official name | What it covers |
|---|---|---|
| PV-1 | Project Portfolio Relationships | Relationships among projects, organizations, and portfolio management |
| PV-2 | Project Timelines | Project milestones, timing, and dependencies |
| PV-3 | Project to Capability Mapping | Traceability between projects/programs and delivered capabilities |

**Example — PV-3-style project/capability map:** Projects are delivery vehicles; they are **not** the capabilities themselves. Every item is fictional.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeFocus: semantic node role, styled without classDef. */
    .node.nodeFocus .label-container {
      fill: aliceblue !important;
      stroke: royalblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeFocus .nodeLabel,
    .node.nodeFocus text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
    /* nodeSupport: semantic node role, styled without classDef. */
    .node.nodeSupport .label-container {
      fill: honeydew !important;
      stroke: teal !important;
      stroke-width: 2px !important;
    }
    .node.nodeSupport .nodeLabel,
    .node.nodeSupport text {
      color: darkslategray !important;
      fill: darkslategray !important;
    }
---
%% PV-3-style mapping of hypothetical projects to capabilities.
flowchart TD
  PROJECT_INTAKE["Project: Reporting workflow"]
  PROJECT_DELIVERY["Project: Notification integration"]
  PROJECT_ACCOUNTABILITY["Project: Audit logging"]
  CAP_SUBMIT["Capability: Submit reports"]
  CAP_NOTIFY["Capability: Distribute notices"]
  CAP_AUDIT["Capability: Maintain accountability"]

  PROJECT_INTAKE -->|"Delivers"| CAP_SUBMIT
  PROJECT_DELIVERY -->|"Delivers"| CAP_NOTIFY
  PROJECT_ACCOUNTABILITY -->|"Delivers"| CAP_AUDIT

  class PROJECT_INTAKE,PROJECT_DELIVERY,PROJECT_ACCOUNTABILITY nodeFocus
  class CAP_SUBMIT,CAP_NOTIFY,CAP_AUDIT nodeSupport
```

A **PV-2** would add actual project milestone dates and dependencies. For example, a notional schedule might have *approve requirements → build workflow → integrate notifications → conduct operational acceptance*. The PV-2 delivery dates should be reconciled with **CV-3 capability phasing**; a project completion does not automatically mean an operational capability is fielded.

### 4.6 Services Viewpoint (SvcV)

**Question:** Which logical services and service functions provide reusable behavior, which resource flows connect them, and what operational activities do they support?

| Model | Official name | What it covers |
|---|---|---|
| SvcV-1 | Services Context Description | Services, service items, and interconnections |
| SvcV-2 | Services Resource Flow Description | Resources exchanged between services |
| SvcV-3a | Systems-Services Matrix | Relationships between systems and services |
| SvcV-3b | Services-Services Matrix | Relationships between services |
| SvcV-4 | Services Functionality Description | Service functions and data flows |
| SvcV-5 | Operational Activity to Services Traceability Matrix | Map services/service functions to operational activities |
| SvcV-6 | Services Resource Flow Matrix | Details and attributes of service resource exchanges |
| SvcV-7 | Services Measures Matrix | Measures of services and related model elements |
| SvcV-8 | Services Evolution Description | Service evolution/migration plans |
| SvcV-9 | Services Technology & Skills Forecast | Future technologies/skills affecting services |
| SvcV-10a | Services Rules Model | Constraints on service functionality |
| SvcV-10b | Services State Transition Description | Service responses to events expressed as states |
| SvcV-10c | Services Event-Trace Description | Sequence of interactions among services |

**Example — SvcV-1-style service context:** This is a **logical service design**. A service need not equal one virtual machine, product, IP address, or physical device.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeFocus: semantic node role, styled without classDef. */
    .node.nodeFocus .label-container {
      fill: aliceblue !important;
      stroke: royalblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeFocus .nodeLabel,
    .node.nodeFocus text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
    /* nodeSupport: semantic node role, styled without classDef. */
    .node.nodeSupport .label-container {
      fill: honeydew !important;
      stroke: teal !important;
      stroke-width: 2px !important;
    }
    .node.nodeSupport .nodeLabel,
    .node.nodeSupport text {
      color: darkslategray !important;
      fill: darkslategray !important;
    }
---
%% SvcV-1-style logical services and service-to-service flows.
flowchart TD
  SERVICE_SUBMISSION["Submission service"]
  SERVICE_VALIDATION["Review workflow service"]
  SERVICE_NOTIFICATION["Notification service"]
  SERVICE_AUDIT["Audit service"]

  SERVICE_SUBMISSION -->|"Submitted report"| SERVICE_VALIDATION
  SERVICE_VALIDATION -->|"Authorized notice"| SERVICE_NOTIFICATION
  SERVICE_SUBMISSION -->|"Submission event"| SERVICE_AUDIT
  SERVICE_VALIDATION -->|"Authorization event"| SERVICE_AUDIT
  SERVICE_NOTIFICATION -->|"Delivery event"| SERVICE_AUDIT

  class SERVICE_SUBMISSION,SERVICE_VALIDATION,SERVICE_NOTIFICATION nodeFocus
  class SERVICE_AUDIT nodeSupport
```

**Interpretation:** SvcV-2 would add flow specifications and possibly ports/protocols. SvcV-5 would map *Review report* (OV-5b) to the *Review workflow service*. SvcV-3a can identify which systems host or use which services. Do not assume that service interactions imply secure connectivity without evidence from the actual design and verification artifacts.

### 4.7 Standards Viewpoint (StdV)

**Question:** What approved or candidate policy, doctrinal, operational, business, and technical standards govern the design, and what standards may change?

| Model | Official name | What it covers |
|---|---|---|
| StdV-1 | Standards Profile | Currently applicable standards, policies, and guidance mapped to architectural elements |
| StdV-2 | Standards Forecast | Emerging/retiring standards and impacts by timeframe |

**Example — StdV-1-like applicability map:** The named items below are **placeholders to evaluate**, not validated applicability, approvals, or compliance status. In a real DoD architecture, identify exact document IDs, versions, profiles, and authoritative sources such as the DoD IT Standards Registry (DISR), where required.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeFocus: semantic node role, styled without classDef. */
    .node.nodeFocus .label-container {
      fill: aliceblue !important;
      stroke: royalblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeFocus .nodeLabel,
    .node.nodeFocus text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
    /* nodeConstraint: semantic node role, styled without classDef. */
    .node.nodeConstraint .label-container {
      fill: lemonchiffon !important;
      stroke: darkgoldenrod !important;
      stroke-width: 2px !important;
    }
    .node.nodeConstraint .nodeLabel,
    .node.nodeConstraint text {
      color: saddlebrown !important;
      fill: saddlebrown !important;
    }
---
%% StdV-1-style relationships; association does not demonstrate compliance.
flowchart TD
  STANDARD_TRANSPORT["Candidate transport security standard"]
  STANDARD_RECORDS["Candidate records retention policy"]
  STANDARD_AUDIT["Candidate audit requirements"]
  ELEMENT_EXCHANGE["Service resource exchanges"]
  ELEMENT_RECORDS["Incident information storage"]
  ELEMENT_AUDIT["Audit service"]

  STANDARD_TRANSPORT -.->|"Potentially governs"| ELEMENT_EXCHANGE
  STANDARD_RECORDS -.->|"Potentially governs"| ELEMENT_RECORDS
  STANDARD_AUDIT -.->|"Potentially governs"| ELEMENT_AUDIT

  class STANDARD_TRANSPORT,STANDARD_RECORDS,STANDARD_AUDIT nodeConstraint
  class ELEMENT_EXCHANGE,ELEMENT_RECORDS,ELEMENT_AUDIT nodeFocus
```

**A StdV-1 row should distinguish:** applicability, source/version, requirement, responsible owner, assessed implementation, and evidence/status. **Applicability ≠ demonstrated conformance.** StdV-2 should separately capture planned changes, estimated dates, impact, and the confidence of each forecast.

### 4.8 Systems Viewpoint (SV)

**Question:** What systems exist or are proposed, how are they connected, what functions do they perform, and which operational activities do they support?

| Model | Official name | What it covers |
|---|---|---|
| SV-1 | Systems Interface Description | Systems, system components, and interconnections |
| SV-2 | Systems Resource Flow Description | Resource flows between systems, including ports/protocols where needed |
| SV-3 | Systems-Systems Matrix | System relationships and interface status |
| SV-4 | Systems Functionality Description | System functions and data flows |
| SV-5a | Operational Activity to Systems Function Traceability Matrix | Operational activities mapped to system functions |
| SV-5b | Operational Activity to Systems Traceability Matrix | Operational activities/capabilities mapped to supporting systems |
| SV-6 | Systems Resource Flow Matrix | Specific system resource exchanges and attributes |
| SV-7 | Systems Measures Matrix | Measures of systems and their model elements |
| SV-8 | Systems Evolution Description | System transition and migration increments |
| SV-9 | Systems Technology & Skills Forecast | Future technologies and skills affecting systems |
| SV-10a | Systems Rules Model | Design/implementation rules constraining system functionality |
| SV-10b | Systems State Transition Description | System responses to events expressed as states |
| SV-10c | Systems Event-Trace Description | Ordered system-specific interactions |

**Example — SV-1-style system context:** Unlike an OV-1 or SvcV-1, this names **proposed system resources**. The topology is minimal and intentionally technology-neutral. `TLS (example)` is a *proposed logical interface protection*, not a validated security property or exact physical link. Systems may be VMs, physical devices, or composed resources; no hypervisor is assumed.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeFocus: semantic node role, styled without classDef. */
    .node.nodeFocus .label-container {
      fill: aliceblue !important;
      stroke: royalblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeFocus .nodeLabel,
    .node.nodeFocus text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
    /* nodeSupport: semantic node role, styled without classDef. */
    .node.nodeSupport .label-container {
      fill: honeydew !important;
      stroke: teal !important;
      stroke-width: 2px !important;
    }
    .node.nodeSupport .nodeLabel,
    .node.nodeSupport text {
      color: darkslategray !important;
      fill: darkslategray !important;
    }
    /* groupScope: grouping, not a security boundary. */
    .cluster.groupScope rect {
      fill: white !important;
      stroke: slategray !important;
      stroke-width: 1px !important;
    }
    .cluster.groupScope .nodeLabel,
    .cluster.groupScope text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
---
%% SV-1-style illustrative system inventory and connections; no claimed deployed controls.
flowchart TD
  subgraph SG_SITE_A["Site A system resources"]
    SYSTEM_REPORTER["Reporter workstation"]
  end
  subgraph SG_SHARED["Shared application resources"]
    SYSTEM_APP["Incident application system"]
    SYSTEM_DB["Incident records database"]
  end
  subgraph SG_SITE_B["Site B system resources"]
    SYSTEM_RESPONDER["Responder workstation"]
  end

  SYSTEM_REPORTER -->|"HTTPS / TLS (example)"| SYSTEM_APP
  SYSTEM_RESPONDER <-->|"HTTPS / TLS (example)"| SYSTEM_APP
  SYSTEM_APP <-->|"Database interface (TBD)"| SYSTEM_DB

  class SYSTEM_APP,SYSTEM_DB nodeFocus
  class SYSTEM_REPORTER,SYSTEM_RESPONDER nodeSupport
  class SG_SITE_A,SG_SHARED,SG_SITE_B groupScope
```

**Interpretation:** SV-2 should go further into ports, protocol stacks, paths, and resource-flow requirements. SV-5a and SV-5b provide traceability to operational activities and system functionality; SV-6/7 capture detailed exchanges and measures. System interface arrows by themselves do **not** prove authorization, access control, availability, or transport encryption. An operational diagram describes the need; a systems diagram proposes implementation.

---

## 5. How the viewpoints relate

### 5.1 Viewpoint relationship map

The eight viewpoints describe related aspects of a single architecture. **CV** identifies the capabilities needed; **OV** describes the operational activities those capabilities support; **SvcV** and **SV** describe enabling services and systems; and **PV** connects delivery projects to capabilities. **AV** establishes common context, **DIV** describes the information involved, and **StdV** identifies applicable standards. The relationships shown are illustrative, not a mandatory DoDAF schema or development sequence.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeFocus: semantic node role, styled without classDef. */
    .node.nodeFocus .label-container {
      fill: aliceblue !important;
      stroke: royalblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeFocus .nodeLabel,
    .node.nodeFocus text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
    /* nodeSupport: semantic node role, styled without classDef. */
    .node.nodeSupport .label-container {
      fill: honeydew !important;
      stroke: teal !important;
      stroke-width: 2px !important;
    }
    .node.nodeSupport .nodeLabel,
    .node.nodeSupport text {
      color: darkslategray !important;
      fill: darkslategray !important;
    }
---
%% Illustrative logical relationships among all eight viewpoints.
flowchart TD
  AV["AV: Scope and vocabulary"]
  CV["CV: Needed capabilities"]
  OV["OV: Operational activities"]
  SVCV["SvcV: Supporting services"]
  SV["SV: Supporting systems"]
  PV["PV: Delivery projects"]
  DIV["DIV: Information semantics"]
  STDV["StdV: Governing standards"]

  AV -.->|"Frames"| CV
  CV -->|"CV-6"| OV
  CV -->|"CV-7"| SVCV
  OV -->|"SvcV-5"| SVCV
  OV -->|"SV-5a / SV-5b"| SV
  PV -->|"PV-3"| CV
  SVCV ---|"SvcV-3a"| SV
  DIV -.->|"Defines exchanged data"| OV
  DIV -.->|"Defines service data"| SVCV
  STDV -.->|"Constrains interfaces"| SV

  class CV,OV,SVCV,SV,PV nodeFocus
  class AV,DIV,STDV nodeSupport
```

**Legend:** Solid arrows identify example mappings between architectural elements, plain lines indicate associations, and dotted arrows show contextual or cross-cutting relationships. **CV-6** relates capabilities to operational activities, **CV-7** relates capabilities to services, **PV-3** connects projects to capabilities, and **CV-4** describes dependencies among capabilities. These relationships do not prescribe a development order.

### 5.2 Example capability thread (traceability)

This view illustrates how a reviewer might follow one requirement to the activities, service, and planned delivery. Each edge carries the **model most relevant to the relationship**. A project/capability link and a service/system link should be backed by actual traceability records, not inferred from the diagram.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeFocus: semantic node role, styled without classDef. */
    .node.nodeFocus .label-container {
      fill: aliceblue !important;
      stroke: royalblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeFocus .nodeLabel,
    .node.nodeFocus text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
    /* nodeSupport: semantic node role, styled without classDef. */
    .node.nodeSupport .label-container {
      fill: honeydew !important;
      stroke: teal !important;
      stroke-width: 2px !important;
    }
    .node.nodeSupport .nodeLabel,
    .node.nodeSupport text {
      color: darkslategray !important;
      fill: darkslategray !important;
    }
---
%% Cross-view traceability example for one capability.
flowchart TD
  PROJECT_INTAKE["Reporting workflow project"]
  CAP_SUBMIT["Capability: Submit reports"]
  ACT_RECORD["Activity: Record report"]
  SERVICE_SUBMISSION["Submission service"]
  SYSTEM_APP["Incident application system"]

  PROJECT_INTAKE -->|"PV-3"| CAP_SUBMIT
  CAP_SUBMIT -->|"CV-6"| ACT_RECORD
  CAP_SUBMIT -->|"CV-7"| SERVICE_SUBMISSION
  ACT_RECORD -->|"SvcV-5"| SERVICE_SUBMISSION
  SERVICE_SUBMISSION ---|"SvcV-3a"| SYSTEM_APP

  class CAP_SUBMIT,ACT_RECORD,SERVICE_SUBMISSION nodeFocus
  class PROJECT_INTAKE,SYSTEM_APP nodeSupport
```

**Practical traceability register (example):**

| Stable ID | Type | Name | Related item | Relationship | Model |
|---|---|---|---|---|---|
| CAP-01 | Capability | Submit reports | ACT-01 | Supports activity | CV-6 |
| CAP-01 | Capability | Submit reports | SVC-01 | Enables service | CV-7 |
| ACT-01 | Activity | Record report | SVC-01 | Supported by service | SvcV-5 |
| PRJ-01 | Project | Reporting workflow | CAP-01 | Delivers capability | PV-3 |
| SVC-01 | Service | Submission service | SYS-01 | Related to system | SvcV-3a |

The table is instructional and **not a substitute for DM2-aligned definitions** of the types, relationships, and attributes.

## 6. Choosing models by question

| Decision or stakeholder question | Good starting models | Usually add when needed |
|---|---|---|
| What problem are we solving, and what terms mean what? | AV-1, AV-2 | CV-1 |
| What must the enterprise be able to do? | CV-1, CV-2 | CV-3, CV-4, CV-5 |
| Where might capability gaps/overlaps occur over time? | CV-3, CV-5 | PV-2, PV-3, CV-4 |
| What activities and roles are involved? | OV-1, OV-4, OV-5a, OV-5b | OV-6a |
| What resources must be exchanged, and under what conditions? | OV-2, OV-3 | OV-6c, DIV-2 |
| What event ordering and rules matter? | OV-6a, OV-6b, OV-6c | SV-10 / SvcV-10 series |
| What are the services and their interfaces? | SvcV-1, SvcV-2 | SvcV-3a, SvcV-3b, SvcV-6 |
| How do operational activities trace to services? | SvcV-5 | CV-7, OV-5b |
| What are the system interfaces and flows? | SV-1, SV-2, SV-3 | SV-4, SV-6 |
| How do operational activities trace to systems? | SV-5a, SV-5b | OV-5b, SV-4 |
| What information concepts and representations exist? | DIV-1, DIV-2 | DIV-3 |
| Which standards apply or might change? | StdV-1 | StdV-2 |
| What delivery projects and schedules support the capability? | PV-1, PV-2, PV-3 | CV-3, CV-5 |
| Which performance measures are expected? | SV-7 or SvcV-7 | Relevant flow and function models |

## 7. Architecture-development workflow

DoDAF describes **six iterative architecture-development steps**. The process starts by identifying the intended use and scope, then determining, collecting, analyzing, and presenting the architectural data needed to support decisions. Teams may revisit earlier steps as stakeholder questions, available evidence, or architecture boundaries change; the steps do not require viewpoints to be produced in a fixed order.

```mermaid
---
# All custom appearance uses CSS named colors; flowchart selectors target classic SVG.
config:
  theme: base
  look: classic
  layout: elk
  themeVariables:
    darkMode: false
  flowchart:
    nodeSpacing: 35
    rankSpacing: 45
  # Embed style rules so the diagram remains self-contained.
  themeCSS: |
    /* A real white SVG canvas stays readable in dark Markdown previews. */
    svg {
      background-color: white !important;
    }
    /* Named colors belong in CSS, not Mermaid theme-variable calculations. */
    .flowchart-link {
      stroke: slategray !important;
    }
    .edgeLabel .label,
    .edgeLabel span {
      color: midnightblue !important;
      background-color: white !important;
    }
    /* nodeFocus: semantic node role, styled without classDef. */
    .node.nodeFocus .label-container {
      fill: aliceblue !important;
      stroke: royalblue !important;
      stroke-width: 2px !important;
    }
    .node.nodeFocus .nodeLabel,
    .node.nodeFocus text {
      color: midnightblue !important;
      fill: midnightblue !important;
    }
    /* nodeSupport: semantic node role, styled without classDef. */
    .node.nodeSupport .label-container {
      fill: honeydew !important;
      stroke: teal !important;
      stroke-width: 2px !important;
    }
    .node.nodeSupport .nodeLabel,
    .node.nodeSupport text {
      color: darkslategray !important;
      fill: darkslategray !important;
    }
---
%% Official six-step DoDAF architecture-development process, simplified.
flowchart TD
  STEP_USE["1. Determine intended use"]
  STEP_SCOPE["2. Determine architecture scope"]
  STEP_DATA["3. Determine required architectural data"]
  STEP_COLLECT["4. Collect, organize, correlate, and store data"]
  STEP_ANALYZE["5. Analyze against decisions and requirements"]
  STEP_PRESENT["6. Present results for decision-makers"]
  STEP_ITERATE["Refine assumptions and architectural data"]

  STEP_USE --> STEP_SCOPE
  STEP_SCOPE --> STEP_DATA
  STEP_DATA --> STEP_COLLECT
  STEP_COLLECT --> STEP_ANALYZE
  STEP_ANALYZE --> STEP_PRESENT
  STEP_PRESENT -.->|"Iterate"| STEP_ITERATE
  STEP_ITERATE -.->|"Revisit scope and intended use"| STEP_USE

  class STEP_USE,STEP_SCOPE,STEP_DATA,STEP_COLLECT,STEP_ANALYZE,STEP_PRESENT nodeFocus
  class STEP_ITERATE nodeSupport
```

**Recommended implementation checklist:**

1. Record the **decision question**, stakeholders, baseline date (`As-Is`, `To-Be`, transition), scope, assumptions, constraints, and data owner in AV-1.
2. Select the **minimum useful models** for that decision; maintain an AV-2 dictionary and stable identifiers.
3. Collect relationships **once** as reusable data; build visual models from those relationships wherever feasible.
4. Test the consistency of **CV ↔ OV ↔ SV/SvcV ↔ PV** mappings, data semantics in DIV, and standards applicability in StdV.
5. Check missing capabilities, misaligned fielding dates, interfaces without defined data, and operational activities without supporting services/systems.
6. Record validation status and evidence separately from **diagram completeness**. Version the architecture and update relationships when systems or stakeholder questions change.

These are practical implementation recommendations, not a replacement for the official DoDAF six-step method.

## 8. Complete 52-model quick-reference index

| Viewpoint | Models | Count |
|---|---|---:|
| AV | AV-1, AV-2 | 2 |
| CV | CV-1, CV-2, CV-3, CV-4, CV-5, CV-6, CV-7 | 7 |
| DIV | DIV-1, DIV-2, DIV-3 | 3 |
| OV | OV-1, OV-2, OV-3, OV-4, OV-5a, OV-5b, OV-6a, OV-6b, OV-6c | 9 |
| PV | PV-1, PV-2, PV-3 | 3 |
| SvcV | SvcV-1, SvcV-2, SvcV-3a, SvcV-3b, SvcV-4, SvcV-5, SvcV-6, SvcV-7, SvcV-8, SvcV-9, SvcV-10a, SvcV-10b, SvcV-10c | 13 |
| StdV | StdV-1, StdV-2 | 2 |
| SV | SV-1, SV-2, SV-3, SV-4, SV-5a, SV-5b, SV-6, SV-7, SV-8, SV-9, SV-10a, SV-10b, SV-10c | 13 |
| **Total** | | **52** |

## 9. References and diagram compatibility

### Official DoDAF references

The **DoD Chief Information Officer (CIO)** publishes the authoritative DoDAF 2.02 framework, model catalog, viewpoint descriptions, and architecture-development guidance:

1. [DoDAF v2.02 home and conformance statement](https://dodcio.defense.gov/DoDAF/)
2. [Official DoDAF-described model catalog](https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_models/)
3. [All Viewpoint](https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_all_view/)
4. [Capability Viewpoint](https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_capability/)
5. [Data and Information Viewpoint](https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_data/)
6. [Operational Viewpoint](https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_operational.aspx)
7. [Project Viewpoint](https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_project/)
8. [Services Viewpoint](https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_services/)
9. [Standards Viewpoint](https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_standards/)
10. [Systems Viewpoint](https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_systems/)
11. [DoDAF Meta-model (DM2)](https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_dm2/)
12. [Architecture development and six-step method](https://dodcio.defense.gov/Library/DoD-Architecture-Framework/dodaf20_arch_development/Enterprise/)
13. [Official DoDAF v2.02 consolidated PDF](https://dodcio.defense.gov/Portals/0/Documents/DODAF/DoDAF_v2-02_web.pdf)

For interpreting or extending the diagrams, consult the Mermaid references for [flowcharts](https://mermaid.js.org/syntax/flowchart.html), [entity-relationship diagrams](https://mermaid.js.org/syntax/entityRelationshipDiagram.html), [sequence diagrams](https://mermaid.js.org/syntax/sequenceDiagram.html), and [configuration](https://mermaid.js.org/config/configuration.html).

### Mermaid compatibility and verification

Flowcharts in this guide use `layout: elk`, `theme: base`, `look: classic`, and self-contained `themeCSS` with semantic role assignments. Most read top to bottom (`flowchart TD`); selected wider trees use `flowchart LR` to improve readability in VS Code. CSS named colors are used where they provide clear, accessible contrast; hexadecimal colors may be used when a precise palette is required. Entity-relationship and sequence diagrams retain their native Mermaid syntax. All diagrams explicitly paint a white SVG background for contrast in dark-theme previews. **Color compatibility:** Prefer CSS named colors inside `themeCSS`; the remaining quoted hex values in `themeVariables` for the native ER and sequence diagrams are intentional because Mermaid’s theme-variable color calculations require hex colors. SVG selectors and computed styles should be checked in the intended renderer.

- **Viewer differences:** Some Markdown viewers, including GitHub, may ignore the ELK selection and lay out a flowchart with dagre. The same model can therefore look different in GitHub, VS Code, and locally rendered exports.
- **Rendering:** For a fixed visual layout, render with a compatible Mermaid CLI (`mmdc`) and inspect the resulting SVG or PNG. Check that labels, arrows, colors, and subgraph boundaries remain readable.
- **Editing:** Node IDs and labels in the Markdown are editable. After editing a diagram, recheck the relationships and labels as well as its rendered appearance. Diagram readability does not, by itself, establish architectural validity.

