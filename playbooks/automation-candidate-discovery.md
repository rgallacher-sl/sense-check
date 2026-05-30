---
type: general
---

# Automation Candidate Discovery

A framework for identifying which processes are worth targeting for agentic AI automation, with discovery questions to tease out each signal in an as-is walkthrough.

Use this before reaching for the decision table in [automation-vs-ai-opportunity.md](automation-vs-ai-opportunity.md). That playbook answers "which tool" — this one answers "which process."

---

## Quick scoring heuristic

When scanning a process list for the highest-value candidates, rank on four axes:

| Signal | Strong candidate | Weak candidate |
|--------|-----------------|----------------|
| **Volume** | High frequency or volume | Rare, one-off |
| **Agent fit** | Multi-system, context assembly, natural language | Single system, pure rule execution |
| **Risk** | Reversible, bounded exposure | Irreversible, high financial/regulatory stakes |
| **Readiness** | Data accessible, owner engaged, escalation path clear | Data locked, ownership unclear, no trust |

The best first target: **high volume, agent-fit, moderate risk, ready owner** — not the most complex or highest-stakes process.

---

## Dimensions

### 1. Volume and Frequency

High volume amortises fixed setup cost. Spikes often reveal where the process is most painful.

**Discovery questions:**
- How many times does this happen per day/week/month?
- Does it spike at certain times — end of month, quarter, financial year?
- Has volume grown over the last two years? What's driving that?
- Are there instances that don't get done because volume is too high?

---

### 2. Handling Time per Instance

High per-instance effort = high value per automation. Distinguish *doing* time from *finding* time — agents earn their place when effort is in gathering and assembling context, not just executing a step.

**Discovery questions:**
- How long does a single instance take end-to-end?
- What does that time consist of — gathering info, making decisions, filling things in, waiting?
- Where does time go when it takes longer than expected?
- How much is *active work* vs *waiting*?

---

### 3. Interrupt Cost and Flow Disruption

Agents are asynchronous. Tasks that repeatedly pull skilled people out of deep work carry a hidden cost far beyond handling time. Agents also have no off-hours — work queued on Friday completes by Monday rather than waiting for someone to open their laptop. Tasks currently bottlenecked on human availability (time-of-day, day-of-week) are strong candidates.

**Discovery questions:**
- How does this work get initiated — scheduled, ad-hoc, triggered by someone asking?
- Who does it land on, and what were they doing when it arrived?
- How often does someone get pulled into this mid-task on something else?
- What does it cost when this is delayed by a day because someone was busy?
- Does this work sit waiting overnight or over the weekend? What would change if it didn't?
- Are there tasks that only happen during business hours because that's when a human is available — not because the task requires it?

---

### 4. Multi-system Involvement

The primary agentic differentiator. RPA handles single-system automation. Agents earn their place when work requires crossing system boundaries — reading from one, deciding, writing to another, checking a third.

**Discovery questions:**
- Walk me through exactly what's open on your screen when you do this.
- Which systems do you touch, and in what order?
- Is any data copied manually between systems?
- What would break if one of those systems was unavailable?
- Are there systems that *should* be consulted but usually aren't because it's too much effort?

---

### 5. Context Assembly Before Action

If the person doing the task first needs to gather, read, and interpret information before they can act — that's exactly what an agent does. This is the clearest signal of agent-specific fit.

**Discovery questions:**
- Before you can do anything, what do you need to look up first?
- Are there cases where you have to go back and find out more before you can proceed?
- Is there information that *should* inform this but is hard to find, so it often gets skipped?
- How much of the task is *understanding the situation* vs *taking action*?

---

### 6. Rule-based vs Judgment-based

Pure rules suit RPA. Pure judgment suits humans. The agent sweet spot: tasks with mostly-consistent rules but variable inputs, where the rules can be described in plain language even if they can't be fully codified.

**Discovery questions:**
- Is there a written policy or process guide for this?
- Do different people do it differently? Why?
- When you get an unusual case, what do you do?
- Can you describe, in plain English, how you decide?
- Are there edge cases that always go to a specific person — why that person specifically?

---

### 7. Inconsistency Between Practitioners

Inconsistency signals tacit rather than explicit rules. It also signals quality risk that consistent automation would resolve.

**Discovery questions:**
- If ten different people did this, would they all produce the same result?
- Are there people whose output you'd trust more than others? What do they do differently?
- Are there disagreements about the "right" way to do this?
- Have you ever found a mistake that was only caught later? How did it happen?

---

### 8. Error Rate and Quality Issues

Systematic errors are often caused by cognitive load, repetition, or context loss — none of which affect agents.

**Discovery questions:**
- How often does something go wrong?
- What's the most common mistake?
- What happens downstream when it goes wrong?
- Are errors more likely at high-volume periods, end of day, or Monday morning?
- Is there a checklist? Is it always followed?

---

### 9. Handoff and Context Loss

Routinely missed. The opportunity isn't always in the work itself — it's in context that's lost when the task passes between people. Agents carry context end-to-end.

**Discovery questions:**
- How many different people or teams touch this before it's done?
- When it moves from one person to the next, what information goes with it?
- How often does someone need to ask "where is this up to?" or "who has this now?"
- Has anything been delayed or duplicated because context was lost at a handoff?
- How do you know when your part is done and someone else needs to act?

---

### 10. Waiting and Blocking Time

Agents can chase, monitor, and escalate autonomously. Processes bottlenecked on approvals or responses have compressible cycle time.

**Discovery questions:**
- What's the average elapsed time from start to finish?
- How much of that is active work vs waiting?
- Who are the common bottlenecks?
- What happens when an approval doesn't arrive — who chases?
- Has this ever missed a deadline because someone didn't respond?

---

### 11. Natural Language Input or Output

Unstructured inputs (emails, Slack, free-text forms) or narrative outputs strongly favour agents over traditional automation.

**Discovery questions:**
- How does this arrive — structured form, email, Slack message, something else?
- Is incoming information always in the same format?
- Is any part of the output something you'd describe as "writing"?
- Do you need to interpret or summarise anything before you can act?

---

### 12. Data Accessibility and Machine-readability

Agents can only act on what they can read. Paper, image-only PDFs, or systems with no API are hard blockers — and a common failure point discovered after commitment.

**Discovery questions:**
- Where does the data actually live — a system, or someone's inbox?
- Is any key information only available on paper or as a scanned document?
- Does any critical system have an API, or would we need to use the UI?
- Are there spreadsheets serving as the "source of truth" because the system of record is unreliable?

---

### 13. Reversibility and Risk of Action

Low-reversibility actions (send payment, delete a record, notify a client externally) require higher agent confidence and human-in-the-loop checkpoints. High-reversibility actions (draft a response, update a status, add a comment) can be automated at lower stakes.

**Discovery questions:**
- What's the worst thing that could happen if this was done incorrectly?
- Is there a way to undo it if something goes wrong?
- What approval exists today before the action is taken?
- Who is affected externally if this goes wrong?
- What's the financial exposure on a single error?

---

### 14. Confidence Threshold and Escalation Paths

Good agentic automation handles the bulk of cases confidently and escalates gracefully on the rest. Processes without a clear escalation path are harder to automate safely.

**Discovery questions:**
- What percentage of cases are "straightforward" vs genuinely unusual?
- For unusual cases, who decides how to handle them?
- Is there a natural point where someone could review an agent's proposed action before it's committed?
- Would it be acceptable for the agent to stop and ask rather than guess?

---

### 15. Knowledge Concentration Risk

When only one or two people know how to do a task, it signals tacit knowledge never codified — a fragile single point of failure. Agents externalise this knowledge.

**Discovery questions:**
- Who else could do this if the usual person was unavailable?
- Has this ever been delayed because the person who knows how was on leave?
- Is there documentation that would let a new person do this — has it ever been tested?
- How long would it take to onboard someone new?

---

### 16. Coordination Overhead as the Real Cost

Often the task itself is simple but coordination to get it done is expensive — scheduling, chasing, updating stakeholders. The automation opportunity is in the coordination layer, not the task.

**Discovery questions:**
- How many messages (emails, Slack, Teams) are generated per instance?
- How much time is spent updating people on where something is?
- Who needs to be kept informed, and how do they currently find out?
- How do you know when to chase someone?

---

### 17. Shadow Processes and Workarounds

Personal spreadsheets, informal Slack channels, and home-built scripts signal that the official process doesn't serve people. The workaround is often the real process — and the better automation target.

**Discovery questions:**
- Is there a "real" version of how this gets done vs the official version?
- Does anyone have a personal spreadsheet or tracker they rely on?
- Have you or a colleague ever built something yourself to make this easier?
- Is there a step everyone skips? Why?

---

### 18. Measurability of Success

Without a baseline metric, you can't tell if the agent is working or improving outcomes.

**Discovery questions:**
- How do you know when this has been done correctly?
- Is there a metric tracked today — time to complete, error rate, volume processed?
- Who reviews quality? How often?
- If the agent got something wrong 5% of the time, would you know?

---

### 19. Regulatory and Audit Requirements

Some processes require a traceable human decision by law or policy. Agents can support this with audit logs and decision explanations, but the requirement shapes the design significantly.

**Discovery questions:**
- Are there regulatory or compliance requirements that govern this?
- Does a human need to be the named decision-maker for any step?
- Is there an audit trail requirement — who did what, when, on what basis?
- Has this ever been reviewed in an audit?

---

### 20. Stakeholder Readiness and Trust

A technically strong candidate fails if the team won't trust the agent's output, or if there's no owner to maintain it.

**Discovery questions:**
- Who owns this process? Do they want it to change?
- Has anyone tried to automate this before? What happened?
- Would the team trust an agent to do this without reviewing every output?
- Is this a pain point people actively complain about, or something they've accepted?
- Who would need to sign off on the agent taking action?
