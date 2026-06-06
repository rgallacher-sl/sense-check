---
name: service-design-test-and-learn
description: Five-step test and learn methodology for service design — what vs how distinction, fidelity selection, riskiest assumption first, green shoots for long-term services. Load when planning service prototyping, designing a testing approach, or deciding what to test first.
type: reference
last_verified: 2026-06-06
source: https://good.services/writing/test-and-learn (Sarah Drummond, Good Services)
---

## Core Principle

Testing services is not the same as testing code. Service testing enables continuous direction changes over long periods. It requires organisational commitment to implementing learnings, not just generating insights.

## Step 1: Understand Your Scope — What vs How

Two distinct testing modes. Never conflate them.

**Testing the what:** Validating the service offer itself. Does this intervention (the meal delivery, the referral pathway, the support model) actually address the intended outcome?

**Testing the how:** Validating delivery mechanics. Does the booking process work? Is it accessible? Can the organisation deliver at this scale?

Test the *what* before investing in the *how*. Getting caught up in interface detail before validating the offer wastes significant resource.

### Hypothesis-driven design format

```
We believe that [intervention]
To find out if this is true we will [test method]
And measure [indicator]
We are successful if [success criterion]
```

Example (housing vulnerability identification):
"We believe that we can scale our ability to find residents who need support by asking repair teams if they have spotted signs of vulnerability. To find out if this is true we will train a small cohort of repair teams and measure reports received. We are successful if we identify genuine vulnerable residents."

Result: 75 reports in two weeks from six operatives, four previously undocumented vulnerable residents identified. Only then did they prototype the how (form design, process, handling).

## Step 2: Choose the Right Fidelity

Goal: fastest, cheapest test that gives the most insight without causing harm.

**Low fidelity (paper sketches):** Enables conversation, doesn't test actual interaction.

**High fidelity:** Risks spending resource perfecting a flawed idea.

**Wizard of Oz:** Simulates system behaviour with people behind the scenes. Tests user interaction without technical build.

**In-situ testing beats lab testing** for services. Testing identity verification inside actual Timpsons stores (not a lab) revealed that 13 of 16 users were comfortable — but trust issues emerged when staff took documents out of sight. Lab testing would have missed this.

## Step 3: Test Riskiest Assumptions First

With limited resources, test where confidence is lowest and impact is highest.

Three dimensions to examine:
- **Users:** How will users behave, interact, or choose?
- **Organisational:** Can the organisation deliver? Are there policy or legislative constraints?
- **Technical:** Can the design be built? Will systems handle demand? Can systems share data?

Example (free school meals auto-allocation): The riskiest assumption was technical — could an algorithm accurately identify eligible students by blending data from three separate systems? The team invested disproportionate resources there first. Result: 2,275 additional pupils registered (21% increase). Testing the interface before validating the algorithm would have been wasted effort.

## Step 4: Define Success Criteria Before Testing

A good service works for users, staff, the organisation, and the environment. Define success for each group before starting. Measure failure as a signal, not a verdict.

During testing, ask for each stakeholder group at each service stage:
- Did users feel confident in next steps?
- Did the organisation obtain the data it needed?
- Were eligibility criteria enforced correctly?
- Were staff able to do their jobs without excessive burden?

## Step 5: Test for Long-Term Change, Not Just Short-Term

A/B testing and randomised controlled trials fail for services with outcomes spanning months or years, or where multiple teams work toward joint objectives.

**Avoid "pilotitis":** Multi-year pilots producing reports no one implements. Demoralises teams, wastes resources.

**Use green shoots:** Early indicators suggesting progress toward long-term goals. Identify before testing begins:
- What do we want to see more of?
- What do we want to see less of?
- What behaviours should we observe?

Example (Craigroyston community outcomes, Edinburgh): Long-term family outcomes measured through early indicators — school exam results (improved to best in 10 years by August 2012), midwife ante-natal classes relocated to community venues, text reminders added for harder-to-reach parents. Quarterly reviews allowed course correction without waiting years for outcome data.
