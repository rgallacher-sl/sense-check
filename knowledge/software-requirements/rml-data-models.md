---
name: rml-data-models
description: RML data models — Business Data Diagram, Data Flow Diagram, Data Dictionary, State Table, State Diagram, Report Table — templates, when to use, when not to use, and common mistakes — load when modelling data objects, data relationships, lifecycle states, data flows, or reporting requirements for a software project
tags: [software-requirements, rml, data-model, bdd, state-table, data-dictionary, data-flow, reporting]
---

# RML Data Models

Source: *Visual Models for Software Requirements*, Joy Beatty and Anthony Chen

Data models describe business data objects, their relationships, their lifecycle, and how they are used in decisions and reports. The **Business Data Diagram** is the bounding model — it establishes the complete set of data objects before more detailed models are created.

---

## Business Data Diagram (BDD)

![Business Data Diagram](images/bdd.webp)

**Purpose:** Conceptual model of business data objects and their cardinality relationships from the business stakeholder's perspective. The bounding model for the data space. Not a database design — it represents how the business thinks about data, not how it is stored technically.

**Distinction from ERD:** An entity relationship diagram (ERD) is a technical database design model. A BDD is a business-level view. The same team may produce both, but they serve different purposes.

**Template elements:**
- **Business data object** — box labelled with a business name (e.g. "Order", "Customer", "Product")
- **Relationship line** — connects related objects
- **Cardinality labels:** `1` (exactly one), `n` or `0..n` (zero to many), `1..n` (one to many), `0..1` (zero or one)

**When to use:** Any project where understanding the data scope is important: greenfield, COTS selection, data-intensive projects. Create early alongside the Business Objectives Model and Org Chart.

**When not to use:** Enhancement projects that don't change the data model.

**Common mistakes:**
- Including fields as objects — if an item has only one direct relationship with cardinality 1, it's probably a field, not an object
- Creating unnecessary middle-man objects — only include objects the business thinks about and has requirements for
- Thinking in terms of database normalisation — model how the business understands the data, not how to optimise storage

---

## Business Data Example Diagram

**Purpose:** Extension of BDD that uses real or hypothetical data examples instead of cardinality notation. Helps business stakeholders who struggle with cardinality symbols to validate the BDD.

**When to use:** Create alongside a BDD when stakeholders have difficulty understanding cardinality relationships. Create only for the portions of the BDD that are hard to understand — not as a replacement for the full BDD.

**Limitation:** Gets cluttered with many-to-many (n:n) relationships; most useful for 1:n and 0:n relationships.

---

## Data Flow Diagram (DFD)

![Data Flow Diagram](images/dfd.webp)

**Purpose:** Shows how business data objects flow between processes, external entities, and data stores. Provides an alternate view to Process Flows — links multiple processes together around the same data objects.

**Template elements:**
- **Circle/process** — a transformation that processes data
- **Rectangle** — an external entity (person, organisation, system outside scope)
- **Parallel bars** — a data store
- **Arrows with labels** — data flows between elements

**When to use:** Many stakeholders performing varied processes using the same core data set. When you need to see how changing one data object affects downstream processes.

**When not to use:**
- COTS configuration projects — the system manages data flows internally
- Simple linear processes with a straightforward BDD
- Single user group — the alternate view DFD provides adds little when processes are simple

---

## Data Dictionary

![Data Dictionary](images/data-dictionary.webp)

**Purpose:** Field-level documentation for business data objects. Specifies every field: name, type, valid values, validation rules, and business rules. The most granular data model.

**Template:** Table where rows are fields. Columns include: field name, description, data type, valid values/ranges, required/optional, validation rules, and source system.

**When to use:** After creating a BDD, when field-level data requirements are needed for development. Essential for data-intensive systems, analytics, and any project where data quality rules must be specified.

**When not to use:** When COTS software manages field definitions internally and customisation isn't needed. When the technical team can define field requirements without business input.

---

## State Table

![State Table](images/state-table.webp)

**Purpose:** Grid showing all valid and invalid transitions between states of a business data object. Guarantees completeness — you can verify every combination of initial state → target state has been considered.

**Template:** Square grid where states appear in both the first column (initial state) and top row (target state). Cells contain: `Yes` (transition valid), `No` (transition invalid), the transition event name, or a requirement ID reference.

**When to use:**
- Business data objects that go through complex lifecycle states (orders, applications, tickets, documents)
- Objects that pass through a workflow with approvals and routing
- Whenever the system must enforce which state transitions are allowed

**When not to use:**
- Objects with only 2–3 states — a simple list of allowed transitions is sufficient
- Linear state progressions without significant branching — the table adds little value over a list

---

## State Diagram

![State Diagram](images/state-diagram.webp)

**Purpose:** Visual representation of state transitions — the same information as a State Table but in a flowchart format. Better for communicating to audiences who find the grid harder to read; better for seeing the overall flow of the lifecycle.

**Template:** State boxes + directional arrows labelled with the transition event. Start and end states marked. Can use the same model as State Table — they represent the same information differently.

**When to use:**
- When a visual representation aids communication with stakeholders
- Complex, non-linear state changes where seeing the overall shape of the lifecycle matters
- As a complement to the State Table (create both; they cross-validate)

**When not to use:** When a State Table is sufficient on its own and adding a diagram adds no new understanding.

---

## Report Table

![Report Table](images/report-table.webp)

**Purpose:** Documents all reports the system must produce, with requirements for each. Captures report name, purpose, data fields, filters, sorting, frequency, and decisions the report supports.

**Template:** Table where each row is one report. Columns include: report name, description, fields displayed, filter criteria, sort order, frequency/trigger, decisions this report supports.

**When to use:** Any system with reporting requirements. Create after BDD and Process Flows — reports depend on data objects and the decisions made during processes.

**When not to use:** Systems with no reporting requirements.

**Common mistakes:**
- Not relating reports to the decisions they support — a report that no one uses for a decision is probably unnecessary
- Documenting every possible report — only document reports with genuine business need
