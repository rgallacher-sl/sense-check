# Finance AI Discovery — Design Ideas

*Tier list of automation and agentic design ideas. Ranked by value, feasibility, and political safety in an imposed-change context.*

---

## Walkthrough notes

| # | Idea | Status | Reason |
|---|------|--------|--------|
| 1 | Parallel research orchestration | Drop to B | Too complex for 2 weeks; also fires before JSM — wrong integration point |
| 2 | Pre-submission confidence signal | Candidate | Post-webhook version works within architecture; UX detail TBD |
| 3 | Vendor onboarding agent | Out | Wrong system — not a Jira workflow |
| 4 | Decision memo for approvers | Out | Wrong audience — approvers aren't key stakeholders; approval decisions aren't the pain |
| 5 | Three-quote gathering agent | Out | Needs external email integration; assumes pre-approved vendor list that may not exist |
| 6 | Contract expiry monitoring | Likely out | Contract dates probably not in Jira — needs separate data source |

---

| Tier | # | Idea | Score |
|------|---|------|-------|
| **B** | 1 | Parallel research orchestration | 95 → B | Too complex for 2 weeks; fires before JSM — wrong integration point |
| **S** | 2 | Pre-submission confidence signal | 89 | Candidate — post-webhook version works within architecture. Not agentic AI — LLM-powered validation, no tool use or autonomous action. Value is as a quality enabler: cleaner submissions improve reliability of downstream agentic work (idea 24). Frame in recommendations as process improvement with AI assist, separate category from agent work. |
| **~~Out~~** | 3 | ~~Vendor onboarding agent~~ | ~~85~~ | Wrong system — not a Jira workflow |
| **~~Out~~** | 4 | ~~Decision memo for approvers~~ | ~~82~~ | Wrong audience — approvers not key stakeholders; approval decisions aren't the pain |
| **~~Out~~** | 5 | ~~Three-quote gathering agent~~ | ~~79~~ | Needs external email integration; assumes pre-approved vendor list that may not exist |
| **~~Likely out~~** | 6 | ~~Contract expiry monitoring~~ | ~~77~~ | Contract dates probably not in Jira — needs separate data source |
| **A** | 7 | Invoice attachment monitor | 74 | Confirmed pain E from research. Frequency unknown but manual effort per instance is high. Low build complexity — webhook on attachment event, notify finance. Good quick win candidate for recommendations. |
| **A** | 8 | Policy compliance agent | 71 | |
| **B** | 9 | Conversational intake | 68 | |
| **B** | 10 | Delegation matrix self-healing | 65 | |
| **B** | 11 | Duplicate and reuse detection | 63 | |
| **B** | 12 | Structured rejection + resubmission guide | 61 | |
| **B** | 13 | Market rate benchmarking | 59 | |
| **B** | 14 | Goods receipt confirmation | 57 | |
| **B** | 15 | Chaser agent | 55 | |
| **B** | 16 | Recurring spend recognition | 53 | Confirmed pain F from research. Two sub-problems: (1) redundant SoW reviews — "signature required" ticked habitually on every submission for known/approved suppliers, triggering unnecessary Contract SoW Review each time; (2) PO splitting — recurring orders from same supplier split across multiple POs, likely to stay under approval thresholds, manual and repetitive. Agent opportunity: detect known supplier + signature required checkbox and flag before SoW gate fires ("this supplier has X approved POs without a contract review — is that correct?"). Separately, detect and flag split PO patterns from same supplier. Stronger candidate than originally scored. |
| **C** | 17 | Savings pattern identification | 49 | |
| **C** | 18 | Audit package assembly | 46 | |
| **C** | 19 | Budget and policy check at point of request | 45 | |
| **C** | 20 | Shadow procurement detection | 43 | |
| **C** | 21 | Conditional approval with tracking | 41 | |
| **C** | 22 | Proactive SLA nudge | 39 | |
| **C** | 23 | Spend pattern aggregation | 36 | |

---

**1 — Parallel research orchestration (95)**
When a ticket is raised, multiple agents fan out simultaneously — one checks vendor history, one checks policy compliance, one checks budget, one pulls comparable approvals. All results consolidate before a human opens the ticket. This is the multi-agent pattern that makes everything downstream faster and better.

**2 — Pre-submission confidence signal (89)**
Before the submitter hits submit, the agent scores the request and gives specific reasoning: *"Your business justification is thin — finance usually needs a project code and a cost comparison."* Reduces returns before they happen without touching approval authority.

**3 — Vendor onboarding agent (85)**
New vendor on a request triggers a multi-step background process: check if they're already in the system, pull Companies House data, verify payment terms, draft the supplier setup form pre-filled. Submitter raises a ticket; finance receives a vendor already half-onboarded.

**4 — Decision memo for approvers (82)**
Approver opens the ticket and sees a pre-prepared brief: what's being requested, vendor history, policy compliance status, comparable previous approvals, what needs their judgement. One decision instead of five lookups. This is the output that parallel research orchestration produces.

**5 — Three-quote gathering agent (79)**
Request over £5k triggers the agent to draft outreach to three pre-approved vendors in that category, track responses, and attach quotes to the ticket. Submitter doesn't have to manage the process — the agent runs it and reports back when complete.

**6 — Contract expiry monitoring (77)**
Agent watches renewal dates across existing vendor contracts. 60 days out, it raises a draft procurement request pre-filled from the previous year's approval, routed to the right budget holder. Nobody has to remember.

**7 — Invoice reconciliation (74)**
When an invoice arrives, agent matches it to the approved request, checks amount and vendor against what was approved, flags discrepancies before payment is released. Closes the loop the ticket system currently leaves open.

**8 — Policy compliance agent (71)**
Before the ticket reaches finance, the agent runs the checklist autonomously: checks spend category limits, verifies the approver in the routing matrix, flags if a framework agreement already covers this. Returns a compliance summary attached to the ticket — not advisory, it actually does the checks.

**9 — Conversational intake (68)**
Replace the Jira form with a chat interface. The agent asks the right questions and fills the ticket itself — the submitter never sees fields. Most transformative UX idea on the list but asks for the biggest behaviour change and has the highest build complexity.

**10 — Delegation matrix self-healing (65)**
Approver is on leave. Agent detects the out-of-office, identifies the correct delegate from the matrix, reroutes open tickets, notifies both parties. Nobody has to manually reassign a queue.

**11 — Duplicate and reuse detection (63)**
Before the ticket is processed, agent checks whether the same or similar item was purchased in the last 12 months, whether an existing contract covers it, or whether another team already has the licence. *"Team A bought this software in January — you may be able to add a seat."*

**12 — Structured rejection + resubmission guide (61)**
Instead of a vague "needs more information" comment, the agent produces a specific fix list: *"Missing: project code, cost comparison, supplier justification."* Reduces the back-and-forth cycle from days to hours.

**13 — Market rate benchmarking (59)**
Agent searches comparable contracts and previous internal approvals to produce a price assessment before finance looks at the ticket. *"Similar licences approved at £8–12k — this quote is £18k."* Gives finance immediate negotiating context.

**14 — Goods receipt confirmation (57)**
Post-approval, agent chases the submitter to confirm delivery before payment is triggered. Simple but closes a real gap — finance currently has no visibility of whether the thing was actually received.

**15 — Chaser agent (55)**
Finance hasn't acted on a ticket in X days. Agent sends a structured chase, logs it, escalates to the next person in the delegation matrix if no response in 24 hours. Runs without anyone having to remember to follow up.

**16 — Recurring purchase automation (53)**
Recognised patterns — same vendor, same amount, quarterly cadence — get flagged: *"This looks like your Q2 AWS renewal. Want me to draft the request?"* Agent pre-populates, submitter approves, ticket raised. One click instead of a form.

**17 — Savings pattern identification (49)**
Cross-ticket analysis: same item purchased at different prices by different teams, or fragmented spend with a single vendor that would qualify for volume discount. Agent surfaces consolidation opportunities to finance — but low frequency and long feedback loop.

**18 — Audit package assembly (46)**
Internal audit needs to examine a procurement decision. Agent assembles the complete chain on demand: original request, agent actions, approver decisions, policy references, outcome. Currently a manual archaeology job, but too infrequent to justify prototype space.

**19 — Budget and policy check at point of request (45)**
Surface constraints at the moment they're relevant: *"Your cost centre has £2.3k remaining"* or *"Requests over £5k require three quotes."* Useful but depends on budget data being accessible, and feels like table stakes against the richer agentic ideas above.

**20 — Shadow procurement detection (43)**
Agent monitors expense claims for purchases that should have gone through procurement — recurring software subscriptions, consultancy fees under the threshold. Real value but risks being perceived as surveillance by submitters. Politically harder than anything else on the list.

**21 — Conditional approval with tracking (41)**
Approve with conditions attached; agent checks back in 48 hours. Valuable in principle but touches the approval process itself, which is politically harder with an imposed-change team, and requires deeper integration than a Wizard of Oz build allows.

**22 — Proactive SLA nudge (39)**
Agent monitors dwell time and sends a nudge to the approver before the submitter has to chase. Low risk, genuinely useful — but incremental compared to the agentic ideas above it.

**23 — Spend pattern aggregation (36)**
Agent notices multiple people requesting from the same vendor and flags a framework agreement opportunity. Strategic value but low-frequency trigger, requires cross-ticket data aggregation, and doesn't land as a demo moment.

---

## New candidates — post-diverge session (2026-04-27)

**24 — Submission triage / independent classification (unscored)**
Treat Payment Type (and other high-consequence fields) as a hypothesis rather than a fact. The agent independently infers the correct classification from observable evidence — supplier name, description, amount, historical similar tickets — and either confirms or silently corrects the submitter's input before any routing fires. The submitter's answer becomes one signal, not the source of truth. Framing: A&E triage — the nurse classifies from symptoms, not self-diagnosis.

Top fields to target in order of downstream impact: Payment Type (routing), signature required checkbox (SoW gate), amount/value (approval threshold gates), business justification (return risk), goods vs services (Awaiting Delivery trap).

First version needs read access only — agent flags disagreements for finance to action rather than self-correcting. Write access (silent correction) is a later trust unlock.

**Status:** Strong candidate. Solves pain A/B at root. Technically feasible with Jira field reads + historical JQL search. Reliability TBD — needs empirical check on whether ticket content is rich enough to infer classification confidently.

**Open design questions:**
- Trigger timing: agent can't infer on `issue_created` for the same reason automation can't route — fields aren't populated yet. Blocked on same tech question as idea 25 (extensio post-write event). Resolving 25 unblocks 24.
- Silent vs visible: silent correction = agent corrects in background, submitter sees nothing, clean experience but no feedback loop and submitter can't push back. Visible nudge = agent messages submitter "we've updated your payment type to Invoice — does that look right?" before routing fires, slower but testable and creates a learning loop. Nudge is better for prototype (visible, testable); silent is better for production (zero friction).
- Trust model: silent correction assumes we trust the agent over the submitter. Visible nudge defers to submitter as final authority. Answer depends on reliability data not yet available.
- Scope fit: keeps submitters from needing to understand payment types without requiring form redesign — agent absorbs the complexity on their behalf.

**25 — Routing trigger timing fix (unscored, no AI required)**
Move the Jira automation routing trigger from `issue_created` to after dynamic form fields are populated — solving pain A (misrouting) as a config change, not an AI problem.

**Technical context (confirmed 2026-04-27):** Portal form is powered by a dynamic forms add-on ("Extension for Jira Service Management" — vendor TBC). Sequence: submitter submits → JSM creates PO issue (`issue_created` fires) → dynamic forms add-on writes field values to the issue asynchronously → automation rules fire on `issue_created` before fields exist → routing on empty fields → wrong queue. Critically: misrouting also creates child issues in other teams' queues (e.g. admin queue gets a spurious issue), not just moves the ticket — harder to clean up.

Options for the fix:
- Timer delay (wait 30s before automation fires) — simple but fragile if add-on is slow
- Condition gate (only fire when Payment Type is non-empty) — more robust, depends on Jira automation conditional support
- "Form fully written" event from the add-on — cleanest, unknown if extensio exposes this

**Blocked on:** Tech input needed — confirm exact product name and vendor for "Extension for JSM", whether it exposes a post-write event or webhook, and whether Jira automation can be conditioned on a field being non-empty as a fallback.

**Ryan's take:** Sounds like a sensible fix. Doesn't need to understand the tech detail yet — pending tech input to confirm feasibility.

**Status:** High potential as a zero-AI fix for pain A. Parked pending tech input.

**26 — Approver queue brief (unscored)**
Daily summary for the finance team: open tickets, how long each has been waiting, likely blocker on each. Acts on the queue rather than individual tickets — agent monitors dwell time and surfaces prioritisation recommendations before finance opens anything.

**Assumption to validate:** How does finance currently prioritise their queue? If there's no method beyond arrival order or feel, this could be genuinely useful with low build complexity. One question to the finance team confirms or kills it.

**Status:** Parked — validate prioritisation question before building.
