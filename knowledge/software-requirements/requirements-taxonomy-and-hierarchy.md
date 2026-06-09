---
name: requirements-taxonomy-and-hierarchy
description: What counts as a requirement vs a feature vs a constraint, and the three-level hierarchy (business → user → functional) — load when defining scope, structuring a discovery, or deciding what level to write a requirement at
type: reference
last_verified: 2026-06-09
---

# Requirements Taxonomy and Three-Level Hierarchy

Source: Wiegers, *Software Requirements* — requirements engineering fundamentals

---

## The Mind-Reading Fallacy

Developers and stakeholders default to assuming shared understanding without explicit verification. Requirements engineering exists to prevent this. A requirement is the fundamental reasoning unit that anchors design trajectory. If a piece of information does not drive a design choice, it is noise; if it does, it is a strategic anchor.

---

## Requirements Taxonomy

| Term | What it is | Informational purpose |
|------|-----------|----------------------|
| Business Requirement | High-level objective — the "Why" of the investment | Aligns project to organisational strategy and ROI |
| Business Rule | Policy, guideline, or regulation constraining business operations | Origin for specific functional behaviours |
| Constraint | Restriction on available design choices | Defines the solution space boundary |
| External Interface | Connection between software and the outside world | Manages boundaries between systems, hardware, and users |
| Feature | Logically related group of capabilities providing user value | High-level summary of system utility |
| Functional Requirement | Behaviour the system exhibits under specific conditions | "Shall" statements that drive construction |
| Nonfunctional Requirement | Property the system must exhibit (e.g. performance, security) | Ensures the system is fit for use |
| Quality Attribute | Nonfunctional requirement describing performance/service level | Determines user satisfaction and maintainability |
| System Requirement | Top-level requirements for products containing hardware and software | Manages allocation of requirements across subsystems |
| User Requirement | Goal or task a specific user class must perform | Bridges business goals and technical specs |

---

## The Three-Level Mental Model

Every line of code must trace back to a business objective through this hierarchy.

### Level 1: Business Requirements

**What it is:** High-level objectives and business benefits — revenue growth, cost reduction, compliance.

**What it answers:** Why is this capital being spent?

**When to use:** Project inception — defines Vision and Scope.

**When not to use:** When discussing UI elements or database schemas.

**Common failure modes:**
- Vague objectives ("become world-class") that are not measurable or verifiable
- Mixing objectives with solutions ("build a kiosk" instead of "reduce counter costs by 25%")

**Owner:** Executive Leadership, Marketing.

---

### Level 2: User Requirements

**What it is:** Tasks or goals users must achieve — expressed as Use Cases or User Stories.

**What it answers:** What will users do with this system?

**When to use:** Discovery workshops — maps the user's workflow and operational needs.

**When not to use:** For documenting internal system logic invisible to users.

**Common failure modes:**
- Solution-bias: users describe how they want the system to look rather than what they need to do
- Confusing user requirements with functional requirements (specifying implementation)

**Owner:** Product Champion, End Users.

---

### Level 3: Functional Requirements

**What it is:** Detailed behaviours the system must exhibit to enable Level 2 requirements.

**What it answers:** What must the system do in this situation?

**When to use:** Software Requirements Specification (SRS) — the foundation for code and test cases.

**When not to use:** For project management tasks or business process documentation.

**How they are formed:** Derived from use cases and business rules, written as "shall" statements.

**Common failure modes:**
- Ambiguity (multiple valid interpretations) → inconsistent implementation
- Requirements without acceptance criteria → no way to verify "done"

**Owner:** Developers, Testers.

---

## Traceability Rule

Every functional requirement must trace to a user requirement, which must trace to a business requirement. A requirement without this lineage is a candidate for removal or deferral.
