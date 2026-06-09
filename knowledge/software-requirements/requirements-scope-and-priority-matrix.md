---
name: requirements-scope-and-priority-matrix
description: How to manage scope — the Problem-Objective traceability chain, Priority Matrix for scope negotiation under pressure, and sign-off as a managed baseline not a freeze — load when defining what's in/out of scope or negotiating under schedule compression
type: reference
last_verified: 2026-06-09
---

# Requirements Scope and Priority Matrix

Source: Wiegers, *Software Requirements* — scope management and prioritisation

---

## The Problem-Objective Traceability Chain

Every feature must trace back to a business objective. The chain:

1. **Business Problem** → "We buy chemicals we already have."
2. **Business Objective** → "Reduce redundant chemical purchases by 25%."
3. **Product Feature** → "Real-time global inventory search."
4. **Functional Requirement** → "The system shall display the location and expiration date of all searched chemicals."

If a requested feature cannot be traced to an objective, it is Gold Plating. Reject or defer it.

---

## Gold Plating Defined

Gold Plating: adding features that weren't requested ("cool to have") or that developers add unilaterally.

**Effect:** Wastes resources. Increases testing surface. Creates maintenance burden.

**Mitigation:** The Traceability Filter — ask "Which business objective does this map to?" If no answer, the feature doesn't belong in this release.

---

## Priority Matrix for Scope Negotiation

When a project faces Schedule Compression or resource constraints, decisions must be made against an agreed-upon priority matrix. The matrix categorises five project dimensions into three roles:

| Dimension | Constraint (non-negotiable limit) | Driver (primary goal) | Degree of Freedom (can flex) |
|-----------|-----------------------------------|-----------------------|------------------------------|
| Features | | | Flexible |
| Quality | Non-negotiable | | |
| Schedule | | Critical Date | |
| Cost | | | Flexible |
| Staff | Fixed | | |

**Reading the matrix:** If the project hits a schedule compression event and Quality and Staff are constraints, the only degrees of freedom are Features and Cost. The correct response is to cut scope — not to sacrifice quality or add unbudgeted staff.

**Why this matters:** Without an agreed matrix, every scope discussion becomes a political fight. The matrix makes trade-offs explicit and business-driven before the crisis hits.

---

## Scope Choice vs Scope Creep

**Scope Creep:** Unmanaged growth — features added without evaluating impact on cost, schedule, or quality.

**Scope Choice:** Deliberate inclusion/exclusion decisions anchored to the business objective.

The antidote to scope creep is not a freeze — it is a documented scope choice with a change control process.

---

## Sign-Off as Baseline, Not Weapon

**Common misuse:** Using sign-off to "freeze" requirements and block all future changes.

**Strategic logic:** Sign-off establishes a Requirements Baseline — a snapshot of the agreed-upon scope at a point in time. It does not prevent change; it routes change through a process.

**What sign-off actually means:** "This represents our best understanding today. Future changes go through the Change Control Process, which may require renegotiating cost, resource, and schedule commitments."

**Why this matters:** Treating sign-off as a contract to enforce against customers creates adversarial relationships and produces a product that doesn't fit the market when it ships. Treating it as a managed baseline keeps the system agile while maintaining architectural integrity.

---

## Templates as Gap Detectors

Requirements document templates expose undiscussed risks. An empty section (e.g. "Internationalisation", "Audit Logging") signals that the team hasn't considered that domain.

**Rule:** If a section doesn't apply, delete it with a brief note. If it's blank, it's a risk to address — not a section to skip.
