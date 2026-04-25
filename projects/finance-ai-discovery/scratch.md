# Scratch — Finance AI Discovery

*Disposable. Raw ideas, half-formed thoughts, method outputs not yet worth keeping. Delete freely.*

---

## SCAMPER — raw outputs

**S — Substitute**
Substitute Jira as the interface. Submitter sends a Teams message — "I need to procure X from Y for £Z because of project A." Agent parses it, creates the Jira ticket, asks clarifying questions in the thread. The form disappears. The conversation is the interface.

**C — Combine**
Combine the procurement ticket with the vendor record. Agent pulls vendor history, prior approvals, flagged issues, current contract status at point of submission and attaches it automatically. Approver never has to go look up the vendor — everything is already on the ticket.

**A — Adapt**
Adapt the peer review model from academic publishing. Before the ticket reaches finance, the agent routes it to a peer submitter — someone with a track record of approved requests — for a quick sense-check. Agent identifies the right peer, prompts them with two questions. Finance only sees tickets that have already passed a human sense-check.

**M — Modify / Magnify / Minimize**
- Magnify: agent becomes the first-line approver for tickets below a threshold. Finance only sees escalations. If the rules are codifiable, why is a human applying them?
- Minimize: strip the process to one question before submit — "What happens if this isn't approved?" Forces the business impact articulation finance actually needs. No agent reasoning required.
- Modify: make the process continuous, not event-driven. Agent monitors spend patterns and pre-generates draft procurement requests before the submitter knows they need them. "Your AWS contract renews in 6 weeks. Here's a draft."

**P — Put to other uses**
The approved ticket archive is a policy knowledge base. Instead of an agent intervening in submissions, build a searchable library — any submitter can query it before opening a ticket. "Has anyone procured from Salesforce before? What justification got approved?" Finance stops answering the same questions. The workflow doesn't change; the institutional knowledge becomes accessible.

**E — Eliminate**
Eliminate the submission form. Submitter has a conversation with the agent. Agent asks only what it needs in plain language, builds the Jira ticket in the background. Submitter never sees a form. The form exists for finance's benefit — the submitter shouldn't have to know what fields finance needs.

**R — Reverse**
Finance submits the request, not the submitter. Submitter produces a brief; finance decides whether to open a procurement request themselves. Finance becomes the author of the formal record — accountability is unambiguous. Finance stops being a gatekeeper and becomes a service. "Bring me your need, I'll handle the paperwork if it stacks up."
