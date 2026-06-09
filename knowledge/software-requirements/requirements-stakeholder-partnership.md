---
name: requirements-stakeholder-partnership
description: Expectation Gap management, Requirements Bill of Rights and Responsibilities (10+10 social contract), and six decision architecture modes — load when setting up a discovery engagement, managing stakeholder dynamics, or defining who has the "D" on requirements decisions
type: reference
last_verified: 2026-06-09
---

# Requirements Stakeholder Partnership

Source: Wiegers, *Software Requirements* — the social layer of requirements engineering

---

## The Expectation Gap

**Definition:** The cognitive distance between a customer's true needs and a developer's implemented solution.

**Mechanism:** The gap does not grow linearly — it grows exponentially when contact points (reviews, prototypes, feedback loops) are absent. Each contact point corrects the developer's mental model before it diverges further.

**Implication for engagements:** Frequent structured touchpoints are not overhead — they are the primary mechanism for closing the gap before it becomes expensive rework.

**1:100 cost-of-rework ratio:** A defect identified during elicitation costs 1 unit to fix. The same defect found after release costs 100 units. The multiplier is why upfront investment in requirements pays off.

---

## Requirements Bill of Rights (Customer)

Customers are entitled to expect the following from Business Analysts:

1. BAs speak the customer's language — not technical jargon.
2. BAs learn about the customer's business domain.
3. Requirements are recorded in an appropriate, retrievable form.
4. BAs explain their working practices and why they use them.
5. The customer can change requirements through a defined process.
6. Mutual respect throughout the engagement.
7. BAs suggest alternatives and challenge assumptions, not just record requests.
8. Ease-of-use and quality attributes are treated as real requirements.
9. BAs identify reuse opportunities to avoid redundant build.
10. The delivered system meets the customer's actual needs.

---

## Requirements Bill of Responsibilities (Customer)

Customers are responsible for:

1. Educating BAs about the business domain — don't assume they know it.
2. Dedicating time to the elicitation process — insufficient involvement is the leading indicator of project failure.
3. Being specific and precise — vague input forces developers to guess.
4. Making timely decisions — latency stalls the pipeline and burns budget.
5. Respecting feasibility assessments — ignoring technical reality leads to over-promising.
6. Setting realistic priorities — "everything is high priority" produces zero focus.
7. Reviewing and evaluating work products — defects found in production are the most expensive to fix.
8. Establishing acceptance criteria upfront — without them, "done" is undefined.
9. Communicating requirement changes promptly — late notice causes avoidable rework.
10. Respecting the process — bypassing it creates chaos and undermines integrity.

---

## Decision Architecture: Six Modes

**Rule:** Establish which mode applies to each class of requirements decision before the project starts. Ambiguity about "who has the D" is a velocity killer.

| Mode | Mechanism | Use when | Risk |
|------|-----------|----------|------|
| Leader Decides | One person chooses without group input | Low-impact tactical choices needing speed | Low commitment from team |
| Majority Vote | Simple count | Fast, clear resolution needed | Creates a "loser class" that may quietly undermine the decision |
| Unanimous | Everyone must agree | High-stakes, high-commitment decisions | Analysis Paralysis; one dissenter can veto indefinitely |
| Consensus | Everyone can live with and support the decision | Gold standard — most requirements decisions | Requires negotiation; slower |
| Delegation | Authority given to a Subject Matter Expert | Technical choices needing specialist knowledge | SME may not understand business trade-offs |
| Veto | Group decides, senior sponsor can override | Hierarchical organisations needing executive alignment | Creates dependency on sponsor availability |

**Consensus vs Unanimous:** Consensus does not mean everyone agrees it is the best answer — it means everyone can support moving forward with it. Unanimous requires genuine agreement. For most requirements decisions, Consensus is the correct mode.
