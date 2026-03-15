---
name: bets-assessment-model
description: How to size and scope a strategic bet — 90% confidence interval across five dimensions, and the operational envelope (drivers, constraints, floats, assumption logic). Load when evaluating confidence in an initiative, scoping effort estimates, or defining what a bet is and is not optimising for.
tags: [strategy, bets, confidence-interval, estimation, constraints, assumptions]
---

# Strategic Bets — Assessment Model

---

## 90% Confidence Interval Model

Assess every bet across five dimensions using a 90% confidence interval before committing resources. A wide interval signals high uncertainty, not a reason to avoid — a wide interval on a high-value bet outranks a narrow interval on a low-value one.

| Dimension | What to assess | Wide CI means |
|-----------|----------------|---------------|
| Opportunity size | Range of potential value from zero to local maximum | High uncertainty on value |
| Experimentation friendliness | Ability to de-risk through low-cost learning cycles | Unknown whether incremental testing is possible |
| Intervention effort | Duration range (1 hour to 1 year) | High variance — e.g. "1 week to 1 year" |
| Intervention certainty | Confidence that any solution to the problem is possible | Low confidence the problem is solvable at all |
| Intervention selection | Confidence the chosen solution beats viable alternatives | Chosen path is unproven |

---

## Operational Envelope: The Rule of Two

More than two drivers or two limiting constraints causes execution failure. Define the envelope before starting.

| Element | Definition | Example |
|---------|-----------|---------|
| **Driver** | Core goal the bet is optimising for | "Increase lead quality" |
| **Limiting constraint** | Mandatory boundary that cannot be crossed | "Must function within existing security architecture" |
| **Float** | Area of explicit flexibility | "Specific UI component is optional" |
| **Enabling constraint** | Temporary restriction chosen to force progress | "Ignore mobile optimisation for the first 14 days" |

**Rule:** Maximum two drivers. Maximum two limiting constraints. More than this is a signal the bet is too broad.

---

## Assumption Logic Hierarchy

Articulate every bet through this chain before commitment. It surfaces hidden risks by forcing explicit separation of facts from assumptions.

1. **Goal (Driver):** What the bet is optimising for
2. **Because (Rationale):** Split into:
   - *Because we know:* Established fact — not subject to the bet
   - *Because we assume:* Hypothesis — the bet exists partly to test this
3. **While / Without:** Constraints and dependencies that must be respected
4. **By:** The specific solution (child bet) being deployed

**Why the split matters:** An assumption treated as a fact hides the real risk. Identifying which "because" is an assumption reveals what must be validated before scaling investment.
