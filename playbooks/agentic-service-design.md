---
name: agentic-service-design
description: Service design methodology for agentic transformation engagements — guarantee design approach replacing user-centred framing with outcome, authority, and information lenses. For use in the service design phase of an agentic transformation sprint.
type: playbook
---

# Agentic Service Design — Guarantee Design

A methodology for the service design phase of agentic transformation engagements. Distinct from standard service design: the central question is not "what do users need?" but "what must the service guarantee, and what must remain human to guarantee it?"

Load alongside: [agentic-transformation.md](agentic-transformation.md) — this playbook covers Phase 4 (design future state) in depth.

---

## The core reframe

Traditional service design asks: what do users need, and how should the service deliver it? That question assumes the service is delivered by humans, with systems in support. The design challenge is experience quality and efficiency.

Agentic transformation asks a different question: **what must the service guarantee, and what must remain human to guarantee it?**

The service is delivered by agents. Humans occupy authority positions. The design challenge is outcome assurance, authority allocation, and information architecture — with experience design as a downstream concern.

This distinction matters in practice: standard service design tools applied to agentic transformation produce sophisticated retrofits, not genuine transformation. Journey maps inherited from the as-is constrain the to-be. Actor definitions assume current roles persist. Scenarios are optimised within the existing process structure rather than questioning it.

---

## When to use this methodology

Use this when the engagement is **reengineer**, not retrofit. The decision between retrofit and reengineer must be made before this methodology applies — see [agentic-transformation.md](agentic-transformation.md) Phase 1.

Reengineer signals: the current process exists primarily because humans had to be in the loop at every judgment point. Agents can handle that judgment, so the whole structure can change.

Do not apply this methodology to incremental improvement of a well-designed process. Standard service design tools are appropriate there.

---

## Where standard tools fail

| Tool | Problem for agentic transformation |
|------|-----------------------------------|
| User needs statements | Single-party and solution-adjacent — assumes current service exists and describes what it should do. Doesn't capture organisational mandate. |
| Actor / role definition | Assumes current actors persist — agents can eliminate roles. Defining actors before design forecloses the question. |
| Journey mapping | Assumes human pacing and sequential touchpoints — agents act proactively, in parallel, continuously. |
| HMW questions | Solution-agnostic — useful for human-delivered services but too open when you've committed to agents. Doesn't force the question of what agentic capability enables. |
| Scenarios as design input | Inherit process structure even when stripped of current tools — the scenario boundaries come from the as-is stages, not from first principles. |
| Process mapping | Describes steps. For agentic transformation the question behind steps is: what information needs to exist, when, and where? |

---

## The methodology — nine steps in sequence

### Step 1: Service outcome definition

**Replaces:** user needs statements

Define what the service must guarantee for all parties — not what a user wants from the current service. This must include the organisational mandate alongside the user outcome (the "dual mandate").

Write a single outcome statement. Test it: if you removed all reference to current process, current systems, and current roles, does the statement still hold? If not, it's still anchored to the as-is.

**Format:** *"[What the service guarantees] — [for whom] — [including organisational conditions that must hold]."*

**Common failure:** writing a user-only outcome statement that designs out legitimate governance. The organisational mandate is not bureaucratic overhead — it's a valid service function. The design challenge is to serve both simultaneously, not to choose between them.

---

### Step 2: Authority boundary mapping

**Replaces:** actor and role definition

Identify what genuinely requires human authority — legally, financially, or for governance — regardless of what technology is available. Everything outside this boundary is agent territory.

For each potential human touchpoint, ask: is this an authority requirement, or is this just work that humans currently do? Most current human steps are the latter.

**Categories of genuine authority:**
- Financial authority — committing spend from a budget
- Legal accountability — signing contracts, accepting liability
- Governance requirements — approval thresholds set by policy or regulation
- Banking / fraud controls — mandated by financial institutions
- Uncertainty escalation — where the agent's confidence is below the threshold for autonomous action

**Common failure:** including steps that feel important but have no actual authority requirement. These inflate the human touchpoint count and reduce the transformation's impact. If you can't state *why* it must be human, it probably doesn't need to be.

---

### Step 3: Information architecture

**Replaces:** process mapping

Procurement, finance, and most organisational services are fundamentally information problems. The question behind every process step is: what information needs to exist, when, and where?

Map the information the service needs — not the steps it takes. For each information type:
- What is it?
- What does it enable?
- Where does it currently live?
- What's the gap (fragmented, inaccessible, doesn't exist)?

The gaps define what the agent can and can't do, and what needs to be built, integrated, or created.

**Common failure:** listing current systems as information sources without interrogating quality. Stale master data, inaccessible systems, and information that only exists in people's heads are the most common blockers for agent design. Identifying these in Step 3 prevents them from becoming week-two surprises.

---

### Step 4: Capability framing

**Replaces:** nothing — this step has no traditional equivalent

Agentic systems have capabilities that humans structurally cannot replicate. Without making these explicit, design defaults to automating current human steps rather than reimagining the service.

Core agentic capabilities to reason from:
- Monitor continuously across all channels without fatigue or distraction
- Operate without time boundaries — work doesn't wait for business hours or the next working day
- Act proactively before being triggered — anticipate rather than respond
- Apply policy instantly and consistently at any volume
- Match and correlate information across systems simultaneously
- Communicate in natural language to multiple parties at once
- Never forget a follow-up or miss a deadline
- Log every action automatically — complete audit trail by default

For each capability: what does this make possible that wasn't possible before? What current failure mode does it eliminate?

**Warning:** capability framing can pull the design in the wrong direction if applied before Step 1. Design around the outcome, not around what agents can do. This step enriches the design; it shouldn't drive it.

---

### Step 5: Minimum human design

**Replaces:** journey mapping (full flow)

Work backward from the outcome. What is the minimum number of human decisions required to guarantee it? Design each human touchpoint around that question.

For each authority point identified in Step 2, design:
- What information does the human need to make a good decision? (The agent assembles this — not the human's job to find it.)
- What is the action? (One action — approve, reject, query. Not a workflow.)
- What is the record? (Decision, context, timestamp — logged automatically.)

**Principle:** humans are always confirmers or authorisers, never discoverers or assemblers. If a human touchpoint requires the person to hunt for information before they can decide, the design has failed — that information assembly is agent work.

---

### Step 6: Agent behaviour design

**Replaces:** scenarios and use cases as design inputs

For each agent action, specify:

| Element | Question |
|---------|---------|
| Trigger | What causes the agent to act? |
| Context | What information does it need? |
| Action | What does it do? |
| Output | What does it produce or update? |
| Uncertainty threshold | At what confidence level does it escalate rather than act? |
| Failure path | What happens if it gets it wrong? |

This feeds directly into the decision model (DMN) and agent system prompts. Without it, agent behaviour is designed during build — which means it's not designed, it's guessed.

---

### Step 7: Experience design

**Replaces:** journey mapping, scoped to human touchpoints only

Still required — but scoped to the authority points, not the full flow. The design questions are:
- What does the confirmation interface look like?
- What does status visibility look like for each party (without requiring them to navigate a system)?
- How does trust get established — how does a human know the agent did the right thing?
- What does the escalation experience feel like?

The service blueprint remains the right artefact — adapted with an agent layer in the backstage. Frontstage: the minimal human experience. Backstage: agent actions, monitoring, matching, communication. Supporting systems: whatever the workflow actually requires.

---

### Step 8: Failure mode design

**Replaces:** nothing — this step has no traditional equivalent

Agents fail in ways humans don't: overconfidence, misidentification of context, failure to escalate at the right threshold, behaviour drift when the underlying model updates.

For every agent action in Step 6, design:
- What happens when the agent is wrong?
- What happens when it's uncertain?
- What happens when it encounters something outside its training?
- Who is accountable when an agent error causes harm?

Standard service design methods assume actors perform the service. This assumption doesn't hold for agents. Skipping this step is the most common cause of production failures in agentic systems.

Sources: FMEA (engineering, 1940s); Parasuraman and Riley, *Humans and Automation* (1997) — automation bias; Amershi et al., *Guidelines for Human-AI Interaction* (Microsoft Research / CHI 2019).

---

### Step 9: Scenario validation

**Replaces:** scenarios as design inputs → scenarios as pressure tests

Key failure cases from the as-is research run through the completed to-be design. Not to generate ideas — to find gaps. For each scenario: does the design handle it? If not, what changes?

This step deliberately comes last. Running scenarios early anchors the design to the current process structure — even stripped scenarios inherit their boundaries from the as-is stages.

---

## Comparison with traditional service design

| Traditional service design | Guarantee design (agentic transformation) |
|---------------------------|------------------------------------------|
| User needs statements | Service outcome statement (dual mandate) |
| Actor / role definition | Authority boundary mapping |
| Process mapping | Information architecture |
| — | Capability framing |
| Journey mapping (full flow) | Minimum human design |
| Scenarios / use cases as inputs | Agent behaviour design |
| Service blueprint | Adapted blueprint + agent layer |
| — | Failure mode design |
| Scenarios as validation | Scenarios as validation |

---

## Source grounding

**Well-grounded in established sources:**
- Service outcome framing: Downe, *Good Services* (2020) — services defined by what they enable, not the process that delivers them
- JTBD as primary frame: Christensen et al., *Competing Against Luck* (2016); Ulwick, *Jobs to be Done* (2016) — jobs are stable even when solutions change
- Multi-actor design, synthesis before ideation, service blueprint: Stickdorn et al., *This is Service Design Doing* (2018)
- Failure mode design: FMEA; Parasuraman & Riley (1997); Amershi et al. (CHI 2019)
- Authority / segregation of duties: ISA 315, COSO framework (audit and governance standards)

**Borrowed from adjacent fields and applied here:**
- Information architecture as a replacement for process mapping: Morville and Rosenfeld, *Information Architecture* (2015) — framework exists; this application is a synthesis
- Human-in-the-loop authority design: Russell, *Human Compatible* (2019) — principle backed; step-level design is synthesised

**Synthesised — no canonical source:**
- Capability framing as a named design step
- The overall "guarantee design" framing and sequencing
- The principle that scenarios should be the last step, not the first

The methodology as a whole is a working hypothesis. It has not been tested, published, or peer-reviewed. Treat as a practitioner synthesis to be refined through engagement.

---

## Pitfalls

**Authority mapping too binary.** What must be human can shift with regulation, culture, and trust. The map produced in Step 2 is a starting hypothesis, not a permanent fixture.

**Capability framing leads to capability-led design.** Designing around what agents can do rather than what the service needs to guarantee. Step 4 must be constrained by the outcome from Step 1 or it pulls the design off-course.

**Information architecture undersells the social dimension.** Organisations are social systems as well as information systems. Power dynamics, trust relationships, and informal processes determine whether a technically correct service actually works. The information map is necessary but not sufficient.

**Outcome focus can overlook the people who deliver the service.** A service that operates correctly but makes the experience of humans in authority positions surveillance-like or dehumanising is not a good service. Experience design (Step 7) must account for the internal experience, not just the submitter's.

**Latency as a feature.** Approval friction sometimes does useful work — discouraging low-value requests, creating a cooling-off period. Removing it may remove something legitimate. Ask explicitly: is any current delay intentional?
