---
name: service-blueprint
description: Structure, layers, and completeness criteria for service blueprints — the standard layer model, variants, and the distinction from swim lane diagrams. Load when building, reviewing, or assessing a service blueprint.
type: reference
---

# Service Blueprint

Source: Stickdorn et al., *This Is Service Design Doing* (2018); Nielsen Norman Group, "Service Blueprints: Definition" (2017).

---

## What it is

A service blueprint maps the full delivery of a service — not just what the customer experiences, but everything that happens behind the scenes to make it possible. It extends a journey map by adding the organisational and technical infrastructure underneath the customer-facing experience.

**Use when:** You need to understand or redesign how a service actually works end-to-end — across roles, systems, and visibility boundaries. Particularly useful for as-is/to-be comparison during service improvement or automation work.

**Distinction from Swim Lane:** A swim lane shows hand-offs between roles in a single process. A service blueprint shows the full layered architecture of service delivery — multiple roles, visibility boundaries, and supporting systems — across a customer journey. All service blueprints resemble swim lanes; not all swim lanes are service blueprints.

**Distinction from Journey Map:** A journey map shows the customer experience. A service blueprint shows the customer experience *and* everything behind it. A journey map is an input to a service blueprint, not a substitute.

---

## Standard layer model

Based on NNGroup / Stickdorn. Layers run horizontally; time/phases run left to right.

| Layer | Contains | Notes |
|-------|----------|-------|
| **Physical evidence** | Artefacts the customer encounters — screens, documents, physical objects, environments | Optional but common; helps ground abstract steps in tangible touchpoints |
| **Customer actions** | What the customer does, step by step | The spine of the blueprint; drives everything below |
| — *line of interaction* — | | Boundary between customer and service provider |
| **Frontstage actions** | Visible service actions — staff behaviours, digital interactions the customer sees | Direct contact with customer |
| — *line of visibility* — | | Boundary between visible and invisible |
| **Backstage actions** | Invisible service actions — staff work the customer doesn't see | Supports frontstage but not visible |
| — *line of internal interaction* — | | Boundary between staff and support systems |
| **Support processes** | Internal processes, policies, tools that backstage relies on | Often where inefficiency and failure points concentrate |
| **Systems / technology** | Technology, platforms, databases, integrations | Optional as a separate row; sometimes merged with support processes |

---

## Structural completeness checklist

A blueprint is incomplete if any of the following are missing or unclear:

- [ ] Customer actions are grounded in research or direct observation (not assumption)
- [ ] Lines of interaction, visibility, and internal interaction are drawn and labelled
- [ ] Every frontstage action has a corresponding backstage action or support process that enables it
- [ ] Pain points, failure points, or moments of truth are marked (typically with symbols or colour)
- [ ] Time or phases are labelled across the top
- [ ] At least one actor is named per lane (role, system, or persona)
- [ ] Physical evidence is tied to specific steps, not floating
- [ ] The scope (start and end point of the journey) is defined

---

## Common variants

**As-is / To-be pair:** Two blueprints side by side or overlaid — current state and future state. Most useful for improvement or automation work. Differences between them are where the design intervention lives.

**Automation-annotated:** Backstage and support process rows annotated to show which steps are automated, manual, or partially automated. Useful for digital transformation or RPA work.

**Multi-channel:** Frontstage row split by channel (web, phone, in-person). Shows where the experience diverges by channel and where it converges.

**Simplified (3-layer):** Customer actions / Frontstage / Backstage only — no physical evidence row, no systems row. Useful for early-stage mapping or stakeholder communication where full detail obscures the point.

---

## Common completeness gaps

| Missing element | What it means |
|----------------|---------------|
| No backstage row | Blueprint is actually just a journey map |
| Frontstage with no backstage link | Invisible work hasn't been investigated — common gap in assumption-based blueprints |
| No failure points marked | Blueprint maps the happy path only — misses where the service actually breaks |
| No time/phase labels | Hard to read; steps lose sequence meaning |
| Systems merged into backstage | Obscures whether a step is a human action or a system action — matters for automation analysis |
| Scope not defined | Blueprint tries to show too much; detail level becomes inconsistent |

---

## Relationship to other diagram types

- **Input:** Journey map (customer experience layer), stakeholder map (actors to include), system/ecosystem map (technology and support actors)
- **Output:** User stories (from backstage/support gaps), process flows (zoomed-in detail of a specific backstage step), system architecture diagrams (from the systems row)
- **Companion:** As-is blueprint + to-be blueprint + gap analysis = standard service improvement artefact set
