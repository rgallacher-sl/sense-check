# Finance AI Discovery

## Current focus — read this first

**We are building:** Independent classification agent (idea 24). Agent infers the correct Payment Type from ticket content before Jira routing fires. Submitter's answer is one signal, not the source of truth. Agent corrects or flags silently; Finance sees a comment with evidence. Genuinely agentic — reasoning under ambiguity across supplier name, description, amount, and historical tickets.

**Why this, not something else:** Payment Type drives an irreversible routing branch (wrong type → ticket lands in Admin queue, or closes prematurely, or bypasses normal approval). Root cause of pain A and B. Fits confirmed architecture. Strong demo moment. Recurring PO was considered but deprioritised — its core action is arithmetic, not agency.

**Two things to confirm before writing a line of code:**
1. Deviniti dynamic fields are accessible via standard Jira REST GET — submit a test ticket, wait 30s, GET the issue, inspect JSON.
2. Historical tickets have enough content richness for confident inference — find tickets where Payment Type was corrected and check what the description/supplier fields contained.

**Full technical flow:** [## Independent classification — technical flow](#independent-classification--technical-flow)
**UCD analysis:** [## Independent classification — UCD analysis](#independent-classification--ucd-analysis)
**Architecture decisions:** [## Technical architecture](#technical-architecture)
**Routing detail:** [## As-is flow — settled detail](#as-is-flow--settled-detail)

---

## Context

Internal project to examine finance workflows and identify where multi-agentic AI could be implemented. Secondary goal: if successful, productise the methodology for external clients.

Ryan is the delivery person — running the workshop, going into clients if this scales.

## What we know

- Workshop is based on a Google Design Sprint format — agenda set by exec, cannot be changed
- After the workshop, a designer and dev spend two weeks building a prototype
- The finance team may not have chosen to be involved — treat as imposed change
- This is a testbed for a new service offering, not just an internal improvement project

## Sponsor meeting — not yet happened

Questions to ask:
1. What does the finance team lead actually think about this?
2. What data can we actually access during the sprint?
3. Who else needs to be convinced, and what do they need to see?
4. What happens if the prototype doesn't work?
5. Which finance processes are we looking at — is that decided, or are we figuring that out in the workshop?

## Workshop — done

Core opportunity landed on: internal Jira workflows, particularly procurement requests.

**Jira structure:** Jira Service Management (JSM), project key `po` (Purchase Orders). Team works from a custom queue — URL: `/jira/servicedesk/projects/po/queues/custom/114`, breadcrumb: Spaces / Procurement / Queues. Requesters submit via the JSM customer portal; tickets land in queue 114 for procurement staff to review and action.

Issues with the workshop output:
- Happy path vs all possibilities not defined upfront — ended up stripping back to happy path mid-session
- Conditional branches in the flow weren't well represented by the linear sticky note layout
- The workflow map is muddled — not reliable as a foundation for design

## Sponsor framing

Sponsor described it as "really a proof of concept but didn't want to call it that due to connotations." Functionally a PoC; politically needs to look more credible than that word implies.

## Prototype direction

Wizard of Oz fidelity — feels real enough to generate genuine reactions without the integration risk of a full Jira build. Design quality carries what technical depth can't. Not a Figma-only mockup; not a real integration.

The prototype should demonstrate one well-chosen workflow moment done well, not a tour of possibilities.

## 2-week plan

**Week 1 — Understand + Design**
- Days 1–2: Workflow clarification session with finance team. Walk the happy path properly, name the conditional branches, land on one scenario to prototype. Designer should be in the session — hears it first-hand rather than second-hand briefing.
- Days 3–4: Designer produces reimagined flow with AI touchpoints at the key decision moment
- Day 5: Internal review, agree on what gets built, confirm Jira API situation

**Week 2 — Build + Validate**
- Days 1–2: Dev builds the prototype shell
- Day 3: First test with 1–2 finance team members, capture reactions
- Day 4: Refine based on what you heard
- Day 5: Final demo prep and delivery

## Pre-mortem — top 3 failure modes

1. Jira API access stays unconfirmed into week 2 — needs a decision by end of day 1
2. Wrong workflow moment chosen in week 1 — demo lands as "nice but not my problem"
3. Finance team availability collapses in week 2 — high-touch only works if they show up

## Technical architecture

**Read flow**
1. Jira webhooks (ticket created/updated, status change, comment added/updated, etc.)
2. Our API endpoint per webhook — deterministic check before any AI is invoked (correct project, correct state, etc.)
3. Microsoft Agent Framework (MAF) — either a group of agents working together toward a goal, or a single agent invoked with a goal specified in markdown
4. MAF agents can use tools to gather further context if needed

**Write flow**
- Tightly controlled actions (elevated permissions, exceptional workflow transitions) → Jira REST API directly
- General-purpose actions (e.g. commenting on a ticket) → official Jira MCP server

**Notes**
- Agent work is additive and runs outside Jira — Jira Service Management raises the ticket; the agent layer acts on it after
- Agents are not invoked before a ticket exists
- Jira instance assumed cloud — official Atlassian MCP server available

## Follow-up session

**Participants:** Jira associate, new starter associate, mid-level finance, head of finance

**Goals:**
1. Get a clean accurate happy path with key conditional branches named
2. Identify the one workflow moment that's most painful and most believable as an AI intervention
3. Surface constraints (data access, approval, trust) that would block or shape the build

## Artefact strategy

Three artefacts, three jobs — no single diagram carries everything:

- **Conditional flow (Excalidraw)** → as-is analysis. The branching complexity is the finding. Stripping it into a cleaner format loses what matters. Use in the follow-up session as a conversation prompt: walk it with the finance team, let them correct it, annotate pain points in real time.
- **Service blueprint** → to-be design. Once the intervention point is chosen, the blueprint shows how the redesigned experience works across lanes — agent behaviour backstage, what changes frontstage for the submitter. Design tool, not research tool. Week 1 days 3–4.
- **Decision model (DMN)** → agent behaviour. Makes decision logic explicit, testable, and buildable. Defines inputs, rules, and outcomes for each decision the agent handles. Without this, automation is unreliable. Standard format: Decision Model and Notation (DMN decision table).
- **System view** → feasibility and integration. Where data lives, what systems are involved (Jira, ERP), API capabilities. Determines what the agent can actually access at the moment of decision — which shapes what decisions it can make.

**Practical check:** for any step being automated, you should be able to answer: where is it shown (blueprint), what logic governs it (decision model), what system executes it (system view). If you can't answer all three, the automation will be partial or fragile.

**Agentic AI vs rules-based:** decision models define rules; agents handle ambiguity, incomplete information, and natural language. The additional dimension for agents is decision authority — what can the agent decide autonomously, where does it escalate to a human, and what's the confidence threshold before it asks rather than acts.

## As-is flow — settled detail

**Approval gates (confirmed with finance team):**
- **> £3,500** → Spend Control Approval required
- **Signature required checkbox ticked** → Contract SoW Review (independent of value)
- **> £10,000** → Group Approval required (or: contracts ≥ 12 months with termination penalty/notice; leases > £25k not in annual budget — per 2025 Cost Control Measures doc)

These are independent gates, not stacked thresholds. A £500 request with signature required goes through SoW review. A £5,000 request without it doesn't.

**Payment Type is the primary branch selector.** Drives the PO onto: Invoice path, Admin/IT card path, Self Pay, or Recurring. Once branched, the path is largely irreversible within the current Jira workflow.

**Payment Type routing branches (confirmed from "The Procurement Process" doc):**

Phase 1 — Approvers & Transition (create-time):
- Approver assignment is cost-centre-driven — the automation rule that fires is matched by cost centre, not Payment Type
- But the rule then branches on Payment Type for routing/hand-off outcomes:
  - **Company Credit Card** → transfers to Admin queue (creates Admin issue; parks in "Awaiting hand-off")
  - **Not credit card** → moves to Awaiting Approval, notifies approver
  - **Company Purchase on your Behalf (IDB)** → transitions to "Being Handled by Admin", creates Admin queue issue
  - **Self-pay to Reclaim via Expenses (IDB)** → closes immediately, no approval path
  - **Admin Credit Card** → transfers to "Being Handled by Admin", creates Admin queue issue
  - **IT/Marketing Credit Card** → NOT picked up by the same Admin automation — different path

Implication: wrong Payment Type can misroute to Admin, close prematurely, or bypass normal approval — even when the cost centre is correct. The two fields are independent, not interchangeable.

Phase 2 — Spend Control (post-approval):
- Payment Type is still referenced in Spend Control branching:
  - **< £1,000 and not credit card or IT purchase** → Needs Ordering
  - **Admin Credit Card** → Being Handled by Admin
  - **Term length ≥ 12 months** → remains in Spend Control pending manual action
- Payment Type must be stable by the time Spend Control runs — treat it as immutable after validation

Additional routing-critical fields (not just Payment Type):
- Amount thresholds (< £1,000; £1,000–£3,500; > £3,500) affecting Spend Control / assignment
- Term length ≥ 12 months (Spend Control hold)
- Contract/signature-needed checkbox (triggers Contract SoW review, legal assignment)
- IT purchase flag (dedicated IT Support path — creates IT Support issue)

**Known process ordering issue:** Contract SoW Review currently happens before Spend Control Approval in the flow. If Spend Control rejects the request, any SoW review work is wasted. Finance team are aware of this.

**Dynamic form timing problem:** The portal form is powered by a dynamic forms add-on ("Extension for Jira Service Management" by Deviniti, Platinum Atlassian Marketplace Partner — https://marketplace.atlassian.com/apps/1212161/extension-for-jira-service-management). When a request is submitted, JSM creates the PO issue (`issue_created` fires), then the add-on writes extra field values to the issue asynchronously. Automation rules (approver assignment, transitions, routing) fire on `issue_created` before those fields exist — routing on empty fields causes misrouting. Critically, misrouting also triggers child issue creation in other teams' queues (e.g. a spurious admin queue issue for an invoice PO), not just wrong-queue placement — harder to clean up than a simple reroute.

---

## Research findings — pain point categories

| Cat | Pain | Root cause |
|-----|------|------------|
| A | Misrouting / wrong queue (Invoice ends up as Admin/IT) | Dynamic form timing — automation fires before Payment Type is populated |
| B | Changing Payment Type mid-process breaks transitions | No safe re-routing path once branched |
| C | "Awaiting delivery" blocking service POs | Workflow doesn't distinguish goods vs services |
| D | Edits/amendments force close + reopen workaround | Field changes leave status and classification out of sync |
| E | Invoice attachments not detectable without opening each PO | No attachment-detection automation |
| F | Recurring / mini-PO admin burden | Manual repetition, no pattern detection |

A, B, D are a tight cluster — all caused by fragile early branching with no safe correction path. C is a gate design issue. E and F are independent ops burden that amplify A–D.

**Core root cause:** Early classification (Payment Type, goods vs services) drives an irreversible branch. Classification is unreliable — dynamic form timing means automation fires on incomplete data, and real-world ambiguity (e.g. Amazon purchases could be card, invoice, or account) means requesters guess. Reality changes after branching; the system can't adapt; humans do manual reconciliation.

**Unifying pattern:** Early inputs are incomplete → workflow hard-branches → reality changes → humans manually reconcile because the system can't adapt. This repeats across A, B, C, D, E.

---

## What we've learned

- Finance team may not have chosen to be involved — treat as imposed change throughout
- The prototype needs to surface pain the team recognises as real, not AI looking for a problem
- One scenario done well is more persuasive than a tour of possibilities
- The core problem is not submission quality — it's workflow state fragility after submission
- The agent opportunity is reconciliation and sensemaking, not just upfront advisory

## Course of action

**Immediate — before any build:**
1. Tech input on Extension for JSM — what events does it expose after writing field values? Unblocks routing trigger fix (idea 25) and independent classification (idea 24). Nothing proceeds confidently without this.
2. One question to finance team — how do you currently prioritise your queue? Confirms or kills approver queue brief.

**Primary goal — prototype:**
Independent classification (idea 24) — agent infers the correct Payment Type from ticket content (supplier name, description, amount, historical tickets) before routing fires. Submitter's answer is one signal, not the source of truth. Agent corrects or flags; Finance sees a comment with evidence. This is genuinely agentic — reasoning under ambiguity, not arithmetic.

Solves pain A and B at root. Fits the confirmed architecture (webhook → MAF → REST API + MCP). The comment is the demo moment. See full technical flow at ## Independent classification — technical flow.

**Two hard validation gates before build starts:**
1. Deviniti fields accessible via standard REST GET — submit a test ticket, wait 30s, GET the issue, inspect JSON. If fields aren't there, the approach is blocked.
2. Ticket content rich enough for confident inference — check historical tickets where Payment Type was corrected. If descriptions are consistently vague, agent confidence stays below threshold.

**Deprioritised:**
Recurring PO — core action (schedule derivation) is arithmetic, not genuine agent work. Wrong prototype for an agentic consultancy offering. Thinking captured at ## Recurring PO problem.

**Recommendations doc:**
Everything that doesn't make it into the prototype, plus the architecture pattern (build harness once, add use cases on top) as a key message — the PoC is the start of something, not a one-off.

---

## Recurring PO problem

**Confirmed mechanism:**
- Submitter raises a parent PO with Payment Type = Recurring (subscription or regular payment)
- Once approved, Finance manually configures the "Scheduled Reoccurring Payment" workflow in Jira — this is not automated
- Finance manually creates each child/mini PO as invoices become due, linking each back to the parent PO
- Suppliers continue to quote the original parent PO number on invoices
- The link between parent PO and the series of child POs is documented only implicitly — workflow transitions and comments, no structured schedule record

**What Finance must do manually per occurrence:**
1. Interpret the parent request description, time frame, and value
2. Translate that into a payment schedule (e.g. monthly × 12, quarterly × 4)
3. Configure the recurring workflow in Jira
4. Create and/or transition each child/mini PO as each invoice falls due

There is no system-enforced recurrence. It relies on Finance remembering and correctly executing the schedule.

**Assumed (to validate with finance team):**
- Error-prone: no structured schedule data (start date, frequency, number of periods, per-period amount) means Finance reinterprets from scratch each time
- Inconsistent: different Finance team members may set up similar arrangements differently
- Hard to change: if a recurring arrangement changes (new price, early termination, frequency change), Finance must manually adjust or cancel future mini POs with no central schedule to update
- Weak auditability: no explicit versioned record of how the schedule was derived from the original request
- Limited invoice integration: invoice validation (Awaiting Invoice → Invoice Received → Approved for Payment stages) does not yet close the loop against the recurring schedule

**Prototype target (deprioritised — see note):**
Demonstrate agent-assisted mini PO creation — agent reads the parent PO, infers the schedule, and either drafts or creates the series of child POs for Finance to approve before they are committed. Reduces manual interpretation and creation burden; Finance retains control.

**Why deprioritised:**
The three recurring fields (total length of contract, amount, how often it repeats) are structured inputs on the parent PO form. Schedule derivation is arithmetic — total length ÷ frequency = number of payments, amount ÷ payments = per-payment value, dates calculated from approval date. No inference required. The agent adds value around the edges (validation, edge cases, comment formatting, SoW flag) but the core action doesn't need an agent. For an agentic AI project this is the wrong scenario to prototype — it would demonstrate automation, not agency.

**Interaction model explored (captured for future use):**
- Confirm first: agent posts proposed schedule as comment, Finance replies "confirm", agent creates child POs. Lower risk, more friction.
- Create then notify: agent creates child POs on approval, posts summary comment after. Zero friction, higher trust required.
- Comment-based confirmation makes more sense when agent is inferring. For structured inputs and arithmetic output, "create then notify" is the stronger model.
- Child PO lifecycle after creation not fully mapped — they enter invoice stages (Awaiting Invoice → Invoice Received → Approved for Payment). Agent must create child POs in the correct initial workflow state with correct fields for downstream stages to work. This was unresolved.

**Recurring PO fields (confirmed from parent PO form):**
When Payment Type = Recurring is selected, the form reveals three additional fields:
- Total length of contract
- Amount — *unclear whether this is per payment or total contract value. Needs confirming — this determines whether the agent calculates per-payment amount or uses the field directly*
- How often it repeats

Project is agentic-focused — LLM/agent reasoning is used regardless of field structure.

**Agent flow (confirmed architecture):**
1. **Webhook** — parent PO transitions to "approved" status → Jira fires webhook to API endpoint
2. **Deterministic pre-check** — is Payment Type = Recurring? If not, ignore. No AI invoked until confirmed.
3. **MAF agent** — reads parent PO via Jira REST API (description, time frame, value, supplier, Payment Type)
4. **JQL search** — pulls historical tickets from same supplier to cross-reference amounts and patterns *(assumed — not discussed; parent PO may contain enough information without this step. To validate.)*
5. **LLM reasoning** — extracts schedule (start date, frequency, amount per period, number of periods)
6. **MCP comment** — posts proposed schedule as structured comment on parent PO via official Jira MCP server
7. **Finance reviews** — reads comment, replies "confirm" if correct
8. **Webhook/poll** — comment added event fires → agent reads the reply
9. **Child PO creation** — agent creates child POs via Jira REST API directly (controlled write action — REST not MCP for ticket creation)

**Key architectural notes:**
- Trigger is post-approval transition, not `issue_created` — Extension for JSM timing problem does not apply here
- Steps 2 and 9 reflect the core pattern: deterministic gate before AI runs; REST API for elevated write actions
- Step 8 (comment webhook reliability) is unconfirmed — fallback is polling if comment events don't fire fast enough
- Submitter-side bonus: agent can post a brief status comment to the parent PO once child POs are created, closing the opacity gap

---

## Independent classification — UCD analysis

**Two users, very different experiences**

The submitter fills in the portal form, picks a Payment Type they may not fully understand, and submits. They see a standard confirmation. The agent is invisible to them. Their experience is unchanged — which is the cleanest outcome.

Finance is where the entire UX lives. They open a ticket and instead of having to trust whatever the submitter entered, a comment is already there showing what the agent found and why.

**Three flows**

| Scenario | Submitter sees | Finance sees |
|---|---|---|
| Agent corrects (high confidence) | Nothing | Corrected field + comment with evidence |
| Agent flags (low confidence) | Nothing | Original field + comment flagging uncertainty |
| Agent agrees | Nothing | Original field + verification note (or nothing) |

**The comment is the product.** How it's written determines whether Finance trusts it or ignores it. Example formats:

- *High confidence correction:* "Payment Type updated from Admin/IT Card to Invoice. Evidence: supplier matches known invoice vendor, description mentions 30-day payment terms, amount exceeds typical card threshold."
- *Low confidence flag:* "Payment Type may need checking. Submitted: Admin/IT Card. Predicted: Invoice, but evidence is inconclusive. Please verify before processing."
- *Agreement:* "Payment Type verified: Invoice. No changes made."

**Approver vs routing — confirmed distinction (from "The Procurement Process" doc):**
- Which approver is assigned = cost-centre-driven. Correcting Payment Type doesn't change the approver.
- Whether the ticket goes to Admin, IT, closes early, or proceeds to normal approval = Payment Type-driven. Wrong Payment Type can misroute even with the correct cost centre.
- Implication: correcting Payment Type is necessary but not "cosmetic" — it has real routing consequences at both create-time and Spend Control. The validator must run before "Approvers & Transition" automation acts.

**Gating pattern is now strongly recommended** (not optional): adding a `PaymentTypeValidated` gate to routing rules prevents misrouting during the race condition window. Without the gate, the validator and routing rules can fire in parallel — routing may act on empty/wrong Payment Type before the agent corrects it.

**Key UX decisions outstanding**

1. **Always comment vs only on change** — always commenting builds trust and audit trail, Finance knows the agent ran. Only commenting on changes reduces noise but Finance can't see when the agent agreed. For prototype: always comment.
2. **Submitter visibility** — if the comment is visible to the submitter and their Payment Type was changed, they may be confused or alarmed (especially in an imposed-change context). Internal-only comment is cleaner. Needs a decision.
3. **Finance disagreement mechanism** — if Finance thinks the agent got it wrong, they manually correct the field. No formal feedback loop currently. Without one, the agent can't improve and Finance can't push back in a structured way.
4. **First impressions are high stakes** — Finance didn't choose this. If the first correction is accurate and clearly evidenced, trust goes up. If it's wrong or the comment is confusing, the team will dismiss it. Comment format and confidence calibration determine prototype outcome.

---

## Independent classification — technical flow

**Actors**
- Submitter (portal user)
- Jira Service Management (cloud)
- Extension for Jira Service Management — Deviniti add-on
- Jira "Approvers & Transition" automation rule
- Our webhook receiver (API endpoint we build)
- Microsoft Agent Framework (MAF)
- LLM (via MAF)
- Jira REST API (direct, for field writes)
- Official Atlassian Jira MCP server (for comments)

---

**Step 1 — Submitter submits the portal form**

Submitter fills in the JSM customer portal form. The Deviniti add-on shows/hides fields based on selections — Payment Type triggers conditional fields. Submitter picks a Payment Type (possibly incorrectly).

---

**Step 2 — JSM creates the issue**

JSM receives the form submission and creates a new issue in the `PO` project (e.g. `PO-1234`). Standard JSM fields are written. Deviniti dynamic field values are NOT yet written — they come in a separate async write. `issue_created` event fires at this moment.

---

**Step 3 — Two things happen simultaneously (the race)**

**3a — Deviniti writes dynamic field values**

Extension for Jira Service Management sends a PUT to `/rest/api/3/issue/PO-1234` with the dynamic form field values. Payment Type, supplier, amount, term length, signature required, etc. are stored as standard Jira custom fields (instance-specific IDs — e.g. `customfield_10042`). This write is async — typically seconds, not guaranteed.

**3b — Jira automation fires on `issue_created`**

"Approvers & Transition" rule fires. It tries to read Payment Type. If Deviniti hasn't finished writing, Payment Type is empty — routing fires on empty data. This is pain A. The existing automation already has a "Re-fetch issue data" step to mitigate this.

Our webhook and the routing automation are both racing against the Deviniti write.

---

**Step 4 — Jira fires webhook to our endpoint**

Jira POSTs to our registered webhook URL on `jira:issue_created`. Payload includes issue key, project key, and fields at the moment the webhook fired — which may not include Deviniti values yet. We cannot rely on the payload for field values.

---

**Step 5 — Deterministic pre-check (no AI yet)**

Our webhook receiver inspects the payload:
- Is the project key `PO`? If not → discard, return 200.
- Is the issue type a Purchase Order? If not → discard.
- Is the issue in a state we care about? If not → discard.

If all pass → proceed. LLM is never invoked on irrelevant events.

---

**Step 6 — Wait and re-fetch issue data**

We cannot trust the webhook payload for Deviniti fields. Options:
- **Fixed delay**: wait 10–30s, then GET. Simple, fragile.
- **Poll with backoff**: GET immediately, check if Payment Type is populated, retry at 5s intervals up to 60s timeout.
- **Deviniti post-write event**: subscribe to an event the add-on fires after writing fields. Cleanest — unknown if available.

For prototype: fixed delay (30s). Production: poll with backoff, alert on timeout.

```
GET /rest/api/3/issue/PO-1234?fields=customfield_10042,customfield_10043,summary,description,...
```

Returns: Payment Type (submitter's answer), supplier name, description text, amount, term length, signature required, IT purchase flag, cost centre.

---

**Step 7 — Build the classification context**

**Signals from the current ticket:** Payment Type (submitted), supplier name, description (free text — often contains "invoice", "card payment", "direct debit"), amount, term length, signature required, IT purchase flag.

**Historical signals via JQL:**
```
GET /rest/api/3/search?jql=project=PO+AND+cf[10043]~"Acme+Ltd"&fields=customfield_10042,status,resolution&maxResults=10
```
Pull last N tickets from same supplier — Payment Type used, whether corrected, outcome. Gives the agent a base rate: "this supplier has always been Invoice."

---

**Step 8 — MAF agent invocation**

Context handed to a MAF agent with goal in markdown. Agent prompt includes: current ticket field values, historical supplier data, list of valid Payment Types and their routing consequences, task definition.

Agent reasons across signals (natural language description + structured data + historical context) and returns structured output:
```json
{
  "predicted_payment_type": "Invoice",
  "submitted_payment_type": "Admin Credit Card",
  "confidence": 0.97,
  "evidence": [
    "Supplier 'Acme Ltd' has 8 prior tickets, all classified as Invoice",
    "Description mentions '30-day payment terms'",
    "Amount £4,200 exceeds typical card transaction threshold"
  ],
  "action": "correct"
}
```

---

**Step 9 — Confidence threshold decision (deterministic)**

- `confidence >= 0.95` → correct the field + post comment explaining change
- `0.70 <= confidence < 0.95` → do not change, post comment flagging uncertainty
- `confidence < 0.70` → do nothing (or low-confidence note — TBD)
- `predicted == submitted` → post agreement note (or nothing — TBD)

Thresholds are configurable. 0.95 is the starting point; needs calibration against real data.

---

**Step 10 — Field update via Jira REST API (if correcting)**

```
PUT /rest/api/3/issue/PO-1234
{ "fields": { "customfield_10042": { "value": "Invoice" } } }
```

Controlled write — REST API directly, not MCP. Requires service account with edit permission on `PO` project.

Risk: if routing automation already fired and transferred the ticket to Admin queue before this write, the field update doesn't undo the routing. This is the race condition. Prototype: accepted. Production: `PaymentTypeValidated` gate.

---

**Step 11 — Comment via Jira MCP**

Post structured comment via official Atlassian Jira MCP server. Comment is Finance's entire UX.

*High confidence correction:*
> Payment Type updated from Admin Credit Card → Invoice. Evidence: supplier Acme Ltd has 8 prior tickets all classified as Invoice; description references 30-day payment terms; amount £4,200 above typical card threshold. Confidence: 97%. If incorrect, update the Payment Type field manually.

*Low confidence flag:*
> Payment Type may need checking. Submitted: Admin Credit Card. Predicted: Invoice, but evidence is inconclusive. Please verify before processing.

*Agreement:*
> Payment Type verified: Invoice. No changes made.

Comment visibility: internal-only — not visible to submitter, avoids confusing them when their input was overridden. Requires confirming JSM comment visibility settings.

---

**Step 12 — Routing fires**

"Approvers & Transition" automation runs. Reads Payment Type and routes accordingly. In the ideal sequence our correction happened first — routing sees the corrected value. In the race condition, routing already acted on the original value.

---

**What we build**

| Component | What it is | Stack |
|---|---|---|
| Webhook receiver | HTTP endpoint, pre-check, orchestrates flow | Node/Python, hosted (TBD) |
| Re-fetch + wait logic | GET issue after delay or poll | Jira REST API |
| JQL search | Historical supplier lookup | Jira REST API |
| MAF agent | Classification reasoning | Microsoft Agent Framework + LLM |
| Field update | Payment Type correction | Jira REST API (direct) |
| Comment | Finance-facing UX | Official Jira MCP server |

**What we don't build for prototype**
- `PaymentTypeValidated` gate
- Feedback loop for Finance disagreements
- Confidence calibration against ground truth data
- Timeout alerting if Deviniti write takes too long

---

**The two things that could make this fail**

1. **Deviniti fields don't surface in the standard REST GET response.** If the add-on stores fields in a proprietary schema rather than standard custom fields, the GET won't return them. Practical test: submit a ticket on the live Jira instance, wait 30s, GET the issue, inspect the JSON. This is the single most important thing to validate before any build starts.

2. **Ticket content isn't rich enough to infer Payment Type reliably.** If descriptions are consistently vague, confidence stays below 0.95 on too many tickets and the agent degrades to flag-only mode. Needs ground truth check — are there historical tickets where Payment Type was corrected? That gives confidence calibration without building first.

---

## Open questions

- Who owns keeping the finance team engaged in week 2?
- What is the cost threshold for the second gate (Contract SoW / Group Approval) — £10k confirmed for Group Approval, SoW is checkbox-driven not value-driven
- What does the "N" path look like when Group Approval is not received? (flagged TBC in Excalidraw)

---

## Decision log

| Date | Decision | Reasoning |
|------|----------|-----------|
| Pre-workshop | Prototype scope: designer + dev, 2 weeks after workshop | Set by exec, not negotiable |
| 2026-04-22 | Core opportunity: Jira procurement workflows | Landed in workshop — stripped back from broader exploration |
| 2026-04-22 | Prototype fidelity: Wizard of Oz | Sponsor framing ("PoC but don't call it that") + imposed change dynamic means needs to feel real without integration risk |
| 2026-04-22 | Follow-up session: one 90-min session, all 4 finance team members together | Time constraints ruled out separate sessions |
| 2026-04-24 | Artefact split: conditional flow for as-is, service blueprint for to-be | Blueprint loses the conditional complexity that is the finding; conditional flow is too technical for to-be design communication |
| 2026-04-24 | Agent stack: Microsoft Agent Framework + official Jira MCP + Jira REST API | MAF for orchestration; MCP for general Jira actions; direct API for controlled/elevated actions |
| 2026-04-24 | Project structure: folder per project, concern-separated files | Single flat file becomes unwieldy as exploratory thinking grows — index.md for settled record, thinking.md for lens outputs and open ideas |
| 2026-04-28 | Prototype focus: recurring PO problem (primary), independent classification (stretch) | Time constraints — recurring PO is confirmed pain with contained scope; independent classification is highest long-term value but too complex for 2-week sprint |
| 2026-04-29 | Prototype pivot: independent classification becomes primary | Recurring PO core action is deterministic arithmetic, not genuine agent work. Independent classification requires real inference under ambiguity — better fit for an agentic AI consultancy offering. Recurring PO deprioritised but thinking captured. |
