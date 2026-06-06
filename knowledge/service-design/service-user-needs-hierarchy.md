---
name: service-user-needs-hierarchy
description: Hierarchy of user needs in service design — fundamental vs macro vs micro needs, and the what vs how distinction applied to service scoping. Load when prioritising service features, deciding what to test first, or diagnosing misaligned service scope.
type: reference
last_verified: 2026-06-06
source: https://good.services/writing/plugs-on-trains-and-meeting-user-needs (Sarah Drummond, Good Services)
---

## Three Levels of User Need

**Fundamental needs**
The core outcome the service must deliver. Must be solved before anything else is addressed.

Example: For a train service, the fundamental need is getting from A to B. Until this is solved reliably, addressing secondary needs is premature. "It's like testing the pizza delivery process tracker without ensuring the pizza is delivered."

**Macro user needs**
What users require from the service overall. Define the value proposition and potential user segments. May reveal new opportunity areas.

Example: Ability to work productively while travelling (not just arrive safely).

**Micro user needs**
How users engage with specific service mechanics. Define the interaction and delivery detail.

Example: Seat-back power outlet at the right voltage and position for a laptop.

## The Hierarchy Rule

Do not design or test macro and micro needs until fundamental needs are consistently met.

Macro and micro needs layer onto a working foundation. Designing micro detail for a broken fundamental is waste.

## What vs How in Service Scoping

**The what (service level):**
- The overall offer to users
- The value proposition
- Service outcomes
- Policy outcomes

**The how (delivery level):**
- The touchpoints and user experience
- Process and step order
- Inclusion and accessibility
- Failure points and error states
- Organisational and technical delivery capability
- Acceptance criteria

Start with defining the what. Increase fidelity and confidence in the what before investing in the how.

## Accessibility Timing

Accessibility considerations belong in the what, not the how. "Baked in from the start" — not a delivery-phase add-on.

## Prioritisation and Business Model

How user needs are prioritised is a business model question, not purely a user research question. Organisations choose whether to prioritise needs that:
- Generate revenue
- Improve inclusivity
- Enhance overall experience

The choice reflects organisational priorities. Make the choice explicitly rather than by default.

## Testing Alignment

Apply these levels to testing scope:
- **Start of alpha:** Testing what the service offer is — validating fundamental and macro needs
- **End of alpha:** Testing how the service is delivered — validating micro needs and delivery mechanics

Mixing these stages produces confused test results and premature implementation decisions.
