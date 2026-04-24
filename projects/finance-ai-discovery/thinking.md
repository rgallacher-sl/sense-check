# Finance AI Discovery — Thinking

*Exploratory and not decided. Lens outputs, open hypotheses, questions not yet on the table.*

---

## Divergence lens — art of the possible

**The deterministic filter is the product, not scaffolding.** Encoding when AI should intervene is the hardest problem. Trigger logic that's too broad fires on every update, produces noise, and loses user trust fast. The filter deserves the same design rigour as the agents themselves.

**Flip the beneficiary.** The standard frame is reducing burden on finance. The higher-value frame is reducing burden on the submitter — learning costs (what's required?), compliance costs (re-entering information, chasing opaquely), psychological costs (feeling treated with suspicion). Once-only principle: pre-fill a new ticket from the last approved request from the same vendor.

**Proactive posture, not just reactive.** Webhooks are event-reactive. The higher-value posture monitors SLA dwell time and sends a nudge before the submitter has to chase. Burden transfer, not automation — and politically safer with an imposed-change team.

**Draft-then-approve, not automate.** The agent drafts; the human submits. Preserves accountability, removes cognitive load, and clears a much lower trust bar with a skeptical finance team. "The agent drafted this, I approved it" is safe. "The agent did this" is not.

**Confidence scoring as the interface.** Prediction + reasoning, not approve/reject/comment. "This ticket is likely to be returned — the business justification doesn't reference a project code." Advisor posture, not gatekeeper posture.

**Routing as rules-as-code.** Approval routing is currently in the finance lead's head. An agent with the org chart, thresholds, and delegation matrix makes implicit policy visible and auditable for the first time.

**Domain reframe — clinical triage.** Triage doesn't process patients — it sequences them. The agent's job is to get the right ticket in front of the right person at the right time with the right information pre-surfaced. "I need more information before I can assess this" is a first-class action, not an error state.

**Domain reframe — credit underwriting.** The decision memo pattern: before a human approver sees a case, the system prepares a brief — here's what we know, here's what meets policy, here's what needs your judgement. Bureau checks: the retriever agent pre-loads vendor history, similar approved requests, and policy context before the approver opens the ticket.

**The primary job is probably:** reduce burden on the submitter and prepare the human approver — not automate the decision. That's a different design brief than where most teams start.

---

## Unknown unknowns — questions not yet on the table

**Data classification — where does the ticket data go?**
Procurement requests contain supplier names, pricing, budget codes. When a ticket is passed to MAF/LLM, it leaves the internal network. Is there a data classification policy that governs this? Invisible in a PoC; surfaces as a blocker at security review — often after build is complete.

**Whose name does the agent comment under?**
If the agent posts a comment via Jira MCP, it appears as something — a service account, a named user, a bot. Appearing under a human's name is a misrepresentation. Appearing under a service account requires users to understand what it is. Shapes trust from day one; nobody asks until the first comment appears.

**What happens when the agent is wrong?**
The agent comments "this ticket is missing a project code" — but the code is in an attachment it didn't read. Who owns that error? Is there a correction mechanism? Does a wrong agent action create more work than no action? No feedback loop means trust degrades silently without anyone being able to diagnose why.

**The off-switch.**
If the agent starts misbehaving — wrong comments, wrong routing, spamming tickets — can it be killed quickly without disrupting normal Jira operation? Who can flip it, at what layer, and at what time of day? This question doesn't get asked until 11pm on a Tuesday.

**Jira MCP maturity.**
The official Atlassian MCP server exists — but what does it actually support? Can it read custom fields, attachments, linked issues? Can it write formatted comments? The exploratory thinking assumes capabilities worth verifying before designing around them.

**Field completion rate.**
The agent is designed around reading ticket data. What's the actual completion rate on the fields it needs? If submitters routinely leave the business justification field blank or use it for freeform notes, the agent is reading noise. An empirical question about current Jira behaviour, not a design question.

**Version drift.**
The agent is built against today's Jira project configuration — fields, statuses, workflow. When config changes (and it will), the agent silently starts behaving incorrectly. Who owns keeping the agent's assumptions in sync with Jira? An ongoing operational cost that's completely invisible in a two-week PoC.

**The Hawthorne effect.**
Finance staff who know certain fields trigger agent actions may fill them in differently — gaming the system rather than accurately — or deliberately leave fields blank on tickets they want to handle without agent involvement. The agent changes the behaviour it's trying to observe.

**The submitter's experience of being acted upon.**
All the design thinking so far is about what the agent does after a ticket is raised. What does the submitter experience? Do they get a notification when the agent comments? Do they understand what commented? Do they trust it or treat it as spam? The once-only pre-fill and proactive patterns only work if the submitter trusts and uses them.
