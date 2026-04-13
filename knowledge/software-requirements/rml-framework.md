---
name: rml-framework
description: RML (Requirements Modeling Language) — what it is, the OPSD four-category framework, bounding models, and why to use it over UML — load when working on software requirements, scoping a software project, or selecting visual models for a development project
tags: [software-requirements, rml, visual-models, opsd, requirements-modeling]
---

# RML Framework — Requirements Modeling Language

Source: *Visual Models for Software Requirements*, Joy Beatty and Anthony Chen (Microsoft Press)

---

## What RML Is

RML is a visual requirements modeling language designed for software projects. It organises requirements as diagrams and structured templates rather than long "shall" lists.

**Why not use "shall" lists:**
- Miller's Magic Number: humans can process only 7 ±2 items simultaneously
- Thousands of requirements cannot be reviewed for completeness — models make gaps visible
- Long lists don't link requirements to business value, so scope cannot be rationally cut

**Why not use UML:**
- UML models software architecture and design, not requirements
- UML is too complex for business stakeholders — designed for technical teams
- UML lacks models that tie requirements to business value or present the system from a user's perspective
- RML uses the simplest syntax that still conveys the needed information

---

## The OPSD Framework

RML models are organised into four categories: **Objectives**, **People**, **Systems**, **Data** (OPSD). Each category describes the solution from a different viewpoint. All four are needed — like viewing a 3D object from four angles to understand its shape.

| Category | What it describes | Bounding model |
|----------|------------------|----------------|
| **Objectives** | Business value; why the system is being built; feature prioritisation | Business Objectives Model |
| **People** | Who uses the system; their processes and goals | Org Chart |
| **Systems** | What systems exist; UI structure; system interactions and behaviour | Ecosystem Map |
| **Data** | Data objects, relationships, lifecycle, and reporting | Business Data Diagram |

---

## Bounding Models

Each category has one bounding model — a model that can be completed with high confidence that all information has been captured. Start with the bounding model to establish scope before going deeper.

| Category | Bounding model | How it bounds the space |
|----------|---------------|------------------------|
| Objectives | Business Objectives Model | Links all features to business problems — bounds what should be built |
| People | Org Chart | Lists all stakeholder groups — bounds who will use and influence the system |
| Systems | Ecosystem Map | Lists all systems in the environment — bounds integration scope |
| Data | Business Data Diagram | Lists all business data objects — bounds the data scope |

---

## The 18 RML Models

**Objectives models (5):** Business Objectives Model, Objective Chain, KPIM, Feature Tree, Requirements Mapping Matrix

**People models (4):** Org Chart, Process Flow, Use Case, Roles and Permissions Matrix

**Systems models (7):** Ecosystem Map, System Flow, User Interface Flow, Display-Action-Response, Decision Table, Decision Tree, System Interface Table

**Data models (6):** Business Data Diagram, Data Flow Diagram, Data Dictionary, State Table, State Diagram, Report Table

---

## Models Are Not the End Game

RML models do not replace requirement statements. They organise and structure requirements so that:
- Missing requirements become visible (gaps in a model are easier to spot than gaps in a list)
- Requirements can be traced back to business value
- Developers and testers have context, not just a checklist

Models must be delivered alongside derived requirement statements.

---

## Model Relationships

Which models influence which others — use when deciding which models to create next or diagnosing gaps.

![Model relationships](images/model-relationships.webp)

---

## When to Use RML

RML works with waterfall, iterative, and agile approaches. In agile, models can be created sprint-by-sprint at story level, or upfront for large multi-team programmes. In large programmes, creating Business Objectives Model, Org Chart, Ecosystem Map, and BDD before development begins gives all teams a shared understanding.
