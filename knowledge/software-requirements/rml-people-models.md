---
name: rml-people-models
description: RML people models — Org Chart, Process Flow, Use Case, Roles and Permissions Matrix — templates, when to use, when not to use, and common mistakes — load when modelling user interactions, business processes, stakeholder identification, or access control for a software project
tags: [software-requirements, rml, process-flow, use-case, stakeholders, user-interaction, permissions]
---

# RML People Models

Source: *Visual Models for Software Requirements*, Joy Beatty and Anthony Chen

People models describe stakeholders, their business processes, and their goals. The **Org Chart** is the bounding model — it establishes the complete set of people to consider before creating any other people model.

---

## Org Chart

![Org Chart](images/org-chart.webp)

**Purpose:** Identifies all stakeholders — users, operators, and maintainers of the system. The bounding model for the people space. Includes not just direct users but also those who operate and maintain the system, and internal people who serve as proxies for external customers.

**Template:** Standard organisational hierarchy — boxes connected by lines showing reporting relationships or groupings. For RML, scope it to include: system users, system operators, system maintainers, development team members.

**When to use:** Any internal system. Use to identify all stakeholder groups before beginning elicitation. Also use to identify representatives from each group to act as decision makers.

**When not to use:** Customer-facing systems where users are external — their org chart doesn't exist. Use Roles and Permissions Matrix to define user types instead.

**Common mistakes:**
- Not using the Org Chart to identify stakeholders — relying on memory instead
- Including only the project team members and excluding the actual system users

---

## Process Flow

![Process Flow](images/process-flow.webp)

**Purpose:** Depicts the sequence of user actions to accomplish a business goal. Shows all possible paths through a process including decisions, exceptions, and parallel steps. Used at three levels of detail: L1 (high-level overview), L2 (main paths), L3 (detailed steps).

**Template elements:**
- **Step** — a user action, named as a verb phrase
- **Decision** — diamond shape splitting the flow based on a choice; each path is labelled
- **Arrow** — directional connector showing sequence
- **Swim lane** — horizontal band for each user/role performing steps
- **Fork/Join** — parallel steps that don't need sequential ordering
- **Outgoing/Incoming** — references to other flows (entry/exit points)
- **Event** — external trigger occurring during the process

Limit: maximum 20 steps per flow. More than 20 means the flow needs to be split or moved to a sub-level. Keep system responses out of Process Flows — model those in System Flows.

**When to use:** Any project with an extensive user interface. Consumer-facing apps benefit even without formal business processes — flows help teams understand how users accomplish goals.

**When not to use:** Control systems and embedded systems where the user interface is minimal or nonexistent. If a process has more than 7 ±2 consecutive decisions, extract those into a Decision Tree.

**Common mistakes:**
- Mixing user actions and system responses in the same flow — system responses belong in System Flows
- Inconsistent levels of detail within a single flow (L2 and L3 mixed together)
- More than 20 steps — signals the flow needs to be split
- Reviewers not understanding which level of detail is being shown — always explain the framework upfront
- Not including process steps that are outside the project scope — you need them to bound the flow correctly

---

## Use Case

![Use Case](images/use-case.webp)

**Purpose:** Structured text template describing user-system interactions. Describes what the user wants to accomplish, the steps they take, and how the system responds. Helps users identify requirements by thinking through what comes next. Can supplement or replace L3 Process Flows.

**Template fields:**
- **Header:** Name, ID, description, actors, organisational benefits, frequency of use, triggers, preconditions, postconditions
- **Interaction:** Main course (primary success path), alternate courses (successful but different paths), exceptions (error or failure paths)

A Use Case describes one complete user task — something the user actually wants to achieve, not a sub-action. "Purchase item" is a complete task; "select item" is not.

**When to use:**
- When you want to clearly define the back-and-forth between user and system
- When communicating more context than Process Flow steps alone can provide
- As an alternative to L3 Process Flows for detailed interaction steps

**When not to use:**
- System-to-system interactions (use Ecosystem Map and System Flow instead)
- Complex decision logic (use Decision Trees instead)
- The system should never be an actor in a Use Case — if the system is doing all the steps, use a System Flow

**Common mistakes:**
- Too granular — requirements and business rules should not be included in the Use Case body; they should be mapped to it separately
- Using Use Cases as the only documentation for requirements — they provide context, not complete specification
- System as actor — the system doesn't have motivations; it responds to users

---

## Roles and Permissions Matrix

![Roles and Permissions Matrix](images/rpm.webp)

**Purpose:** Grid mapping user roles to operations, with permissions at each intersection. Defines who can do what in the system. Used to configure role-based access control.

**Template:** Grid where rows are operations (view, create, edit, delete, approve, etc.) and columns are roles. Each cell contains the permission level: allowed, not allowed, or conditional. Can also show user counts per role.

**When to use:** Any solution with a role-based security model, including COTS implementations. COTS systems commonly have configurable roles — the matrix captures the configuration requirements.

**When not to use:** Systems where permissions are not assigned by roles.

**Common mistakes:**
- Missing operations — easy to overlook less common operations (e.g. export, bulk edit, archive)
- Struggling to organise roles — if a user has multiple roles, model each role separately and allow a user to have multiple
