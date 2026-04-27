# Finance AI Discovery — Thinking

*Exploratory and not decided. Lens outputs, open hypotheses, questions not yet on the table.*

---

## Leading design direction — process concierge / workflow reconciliation

*Emerged from finance team research. Not yet decided as prototype direction, but the strongest candidate after problem definition.*

The earlier framing ("confidence scoring / rejection prevention") assumed the problem was submission quality. Research shows it's workflow state fragility after submission. That changes the design brief.

**The agent as process concierge** — sits alongside the workflow and keeps Jira state aligned with reality as it changes. Not a one-time gate check, but an ongoing loop.

**Three capabilities this covers:**

1. **Ongoing classification** — Payment Type isn't a one-time irreversible choice. The agent monitors for signals that the classification was wrong (invoice appears, payment method changes) and recommends a controlled correction with a safe transition path.

2. **Workflow state reconciliation** — continuously checks: does current status still match current field values and real-world state? Flags mismatches (e.g. Being Handled by Admin/IT while Payment Type = Invoice) and drives resolution before humans have to notice manually.

3. **Ops burden collapse** — scanning for invoice attachments, chasing receipt confirmation on service POs, flagging recurring patterns — all manifestations of the same reconciliation loop, not separate features.

**How this maps to existing design ideas:** Subsumes #14 (Goods receipt), #7 (Invoice reconciliation), #15 (Chaser agent). Changes the framing of #2 (Pre-submission confidence) — less important if reconciliation handles post-submission drift. #8 (Policy compliance) is complementary.

**Open question for prototype selection:** Demonstrate reconciliation (reactive — fixes broken state) or prevention (proactive — stops bad state being created)? Prevention is more compelling in a demo. Reconciliation is more valuable in production. The right prototype moment may be one that shows both: agent detects a likely misclassification at submission and flags it, then catches the drift if it happens anyway.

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

---

## Problem framing — Why Ladder + invitational stems

*Source: Thinkertoys, problem-framing-techniques*

**Why Ladder — finding the right abstraction level**

Starting point: "automate Jira procurement workflows"
- Why? → Reduce friction in the submission process
- Why? → Give submitters confidence they've done it right before finance sees it
- Why? → Free up finance team attention for judgement calls rather than chasing incomplete submissions
- Why? → Make the approval process feel fair and legible to both sides

**Right level:** "Free up finance team attention for judgement calls" — broad enough to allow non-automation routes (proactive nudges, pre-fill, structured drafts), but constrained enough that "redesign the whole org chart" is out of scope.

**Invitational stems at the right abstraction level:**

- In what ways might we help submitters know their request is complete *before* it reaches finance?
- In what ways might we surface the right information for a finance approver at the moment they open a ticket?
- In what ways might we make the reason a ticket stalls visible to the submitter in real time?
- In what ways might we reduce the time finance spends asking questions they could have answered themselves?
- In what ways might we make approval decisions easier to explain and harder to dispute?

The fifth stem is underexplored. Auditability isn't just a compliance play — it's a trust play. If a finance lead can point to "the agent surfaced that this vendor had a prior unapproved request, which is why I escalated," they are more likely to trust and act on agent outputs.

---

## PMI — prototype direction: Wizard of Oz, single procurement moment

*Source: Thinkertoys, group-creative-facilitation*

**Plus**
- Generates genuine reactions without integration risk — Jira API uncertainty doesn't block the demo
- Design quality can carry what technical depth can't — a well-crafted interaction is more persuasive than a rough working system
- Reduces PoC connotations: something that *feels* finished signals intent, even if the backend is manual
- One moment done well is easier to validate (one success = proof of concept; one failure = one thing to fix)

**Minus**
- Wizard of Oz creates a fidelity gap that has to be explicitly managed — finance team may not realise how far the real build is from the demo, setting expectations the prototype can't honour
- If the "one moment" chosen is the wrong one, there's no recovery path in a two-week timeline — the choice is load-bearing
- No feedback loop on the agent's actual reasoning — the fake agent in the WoZ doesn't expose decision logic, so the demo can't validate the DMN/decision model
- Risks showcasing polish over substance — exec may be reassured when they shouldn't be

**Interesting**
- Could the WoZ session itself become a data collection exercise? The human-in-the-loop standing in for the agent is making real decisions — those decisions are the decision model. Run the WoZ, record every choice the human makes, and you've bootstrapped the rules the agent will eventually follow.
- The fidelity gap is a feature if named explicitly: "what you're seeing is what this would look like — here's what's real and here's what's manual." Transparency about the gap builds more credibility than concealing it.
- The most valuable output of the WoZ session may not be stakeholder buy-in — it may be the discovery that the chosen "one moment" isn't actually the highest-value moment once you simulate it with real people.

---

## Murder Board — top three candidate interactions

*Source: Thinkertoys, group-creative-facilitation*

The three strongest interactions from the divergence lens, stress-tested.

---

### Candidate 1: Draft-then-approve (agent drafts, human submits)

**Global integrity:** Sound. Preserves accountability at every step, lowers trust bar significantly. "I approved this" is politically safe in an imposed-change context.

**Local fracture:** Depends on the draft being *good enough to submit with minor edits* — not just a starting point. If the draft is half-formed, submitters will ignore it and type their own. The value threshold is higher than it looks.

**Positive forces:** Low trust bar; clear accountability model; submitter still owns the action; easy to explain to skeptics.

**Negative friction:** Draft quality is entirely dependent on what the agent can read — if ticket templates are inconsistently used, the draft will be inconsistent too. The submitter edits the draft; the agent never learns from the edit. Over time the agent and the best practice diverge invisibly.

**Single-point failure:** The assumption that submitters will use the draft. If they view it as friction rather than help ("I still have to read and check it"), adoption collapses and the whole interaction disappears. No adoption = no data = no learning loop.

**Verdict:** Viable but needs an adoption strategy. The interface must make using the draft *easier than ignoring it* — not just available.

---

### Candidate 2: Confidence scoring as the interface ("this ticket is likely to be returned")

**Global integrity:** High — advisor posture, not gatekeeper posture. Matches the political context (imposed change) well. Gives finance a reason to trust the agent without depending on it.

**Local fracture:** The score must be explainable, not just a number. "78% — missing project code" is actionable. "78%" alone is noise. The reasoning display is as important as the score.

**Positive forces:** Finance team can cross-check against their own judgement; builds trust incrementally; visible value even when wrong ("I disagreed, here's why" is a legitimate outcome); creates a shared language for what good looks like.

**Negative friction:** If the agent scores incorrectly and the finance team acts on it — approving a weak ticket or escalating a fine one — the damage to trust is immediate and hard to recover. First wrong answer matters disproportionately.

**Single-point failure:** The scoring model is only as good as the rules it's trained on. If those rules are tacit (in the finance lead's head) and haven't been made explicit in the DMN, the score will be confidently wrong on exactly the edge cases that matter most.

**Verdict:** The strongest long-term interface — but the failure mode is early. Prioritise the first interactions being *unambiguously correct*, even if it means narrowing the scope of what gets scored to the cases you're confident about. Build trust before expanding range.

---

### Candidate 3: Proactive SLA nudge (monitor dwell time, surface before submitter has to chase)

**Global integrity:** Sound framing — burden transfer rather than automation, politically safer than autonomous action.

**Local fracture:** The nudge has to arrive at the right time, right channel, right person. A nudge that arrives when the ticket is already being reviewed, or on a platform nobody checks, or addressed to someone who can't act on it, is pure noise.

**Positive forces:** Submitter gets the benefit (less chasing) without needing to trust the agent's judgement; finance gets early warning without being blamed; no approval authority needed; no Jira write access needed for the first version.

**Negative friction:** Requires knowing what "normal dwell time" looks like to define "late." If there's no historical data on SLAs, the nudge fires at arbitrary thresholds and immediately loses credibility. Building the data model before deploying the nudge is a prerequisite that isn't in the two-week plan.

**Single-point failure:** Notification fatigue. If the nudge fires on every stalled ticket, it becomes background noise inside a week. The trigger logic must be precise — rare enough to feel meaningful, reliable enough to act on.

**Verdict:** High-value in principle, but the data prerequisite (baseline SLA data) may not exist yet. If historical Jira data is available, this is week-3 territory. If it isn't, this is a month-3 feature. Confirm data availability before designing around it.

---

## False Faces — assumption reversal

*Source: Thinkertoys, linear-thinkertoys-decomposition*

List the assumptions embedded in the challenge, reverse each, ask what the reversal opens up.

| Assumption | Reversal | What it opens |
|------------|----------|---------------|
| The agent works on submitted tickets | The agent works *before* a ticket is submitted | A pre-submission assistant — checks the request against policy before it enters the Jira queue at all. Submitter gets real-time feedback as they fill in the form rather than a comment two days later. |
| The agent comments on tickets | The agent never comments publicly | A private briefing layer — the agent prepares a summary for the finance approver only, invisible to the submitter. No trust risk from public wrong answers; the agent operates backstage. |
| The agent processes procurement requests | The agent processes approvers, not requests | Surfaces to the finance lead: "You have three tickets open for >4 days. Here's what each is waiting on." Turns the agent into a queue manager, not a ticket analyst. |
| Finance is the user of the agent | The submitter is the primary user | Everything in the current design treats finance as the beneficiary. A submitter-first design would mean the agent's job is to give the submitter confidence before they hit submit — not to assist finance after they receive it. |
| The agent makes the workflow faster | The agent makes the workflow feel fairer | Speed is the obvious framing. Fairness is the unexplored one. Submitters who don't understand why their ticket was returned — or why it sat for 10 days — experience the process as arbitrary. An agent that explains decisions retroactively ("your ticket was held because the project code wasn't recognised — here's how to fix it") would be remembered even if it didn't change the speed. |
| The agent is always on | The agent only activates on specific trigger conditions | An agent that fires on every ticket update trains people to ignore it. An agent that only appears when something specific happens — a ticket stalls past SLA, a mandatory field is empty, a known rejection pattern matches — is treated as a signal, not noise. |
| The agent reads structured Jira fields | The agent reads the free-text justification field | Most of the compliance signal is in the prose, not the fields. Submitters write "needed for the project" in the business justification field. An agent that reads that and says "this justification doesn't reference a budget line or project code — approvals for similar amounts are typically returned without one" is doing real analysis, not field validation. |

---

## Tug-of-War — force field analysis

*Source: Thinkertoys, linear-thinkertoys-analysis*

**Current state:** AI agent proposed for procurement workflow. Finance team may not have chosen this.
**Desired state:** Agent is trusted, used, and makes the workflow measurably better for both finance and submitters.

### Forces pushing toward adoption (positive)

- Exec sponsorship — the initiative has organisational backing; resistance has a ceiling
- Two-week prototype reduces the ask to "watch a demo," not "change how you work"
- Wizard of Oz fidelity means early feedback is on the concept, not the bugs
- One-scenario focus makes it easy to evaluate
- Finance team pain is real — procurement requests are genuinely slow and messy
- Submitters also suffer — the agent can be framed as helping them, reducing finance's political exposure

### Forces resisting adoption (negative)

- Imposed change — finance team didn't ask for this; they may perform engagement without committing
- Trust gap — the agent will be wrong sometimes, and first wrong answer damages credibility disproportionately
- Accountability ambiguity — "who owns it when the agent is wrong?" is unanswered
- Visibility of failure — a public Jira comment from the agent that's incorrect is visible to everyone on the ticket
- Jira MCP maturity unknown — agent capabilities may be more limited than the design assumes
- Data quality — if ticket fields are inconsistently filled in, the agent reads noise and produces noise
- Version drift — Jira config changes will silently break agent assumptions with no owner

### Converting negative forces into sub-challenges

- "In what ways might we make the agent's first interactions unambiguously correct, even if that means narrowing scope to 2-3 very confident cases?"
- "In what ways might we give the finance team a visible off-switch that makes them feel in control from day one?"
- "In what ways might we make wrong agent actions low-stakes — private, revocable, or framed as suggestions rather than statements?"
- "In what ways might we frame the demo so that finance team members feel like evaluators rather than subjects?"

---

## Idea Box — morphological analysis

*Source: Thinkertoys, linear-thinkertoys-analysis*

Parameters of the agent design, with variations. Combine one from each column to generate candidate interactions.

| Trigger | Interaction model | Output channel | Primary beneficiary | Confidence handling |
|---------|------------------|----------------|--------------------|--------------------|
| Ticket created | Draft pre-fill | Jira comment (public) | Submitter | Always shows reasoning |
| Mandatory field empty | Confidence score + reason | Jira comment (internal/private) | Finance approver | Only fires above threshold |
| Ticket stalls past SLA | Decision memo (briefing for approver) | Email/Teams notification | Both equally | Shows uncertainty explicitly |
| Known rejection pattern matches | Queue summary for approver | Sidebar panel (non-Jira surface) | Finance lead (strategic) | Asks before acting |
| Ticket reopened / returned | Correction suggestion for submitter | Webhook → internal dashboard | Process owner | Human reviews before publishing |

**Forced combinations worth testing:**

- **Ticket stalls past SLA + Queue summary + Teams notification + Finance lead + Only fires above threshold** → "You have 4 tickets that have been open >5 days. Here's a prioritised list with the most likely blockers." Doesn't touch individual tickets; not visible to submitters; low failure risk.

- **Mandatory field empty + Confidence score + reason + Jira comment (internal) + Submitter + Always shows reasoning** → The agent comments internally (not visible to the submitter) flagging the gap *before* finance opens the ticket. Finance can choose to action it or ignore it. Backstage advisory; zero public failure risk.

- **Known rejection pattern matches + Draft correction suggestion + Jira comment (public) + Submitter + Human reviews before publishing** → Finance approver sees the agent's suggested comment before it goes live, approves or edits it. Agent drafts; human submits. Confidence scoring model isn't required; the approver's judgement is the confidence filter.

- **Ticket created + Draft pre-fill + Sidebar panel + Submitter + Asks before acting** → At ticket creation, the agent opens a side panel: "Based on your last 3 requests, here's a suggested draft." Submitter sees it before the ticket exists in the queue. Lowest political exposure of any model — entirely in the submitter's control, never visible to finance.

**Highest-signal combination for the prototype:** The third one (known rejection pattern + draft correction + human-reviewed comment) — it's the simplest trust model (human publishes, not agent), it demonstrates intelligence (pattern matching), and it has an obvious demo narrative.

---

## The Shadow — stakeholder persona dialogue

*Source: Thinkertoys, intuitive-thinkertoys*

Multi-stakeholder challenge where no single viewpoint is sufficient. Finance team wasn't consulted. Personify each voice and find the solution that satisfies all of them.

---

**The Skeptic** *(senior finance team member, 15 years in the role, protective of process)*

"I know how this works. You bring in a tool, it gets things wrong, and I'm the one who has to explain the decision to the budget holder. The AI doesn't understand that £47k for a cloud contract looks different depending on whether we're in Q3 or Q4. It doesn't have context — it has data. And when it's wrong, I'm accountable, not the tool."

*What the Skeptic needs:* Visible control. The ability to say "I reviewed this." The agent must operate under their authority, not alongside it. If the agent is wrong, the Skeptic needs to have been the one who caught it.

---

**The Submitter** *(mid-level manager, submits 3-4 requests per quarter, has had requests returned without explanation)*

"I filled in the form. I attached the quote. I referenced the project. It came back two weeks later with a comment about a budget line I didn't know I needed. Nobody told me. If the system knows what it wants, why doesn't it tell me before I submit?"

*What the Submitter needs:* Early signal. Not a retrospective comment — a pre-submission check. "This looks complete" or "you're missing X" before it goes into the queue. Submitter doesn't care about the agent; they care about not getting a return.

---

**The Head of Finance** *(sponsor-adjacent, politically exposed, wants this to succeed but doesn't want to own the failure)*

"If this works, it's a proof of concept for something we can actually scale. If it doesn't, I've spent two weeks and good will from the finance team on a toy. I need it to look credible without overpromising. And I need the finance team to feel like it was done with them, not to them."

*What the Head of Finance needs:* A narrative they can control. The agent as "assistant to the finance team" rather than "replacement for the finance team." A visible win that can be communicated upward without engineering caveats.

---

**The New Starter** *(six months in, still learning the process, not sure what a good submission looks like)*

"I don't know what the business justification field is supposed to contain. I copied the format from a colleague's old ticket. I don't know if that was right. I submitted two tickets that got returned and I still don't fully understand why."

*What the New Starter needs:* A teacher, not a gatekeeper. Something that explains the standard before they make the mistake, not after. The agent is most useful to this persona — and they'll generate the most genuine positive reaction in the prototype test.

---

**The synthesis — design that satisfies all four:**

- The agent operates *backstage* for high-stakes interactions (the Skeptic's control requirement)
- The agent surfaces *before submission* wherever possible (the Submitter's and New Starter's need for early signal)
- The agent's framing is "assistant to the finance team" — the team wields it, they don't compete with it (the Head of Finance's narrative need)
- The prototype test should include at least one New Starter participant — they'll respond most authentically and produce the demo moment that reads as genuine

**The design that satisfies all four:** A pre-submission checker that runs when a submitter fills in a ticket, with results visible only to the submitter. Finance sees cleaner tickets; the Skeptic isn't exposed; the Head of Finance has a compelling narrative; the New Starter gets a teacher. The agent never acts publicly without a human decision upstream.
