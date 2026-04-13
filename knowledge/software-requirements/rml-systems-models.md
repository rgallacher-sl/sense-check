---
name: rml-systems-models
description: RML systems models — Ecosystem Map, System Flow, UI Flow, Display-Action-Response, Decision Table, Decision Tree, System Interface Table — templates, when to use, when not to use, and common mistakes — load when modelling system integrations, UI navigation, automated processes, business logic, or system interfaces
tags: [software-requirements, rml, ecosystem-map, system-flow, ui-flow, dar, decision-table, decision-tree, system-interface]
---

# RML Systems Models

Source: *Visual Models for Software Requirements*, Joy Beatty and Anthony Chen

Systems models describe what systems exist, how they interact, what the UI looks like, and how the system behaves. The **Ecosystem Map** is the bounding model — it establishes the full set of systems before creating more detailed models.

---

## Ecosystem Map

![Ecosystem Map](images/ecosystem-map.webp)

**Purpose:** Shows all systems and their interfaces in a single diagram. The bounding model for the systems space. Establishes integration scope and makes it possible to analyse each system-to-system relationship one at a time.

**Template elements:** System boxes + interface lines (with optional directional arrows, data object labels, callouts, groupings). The system in focus is typically in the centre.

**When to use:** Any project where the system being built will integrate with existing infrastructure.

**When not to use:** Stand-alone or packaged software with no integrations.

**Common mistakes:**
- Showing physical infrastructure (servers, databases as physical systems) — only show logical systems that business stakeholders care about
- Too much documentation on the diagram — use a System Interface Table for interface detail, reference it from the Ecosystem Map
- Lack of organisation when the ecosystem is large — group related systems together

---

## System Flow

![System Flow](images/system-flow.webp)

**Purpose:** Documents the steps the system executes automatically, without user involvement. The system-side complement to Process Flow. Used for behind-the-scenes processing, automated logic, and real-time/embedded systems.

**Template:** Same elements as Process Flow (steps, decisions, arrows) but without swim lanes. Steps are named with verb phrases describing system actions, not user actions.

**When to use:**
- Complex system steps happen after a user action (the system takes over)
- System automates a process that business stakeholders care about in detail
- Real-time and embedded systems where the user interface is minimal or absent

**When not to use:**
- Stakeholders don't care about the details of automated processing
- Calculations are equations (not a series of steps) — document as a formula, not a flow
- Complex decision logic — use a Decision Tree instead

**Common mistakes:** Same as Process Flows — inconsistent detail levels, too many steps, missing branching.

---

## User Interface Flow (UI Flow)

![UI Flow](images/ui-flow.webp)

**Purpose:** Shows all screens and the navigation transitions between them. Distinct from Process Flow — it documents the user's physical navigation experience, not their task goals. Used to identify and validate navigation paths and optimise usability.

**Template elements:**
- **Screen box** — named with the screen's purpose; can represent a page, dialog, or grouped screens
- **UI trigger arrow** — directional arrow with the action that causes navigation (e.g. "Submit button", "Back link")
- **Decision diamond** — system-driven decision that controls which screen displays
- **Grouping** — boundary around related screens for readability

Use L1 UI Flows for the full system, L2 UI Flows for subsections that were grouped in L1.

**When to use:** Users navigate across multiple screens to complete tasks. Use for new UI design, documenting existing UIs, and validating navigation paths.

**When not to use:** Systems without user interfaces.

**Common mistakes:**
- Including every transition including obvious ones — results in unreadable diagrams; only include transitions that identify, validate, or improve a navigation path
- Including too much screen detail — use DAR models for screen-level detail; UI Flows show navigation only
- Not involving a UI expert when designing complex navigation

---

## Display-Action-Response (DAR)

![Display-Action-Response](images/dar.webp)

**Purpose:** Pairs a wireframe or screen design with element tables documenting every data-dependent UI element's display conditions and behaviour. Captures UI requirements that aren't visible from the wireframe alone.

**Template:** Screen layout (low or high fidelity) + one element table per UI element that has data-driven display or behaviour. Each element table has three sections:
- **UI Element Description** — what the element is (button, field, table, image, etc.)
- **UI Element Displays** — conditions under which the element shows, hides, or changes appearance
- **UI Element Behaviors** — actions the user can take on the element and system responses

**When to use:**
- When the UI must behave exactly as specified — if developers make UI decisions without this, they'll be wrong
- COTS implementations where UI elements are configurable — tables document the configuration requirements
- Consumer-facing systems with extensive UI where poor UX would impact adoption

**When not to use:**
- Systems with few users where the cost of a poor UI is low
- Systems with no UI
- Simple data entry screens with no data-driven behaviour
- Time constraints — DAR models are the most time-consuming to create

---

## Decision Table

![Decision Table](images/decision-table.webp)

**Purpose:** Grid showing all combinations of conditions and their valid outcomes. Guarantees completeness — you can literally count the permutations and confirm all have been addressed. Best for decisions where order doesn't matter.

**Template:** Grid where:
- Rows = conditions (above) and outcomes (below)
- Columns = business rules (each column = one combination of choices and resulting outcomes)
- Cells = choice values (Yes/No, range, dash for irrelevant) or X/number/blank for outcomes

**When to use:**
- Decision logic where order of evaluation doesn't matter
- In elicitation sessions — fast to create without preparation
- Supplement to Process Flow, System Flow, Use Case, or UI Flow when those contain complex validation logic
- When you have a series of nested "if" statements that would clutter the main flow

**When not to use:**
- When order of decisions matters (use Decision Tree instead)
- When loops are needed in the decision logic
- As a standalone model for sequential decisions — combine with Decision Tree

**Common mistakes:**
- Missing permutations — calculate the expected number of columns upfront (multiply choices across all conditions)
- Overlapping choice ranges — use >=, <=, >, < symbols explicitly; ranges must not overlap
- Not combining rules — when multiple columns have the same outcome, simplify by using dashes for irrelevant conditions

---

## Decision Tree

![Decision Tree](images/decision-tree.webp)

**Purpose:** Hierarchical diagram showing decisions in order with their choices and outcomes. Best for decision logic where order matters or where loops are needed. Visual branching makes dead ends and infinite loops visible.

**Template elements:**
- **Decision box** — phrased as a question
- **Outcome box** — result of taking a decision pathway
- **Connector line with arrow** — shows ordered decision choices (labelled with the choice value)
- **Connector line without arrow** — shows unordered choices

Draw left-to-right or top-to-bottom. Create on a whiteboard first — Decision Trees are hard to rearrange once committed to a tool.

**When to use:**
- Decision logic where order matters (evaluate condition A before condition B)
- Decision logic that includes loops
- Supplements Process Flow, System Flow, Use Case, or UI Flow — remove the complex logic from the main flow and reference the tree
- To simplify and visualise a Decision Table after creating it first

**When not to use:**
- Modelling a series of user or system actions — use Process Flow or System Flow
- Simple linear decisions with no branching — a list of requirements is simpler

**Common mistakes:**
- Modelling process steps (actions) instead of decisions — if outcomes lead to other outcomes rather than decisions, you have a process, not a decision tree
- Making all choices Yes/No — use descriptive multi-valued choices where possible; reduces the number of decision levels needed

---

## System Interface Table

![System Interface Table](images/system-interface.webp)

**Purpose:** Documents the business-level requirements for data passed between two systems. Used to specify what data moves, how often, in what volume, how errors are handled, and what security constraints apply.

**Template fields per interface:** Business data objects transferred, direction of transfer, frequency, volume, error handling approach, security constraints.

**When to use:** When business stakeholders have specific requirements about how systems exchange data. Gives technical teams a requirements-grounded starting point for interface design.

**When not to use:**
- When technical teams can define interface requirements themselves without business input
- For every interface — only create for interfaces with business requirements
- If the interface is purely technical with no business data considerations
