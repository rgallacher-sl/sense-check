---
name: government-digital-reform-mental-models
description: Four diagnostic mental models for government digital reform — status quo bias, intentional friction, efficiency trap, and probabilistic AI language — load when redesigning legacy public systems or designing AI-driven eligibility tools
type: knowledge
last_verified: 2026-06-08
---

## Past as a Different Future

Existing government systems are not a neutral baseline — they are the materialised vision of a past era's designers, shaped by the constraints and political settlements of their time.

**Diagnostic use:** When a legacy system appears "unchangeable," audit its physical or technical materials (mainframes, paper-based workflows, plexiglass dispensers) to identify the era and assumptions that produced it. What was "modern" then is today's constraint.

**Why this matters:** Status quo bias treats existing bureaucracy as natural. This model reveals it as a contingent design choice — one that can be superseded by a new design.

**Failure mode:** Architectural nostalgia — romanticising the old system while designing a "new" system that embeds today's assumptions as tomorrow's constraint.

---

## Burden as Policy Choice

Administrative complexity in public services is often intentional, not accidental.

**Mechanism:** High compliance costs suppress enrollment. When eligibility checks are burdensome, fewer eligible people claim — which reduces fiscal exposure without changing stated entitlement.

**Signal:** If enrollment rates fluctuate with political leadership but eligibility criteria haven't changed, burden is being used as a lever.

**Design implication:** Reducing burden is a political act, not just a UX improvement. Teams redesigning eligibility flows will encounter resistance that is not purely technical.

**Example failure:** A dental care scheme fining citizens for fraudulent free care claims while using a manual questionnaire to verify eligibility — when the state already held the data needed to automate the check.

---

## The Efficiency Trap

Digital transformation driven by internal government cost-savings often reduces agency costs while increasing citizen costs.

**The trap:** A business case that counts call-centre closures as savings does not count the hours of citizen time spent navigating self-service tools instead. The total cost increases; only its bearer changes.

**Detection:** If the primary metric for a transformation programme is headcount reduction or processing cost, apply this check: what new effort is being transferred to the public?

**Counter-metric:** Measure the total burden across both sides. Government efficiency gains must be offset against citizen time costs to give a true picture.

**Related:** [[administrative-burden-reduction]] for the full taxonomy of burden types.

---

## Likely and Probably: AI Language in Legal Contexts

AI is non-deterministic (probabilistic outputs). Law and eligibility rules are deterministic (fixed and certain). Applying AI outputs directly to legal decisions creates an accountability gap.

**Heuristic:** Use probabilistic framing for AI-generated eligibility recommendations.

- Use: "You are **likely** eligible" or "You are **probably** eligible"
- Avoid: "You are eligible" (states a legal conclusion the AI cannot reliably make)

**Why:** Probabilistic language creates a legal buffer that allows AI to surface valuable support options without the system asserting a legal conclusion. It preserves human agency at the decision point.

**When to apply:** Any AI-assisted eligibility check, benefit recommendation, or entitlement assessment in a public service context.

**Failure mode:** Treating AI output as deterministic — either over-relying on it (no human review) or under-using it (refusing to surface it because it can't be "certain").

**See also:** [[public-service-platform-architecture]] for accountability requirements for automated decisions, and [[delivery-mechanisms-automation]] for automation patterns.
