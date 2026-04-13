---
name: rml-model-selection
description: Which RML visual models to use for a given software project — selection by project phase (Envision/Plan/Develop/Launch/Measure) and by project characteristics (greenfield, COTS, enhancement, UI-heavy, workflow, system replacement, real-time, mobile, analytics, etc.) — load when starting a new software project or deciding which requirements models to create
tags: [software-requirements, rml, model-selection, project-phases, project-characteristics, requirements-planning]
---

# RML Model Selection Guide

Source: *Visual Models for Software Requirements*, Joy Beatty and Anthony Chen (Chapter 25)

Two factors determine which models to use: the **project phase** you are in, and the **project characteristics**. Apply both. Most projects have multiple characteristics — layer the recommendations.

---

## Selection by Project Phase

### Envision phase
*Before the project is chartered — executives scoping and funding decisions*

| Model | Purpose in this phase |
|-------|----------------------|
| Business Objectives Model | Defines business problems, objectives, and high-level features — first model created |
| Feature Tree (high-level) | Captures L1/L2 features to bound scope |
| Org Chart | Initial stakeholder identification |
| Ecosystem Map | Initial system interface scoping |

### Plan phase
*Eliciting and analysing requirements — most models created here*

| Model | Purpose in this phase |
|-------|----------------------|
| KPIM | Articulates performance targets for existing processes being replaced |
| Objective Chain | Decomposes features to compare relative value; used to cut scope |
| Business Data Diagram | Bounds data scope |
| Process Flow | Defines and bounds user activities |
| All remaining models | Created based on project characteristics (see below) |

### Develop phase
*Development and testing — models used for context and change management*

- Developers use models as context alongside requirement lists
- Business analyst clarifies requirements using models (especially Process Flows and BDDs)
- All model updates must be approved and communicated downstream

### Launch phase
*User acceptance testing and training*

- **Process Flows + Use Cases** → basis for UAT scripts and test cases
- **Roles and Permissions Matrix + DAR models** → basis for training materials and user guides

### Measure phase
*Post-launch ROI measurement*

- **KPIMs** → measure whether business objectives were achieved; compare KPIs before and after

---

## Selection by Project Characteristics

**Key (L = Likely needed, M = Might be needed, blank = not indicated by this characteristic alone)**

### Objectives characteristics

| Characteristic | Key models |
|---------------|-----------|
| **Greenfield** (brand new system) | BOM (L), Objective Chain (L), Feature Tree (L), RMM (L) |
| **COTS selection** | Process Flow (L), KPIM (L), Org Chart (L), Ecosystem Map (L), BDD (L), Feature Tree (M) |
| **COTS implementation** | Org Chart (L), Process Flow (L), RPM (L), Ecosystem Map (L), BDD (L), Data Dictionary (M) |
| **Enhancement** (adding new functionality) | BOM (L), Objective Chain (L), RMM (L), Feature Tree (M) |

### People characteristics

| Characteristic | Key models |
|---------------|-----------|
| **Extensive user interaction** | Process Flow (L), UI Flow (L), DAR (L), Use Case (M), RPM (M) |
| **Customer-facing system** | Process Flow (M), Use Case (M), UI Flow (L), DAR (L), RPM (M) — Org Chart not useful |
| **Business process automation** | KPIM (L), Org Chart (L), Process Flow (L), Use Case (M), BDD (L), Data Dictionary (L) |
| **Workflow automation** (heavy approvals and routing) | Process Flow (L), BDD (L), State Table (L), State Diagram (L), RPM (L) |

### Systems characteristics

| Characteristic | Key models |
|---------------|-----------|
| **System replacement** (replacing legacy) | KPIM (L), Org Chart (L), Ecosystem Map (L), BDD (L), Process Flow (L), Report Table (L) — BOM and Objective Chain less useful |
| **Real-time / embedded systems** | System Flow (L), Ecosystem Map (M), System Interface Table (M), State Table (L), State Diagram (L) — most people models not needed |
| **Large ecosystem** | Ecosystem Map (L), System Interface Table (M), BDD (L), DFD (L), Data Dictionary (L) |
| **Internal IT systems** | Org Chart (L), Process Flow (L), RPM (L), Ecosystem Map (M) |
| **Hardware + software** | Ecosystem Map (L), System Flow (L), System Interface Table (L) |
| **Packaged software** | Process Flow (L), Use Case (L), Feature Tree (L), RMM (L), UI Flow (L), DAR (L) — Org Chart not useful |
| **Cloud implementation** | Ecosystem Map (M), System Flow (M), Org Chart (M), RPM (M), State Table (M) |
| **Web app** | Ecosystem Map (M), System Flow (L), BDD (L), Data Dictionary (L), UI Flow (L), DAR (M) |
| **Mobile system** | Use Case (L), Process Flow (M), Ecosystem Map (M), System Flow (M), UI Flow (L), DAR (L) |
| **Complex decision logic** | Decision Table (L), Decision Tree (L), State Table (M), State Diagram (M) |

### Data characteristics

| Characteristic | Key models |
|---------------|-----------|
| **Analytics / reporting** | BDD (L), DFD (L), Data Dictionary (L), Report Table (L) |
| **Database back-end** | BDD (L), DFD (L), Data Dictionary (L) |
| **Data warehouse** | BDD (L), DFD (L), Data Dictionary (L) |

---

## Audience Considerations

- **Executives** — Business Objectives Model, Feature Tree (L1), KPIM summaries
- **Business stakeholders** — Process Flows, Use Cases, BDD with Business Data Example Diagrams
- **Developers** — Process Flows, Use Cases, DAR, Decision Tables/Trees, BDD, Data Dictionary
- **Testers** — Process Flows (for UAT), Use Cases, Decision Tables (for test cases), UI Flows

---

## Quick Lookup Grids

![Model selection by project characteristic](images/selection-by-characteristic.webp)

![Model selection by project phase](images/selection-by-phase.webp)

---

## Quick rules

- Start with the four bounding models: Business Objectives Model, Org Chart, Ecosystem Map, BDD
- Add detail models based on project characteristics
- Do not create a model unless at least one characteristic indicates it is needed
- In agile, the same models apply — they can be created sprint-by-sprint at story level or upfront for large programmes
