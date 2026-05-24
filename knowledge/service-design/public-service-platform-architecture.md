---
name: public-service-platform-architecture
description: Five-layer anatomy of government digital platforms, rules-as-code pattern, data-as-infrastructure model, and accountability design for automated decisions — load when designing public service systems or assessing government platform maturity
type: knowledge
---

## Five-layer platform anatomy

| Layer | Definition |
|-------|-----------|
| **Services** | Specific outcomes the public interacts with (e.g. getting a vaccination, becoming a foster carer). May be digital and physical. |
| **Credentials** | Digital proof of actions or status. Records what a person *has done*, not who they *are*. |
| **Rules** | Policy and legislation converted into software code and exposed via API. |
| **Components** | Reusable units providing common functionality across services (messaging, booking, credential verification). |
| **Data** | Foundational information about people, places, and organisations — managed as a shared resource. |

Rules, components, and data are "digital infrastructure." Services and credentials are built on top of it.

**Credential distinction:** "I have done" (credential proving completion) is architecturally separate from "I am" (identity). Conflating them creates identity-verification bottlenecks for tasks that only require status verification.

---

## Rules as code

Rules as code converts legally binding policy into machine-readable software accessible via API.

- Eligibility rules become callable functions, not manual interpretations.
- Policy changes propagate automatically across all services consuming the rule API.
- Makes the rules the state is applying to citizens auditable and testable.

**Failure mode:** Rules embedded in application code rather than exposed as shared APIs. Changes require service-level deployments rather than rule-layer updates. Inconsistencies across services using the same underlying policy become untraceable.

---

## Data as infrastructure, not data sharing

**Data sharing (legacy):** Data is copied between agencies. Each copy is an independent record that diverges over time. Results in duplication, outdated records, and version disputes. Equivalent to photocopying.

**Data as infrastructure (target):**
- *Approach A:* Multiple agencies hold their own records but subscribe to change events in each other's systems. Updates cascade automatically.
- *Approach B:* Data stored once, accessed directly by multiple services via a common management layer.

The original record is the single source of truth. No copies exist to fall out of sync.

---

## Designing the seams, not seamless design

Seamless design hides the workings of government. Seam design makes them navigable.

**Seamless design goal:** Remove all friction. Users should not need to know multiple systems or agencies are involved.

**Seam design goal:** Orient users, provide a sense of place, and give routes to understand the rules being applied. Users can locate themselves within the system and challenge incorrect outcomes.

Designing the seams is an accountability mechanism, not a UX failure. A service that obscures its rules produces "computer says no" outcomes with no recourse.

**Practical requirements:**
- Show the rule being applied at the point of decision.
- Provide a challenge mechanism — not a complaints link.
- Do not hide eligibility logic behind opaque "your application is processing" states.

---

## Accountability for automated decisions

Public services shift accountability risk when they automate decisions.

**Three requirements for accountable automation:**

1. **Auditability** — The way digital services work and change must be part of the public record, equivalent to publishing laws.
2. **State capacity** — The state must retain the ability to understand and operate its own infrastructure. Outsourcing logic to private suppliers without retaining competency creates an "immunity to treachery" failure: the state can no longer verify what rules are being applied.
3. **Transparency at point of use** — Users receive a clear explanation of the rule applied to their case and a mechanism to challenge it.

**Software as politics:** If code is law, then automated software that applies policy is a political act. Changes to decision logic without public record are equivalent to unannounced changes in legislation.

---

## See also

- [delivery-mechanisms-communication.md](delivery-mechanisms-communication.md) — channel options for the components layer (messaging, notifications)
- [delivery-mechanisms-identity.md](delivery-mechanisms-identity.md) — credential and identity mechanism options for the credentials layer
- [delivery-mechanisms-automation.md](delivery-mechanisms-automation.md) — automation patterns for the rules and components layers

---

## Beyond "start with user needs"

"Start with user needs" (GDS era framing) is insufficient for complex public services.

Public services often involve incompatible interests: the state's need to categorise, the citizen's need to navigate their actual circumstances. These cannot be resolved by user research alone.

Design must also account for:
- Who is not in the room (future claimants, edge cases not represented in research)
- What assumptions the eligibility rules embed about how people live
- Whether the service allows democratic challenge to those assumptions over time
