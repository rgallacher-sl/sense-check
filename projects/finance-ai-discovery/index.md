# Finance AI Discovery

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
- **> £10,000** → Group Approval required

These are independent gates, not stacked thresholds. A £500 request with signature required goes through SoW review. A £5,000 request without it doesn't.

**Payment Type is the primary branch selector.** Drives the PO onto: Invoice path, Admin/IT card path, Self Pay, or Recurring. Once branched, the path is largely irreversible within the current Jira workflow.

**Known process ordering issue:** Contract SoW Review currently happens before Spend Control Approval in the flow. If Spend Control rejects the request, any SoW review work is wasted. Finance team are aware of this.

**Dynamic form timing problem:** The portal form is powered by a dynamic forms add-on ("Extension for Jira Service Management" — vendor TBC). When a request is submitted, JSM creates the PO issue (`issue_created` fires), then the add-on writes extra field values to the issue asynchronously. Automation rules (approver assignment, transitions, routing) fire on `issue_created` before those fields exist — routing on empty fields causes misrouting. Critically, misrouting also triggers child issue creation in other teams' queues (e.g. a spurious admin queue issue for an invoice PO), not just wrong-queue placement — harder to clean up than a simple reroute.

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
Independent classification (idea 24). Highest value, addresses core root cause, compelling demo moment: submitter fills in a vague form, agent correctly identifies classification, finance receives a correctly routed ticket without the submitter needing to understand payment types. Routing trigger fix (idea 25) likely needs to be in place first — both as a foundation and because it may resolve pain A as a config change before the agent layer is needed.

**Stretch goals (in priority order):**
1. Recurring spend recognition — confirmed pain, shows range, two distinct sub-problems (redundant SoW flag + PO split detection)
2. Invoice attachment monitor — quick win, low complexity, sits on same webhook harness as primary
3. SoW ordering flag — deterministic, very low build complexity once harness exists
4. Approver queue brief — only if finance team question confirms genuine pain

**Recommendations doc:**
Everything that doesn't make it into the prototype, plus the architecture pattern (build harness once, add use cases on top) as a key message — the PoC is the start of something, not a one-off.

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
