---
name: gdd-persona-and-requirements
description: Goal-Directed Design technique for constructing personas from behavioral variables and deriving functional requirements via context scenarios — load when synthesising user research into design targets or generating requirements from persona models
type: reference
last_verified: 2026-06-07
source: Kim Goodwin, Designing for the Digital Age (Goal-Directed Design)
---

## Behavioral Variable Mapping (Persona Construction)

Personas built from demographic averages ("35-year-old male") don't predict behavior. Build from behavioral variables instead.

**Process:**
1. Identify behavioral variables — dimensions that differentiate how people actually behave (e.g., frequency of use, expertise level, technical comfort, degree of autonomy)
2. Map each research participant against these variables — place each interviewee on the spectrum for each dimension
3. Identify clusters — groups of participants who map to similar points across multiple variables simultaneously
4. Synthesize each cluster into an archetype — a named persona with specific goals and a research-grounded narrative

**Rule:** Clusters are the signal. A persona with no cluster behind it is a fictional character, not a behavioral archetype.

**Failure mode:** Designing for the "average user" (the statistical middle of all variables) produces a product that serves no real user well. Design for a specific archetype — the edge satisfies the middle.

## Self-Reporting Error (The "Naked on the Bus" Effect)

Interviewees omit habitual or obvious actions because they are no longer consciously aware of them. Someone says "I ate breakfast" and omits "I checked the traffic report" because the check is automatic.

**Checklist for minimising self-reporting error:**
- Observe in context — interview users in their actual work environment, not a meeting room
- Use the guided tour — ask the user to physically show you the objects, files, and tools they use
- Look for habitual artifacts — sticky notes, cheat sheets, and manual workarounds reveal undisclosed steps
- Ask naive questions — force the user to explain steps they consider obvious ("Walk me through exactly what happens after you open it")
- Verify with artifacts — cross-reference verbal accounts with physical evidence found during the tour

## Latent Problem Extraction

Stakeholders communicate intent through proposed features, not underlying constraints. The feature is a symptom; the constraint is the requirement.

**Process:**
1. Acknowledge the suggested solution
2. Ask: "What problem is that solution meant to solve?"
3. Identify the physical or cognitive constraint driving the suggestion
4. Translate the constraint into a design requirement

**Example:** Executive says "make it more like a cell phone." Literal interpretation → add a dialer. Latent interpretation → device takes up too much desk space, needs to be pocket-sized and foldable. Requirement: compact, foldable form factor.

**Application:** Apply to any stakeholder feature request before accepting it as a requirement. The feature they name is rarely the requirement they need.

## Goal-to-Function Mapping (Context Scenarios → Requirements)

Brainstorming feature lists produces bloat and goal misalignment. Requirements derived from persona scenarios are traceable to real user goals.

**Process:**
1. Start with Persona Goals — what the persona is trying to achieve, not what they want the system to do
2. Draft Context Scenarios — narrative stories describing the persona achieving their goal in an ideal future system ("Rob opens the scheduling view and immediately sees which rooms are double-booked...")
3. Extract Functional Requirements — what the system must do to make each story possible
4. Extract Data Requirements — what information the system must surface at each step

**Rule:** Every functional requirement must trace back to a step in a context scenario. Features that don't appear in any scenario belong in a separate "future consideration" list, not the active spec.

**Output:** A prioritised, persona-grounded requirements list. Engineering can see why each requirement exists.
