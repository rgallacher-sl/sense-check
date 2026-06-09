---
name: requirements-ba-archetypes
description: Business Analyst role as Creative Inventor vs passive Scribe, four BA background archetypes with specific failure modes and mitigations, and the BA skill portfolio — load when staffing a discovery team, diagnosing why requirements are failing, or designing a BA role
type: reference
last_verified: 2026-06-09
---

# Business Analyst Role and Archetypes

Source: Wiegers, *Software Requirements* — the BA as reasoning catalyst

---

## BA Role: Creative Inventor, Not Scribe

**Scribe model (wrong):** Records whatever stakeholders say. Produces a document reflecting stated wants, not underlying needs.

**Creative Inventor model (correct):** Discovers what is needed even when the user cannot articulate it. Distinguishes wants from needs. Surfaces implicit requirements. Challenges assumptions. Proposes alternatives.

The BA is the Principal Interpreter of the project — the person responsible for closing the Expectation Gap.

---

## BA Skill Portfolio

Four cognitive strategies that distinguish effective BAs:

**Systems Thinking:** Seeing how a change in one module creates ripple effects in distant areas. Reasoning pattern: mapping the dependency graph before recommending a change.

**Analytical Thinking:** Decomposing fuzzy statements into concrete, measurable requirements. "The system must be fast" → "Response time ≤ 2 seconds for 95th percentile requests." Reasoning pattern: dimensional decomposition.

**Active Listening:** Filtering solution-biased requests to find the underlying business need. A user saying "add a 'Like' button" may be expressing "I want scientists to share feedback on reagent quality." Reasoning pattern: objective-driven signal processing.

**Facilitation:** Moving stakeholders from conflicting wants to consensus on shared needs. Reasoning pattern: conflict de-escalation and consensus modeling.

---

## BA Background Archetypes

| Archetype | Strength | Failure Pattern | Mitigation |
|-----------|----------|----------------|------------|
| Former User | Deep domain knowledge; speaks the user's language | **Solution-Bias** — focuses on how they did it in the old system rather than what needs to change | Pair with a Developer to challenge technical feasibility and new process possibilities |
| Former Developer | Understands technical constraints and feasibility | **Technical Jargon** — alienates business stakeholders with implementation language | Mentoring on active listening; frame everything in business-value language |
| Former Project Manager | Strong organisation and communication skills | **Process-Focus** — prioritises timeline over requirements quality; "good enough" specs to hit a gate | Mandate formal requirements inspections to enforce quality before moving to build |
| Subject Matter Expert (SME) | Expert understanding of current business rules | **Implicit Assumptions** — fails to document "obvious" knowledge that developers don't share | Use a "Rookie Reviewer" — someone unfamiliar with the domain reads the spec and flags every assumed piece of knowledge |

---

## Common Requirements Failure Modes

**Gold Plating:** Developers add features the customer didn't request. Wastes resources, inflates testing scope. Mitigation: Traceability filter — every feature must map to a business objective.

**Ambiguity:** A requirement statement has multiple valid interpretations. Mitigation: Collaborative validation — if two reviewers interpret a statement differently, the requirement is broken and must be rewritten before any code starts.

**Insufficient Involvement:** Customers don't dedicate enough time to the requirements process. Produces the Expectation Gap failure pattern. Mitigation: Assign Product Champions — one authorised representative per user class who participates consistently throughout discovery.

---

## Product Champion Pattern

One representative per user class, authorised to make decisions for their group. The Product Champion:
- Attends elicitation sessions and reviews
- Has authority to accept or reject proposed requirements on behalf of their class
- Escalates decisions they cannot make within an agreed timeframe

Without Product Champions, the BA elicits from whoever is available — which produces requirements that reflect availability, not authority.
