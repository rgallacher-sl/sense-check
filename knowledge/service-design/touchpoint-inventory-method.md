---
name: touchpoint-inventory-method
description: How to build a Touchpoint Inventory — the matrix structure (channels × journey stages), attribute cataloging, and the Quick-and-Dirty workshop process. Load when mapping current-state interactions, identifying accountability gaps, or running a cross-functional touchpoint audit.
type: reference
---

# Touchpoint Inventory Method

---

## What It Is

The Touchpoint Inventory is a living architectural document mapping every customer-facing interaction across channels and journey stages. It functions as a **density map** for resource allocation and operational risk management — not just a deliverable.

Use it to:
- Expose "empty" stages where the customer is unsupported
- Identify "congested" stages where redundant touchpoints create noise
- Surface who is accountable for every interaction
- Turn operational blind spots into managed service components

---

## Journey Hierarchy

The journey decomposes into four nested levels:

| Level | Definition | Example (Buying a Home) |
|-------|-----------|------------------------|
| **Journey** | The macro-level experience | Buying a home |
| **Stage** | A cluster of moments aligned to a customer goal | Searching / Closing / Settling in |
| **Moment** | A specific event where the customer makes progress or a decision | Touring a property / Signing the contract |
| **Touchpoint** | The unit of interaction enabling a moment | The appointment confirmation email |

One moment can be supported by multiple touchpoints. One touchpoint can span multiple moments. Design moments first; map touchpoints to moments second.

---

## Matrix Structure

| Axis | Contents |
|------|---------|
| **X-axis** | Journey Stages — customer-centric language (e.g. "Exploring my options," not "Consideration") |
| **Y-axis** | Channels of Interaction — broken down by granularity (apply Three-Facet Analysis) |
| **Cells** | Specific touchpoints where channel and stage intersect |

---

## Journey Stage Naming

Use the customer's perspective, not the organisation's funnel language.

| Journey | Sample Stages |
|---------|--------------|
| Going to the Movies | Exploring options / Deciding what to see / Going to the theatre / Buying a ticket / Getting concessions / Watching the film / After the film |
| Buying a Home | Searching / Getting prequalified / Making an offer / Applying for a loan / Getting ready for closing / Closing / Moving / Settling in |
| Emergency Room Trip | Experiencing trauma / Getting to hospital / Being admitted / Waiting for care / Getting care / Recovering / Paying bills |

---

## Attribute Catalog (Metadata per Touchpoint)

Every touchpoint in the inventory must be cataloged with:

**Core data:**
- Unique name
- Journey stage
- Associated moment
- Organisational owner (the accountable executive, not just the team)

**Analytical data:**
- Customer need(s) met
- Role: Featured / Bridge / Repair
- Connections and handoffs to adjacent touchpoints

**Performance data:**
- Shopping cart abandonment rates
- Email click-through rates
- Usage rates (mobile vs paper, digital vs in-person)
- Any other measurable efficacy indicator

---

## Quick-and-Dirty Inventory Process

Use this to get a first-pass inventory with cross-functional stakeholders in a workshop setting.

**Step 1 — Agree on channels (rows)**
Use the Common Channels taxonomy as a starting point. Break down broad categories (e.g. split "Digital" into "Mobile App" vs "Mobile Web") based on technological affordances. Apply the Three-Facet Analysis where definitions are disputed.

**Step 2 — Define journey stages (columns)**
Use hypothesis-driven, customer-perspective naming. Start with 5–8 stages. Refine iteratively — stages emerge from customer research, not internal process maps.

**Step 3 — Fill the matrix**
Iterate through intersections. For each cell: identify existing touchpoints. Mark cells with no touchpoints — these are coverage gaps.

**Step 4 — Audit for quality and accountability**
For each touchpoint, identify the accountable executive. Ask:
- If there is no identified customer need for this touchpoint, why does it exist?
- Where is the experience "out of tune"?
- Use red (friction/sad) and green (smooth/happy) heuristics to evaluate performance in real-time.

**Output:** A visual canvas of the current-state experience showing coverage, ownership, and quality signals.

---

## Workshop Heuristics

- **Participatory cataloging works.** Tasking front-line staff to identify their own touchpoints produces rapid discovery and builds empathy with quality standards simultaneously (case: Public Library System).
- **Reveal interdependencies.** The Rail Europe inventory surfaced cross-departmental handoffs (marketing → digital → call centre) that were invisible to individual stakeholders — creating shared "Opportunity Spaces."
- **Bridge touchpoints need joint ownership.** CVS/Target partnership: the "Go to CVS Pharmacy" wayfinding link required coordinating between two separate company cultures and digital footprints. Bridge touchpoints without dual ownership break silently.

---

## Inside-Out Discovery: Multi-Lens Call Center Diagnostics

Call centres surface the gap between what the digital system promises and what customers actually experience. Use this pattern when digital touchpoints are failing silently or when call volume is high but cause is unclear.

**Step 1 — Audit recorded calls**
Listen past compliance scripts. Identify customer language, emotional triggers, and recurring problem descriptions. Note what the customer says they were trying to do before they called.

**Step 2 — Run side-by-sides**
Observe agents in their working environment. Identify the tools, workarounds, and constraints preventing agents from resolving issues. The agent's screen is a hidden touchpoint.

**Step 3 — Cross-reference fail points**
Map call reasons against digital analytics. Identify the specific touchpoint (error page, dead end, form failure) that preceded each inbound call. This reveals where Bridge touchpoints are broken.

**Step 4 — Service blueprint the back-end**
Map behind-the-scenes actions and internal systems causing customer-facing dissonance. Adjacent touchpoints are often owned by different departments with no shared visibility.

**Key diagnostic questions:**

- What was the customer trying to do before they called?
- Which internal tool or policy is preventing the agent from resolving this?

**Output:** A fail-point map that translates call volume into specific touchpoint gaps for the Touchpoint Inventory.

---

## What "Out of Tune" Looks Like

| Signal | Diagnosis |
|--------|-----------|
| Cell is empty (no touchpoint) | Gap — customer unsupported at this stage in this channel |
| Cell has 3+ touchpoints | Congestion — likely redundancy or competing ownership |
| No accountable owner identified | Orphaned touchpoint — systemic dissonance risk |
| Touchpoint exists but no customer need mapped | Should-not-exist — remove or reframe |
| Touchpoint exists but no performance metric | Unmeasured — cannot improve what isn't tracked |
