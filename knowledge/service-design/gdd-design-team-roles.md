---
name: gdd-design-team-roles
description: Goal-Directed Design team structure — Generator/Synthesizer duality, design engineer role, and COGS mismatch failure mode — load when assembling a design team or allocating design roles on a product project
type: reference
last_verified: 2026-06-07
source: Kim Goodwin, Designing for the Digital Age (Goal-Directed Design)
---

## Generator vs Synthesizer (IxDG / IxDS)

A single designer cannot simultaneously ideate visual structures and analyse narrative consistency. These are cognitive specialisations that conflict when combined in one person under pressure.

| Role | Responsibility | Cognitive mode |
|------|---------------|----------------|
| Interaction Designer — Generator (IxDG) | Leads visual ideation, structural visualisation, flow sketching | Generative: produce concrete structures quickly |
| Interaction Designer — Synthesizer (IxDS) | Leads analysis, documentation, narrative consistency | Analytical: ensure the design "tells a complete story" |

**IxDS failure mode detection:** The Synthesizer identifies logical gaps by attempting to explain the design to someone outside the project. If the explanation breaks down, the design has a hole. A pure Generator team ships designs that confuse engineers at handoff.

**Staffing failure modes:**
- Two Generators → visual competition, no narrative coherence
- No Synthesizer → logical inconsistencies surface in engineering, not design
- No Generator → slow visualisation, abstract specifications engineers can't build from

## Design Engineer Role

The Design Engineer's job is to determine what is *possible within physics*, not what is *feasible within the current sprint*. They prevent "we don't know how yet" from becoming "it can't be done."

**Responsibilities:**
- Rapid throwaway prototyping to validate technical viability of novel interactions
- Translating design intent into implementation cost estimates
- Experimenting at technical frontiers before the design is locked

**When to involve:** During framework definition and detailed design when novel interactions are proposed — not during implementation of standard, well-documented patterns.

**Failure mode:** Allowing legacy technical debt or sprint constraints to dictate UX before viability has been tested. A design engineer surfaces the actual constraint so the team can decide — not assume.

## COGS Mismatch

A COGS (cost of goods sold) mismatch occurs when a proposed interaction design ignores manufacturing economics. Common in hardware and embedded product design.

**Definition:** Proposing high-fidelity interactions (e.g., custom OLED touchscreen, complex physical controls) on products with low-margin manufacturing budgets.

**Example:** A device intended to retail at £20 cannot carry a custom high-resolution display. Proposing one is a specification error, not a design aspiration.

**Prevention:** Involve industrial designers and design engineers during framework definition to align on the Bill of Materials (BOM) before detailing interactions. Any physical control or display specified must be costed against the BOM before it enters the specification.

**Scope:** Hardware, industrial design, embedded systems, IoT. Not applicable to pure software where per-unit manufacturing cost is zero.

## Core Design Team Roles (Summary)

| Role | Primary output |
|------|---------------|
| Interaction Designer — Generator (IxDG) | Structural sketches and interaction flows |
| Interaction Designer — Synthesizer (IxDS) | Documented specifications and narrative coherence |
| Visual Interface Designer (VisD) | Visual language, brand translation to pixels |
| Industrial Designer (ID) | Hardware form, ergonomics, cost-effective manufacture |
| Design Team Lead | Engagement quality, stakeholder alignment, objective direction |
| Design Engineer | Technical feasibility, prototype validation, implementation cost |
| Subject Matter Expert (SME) | Domain knowledge, industry vocabulary, practice standards |
