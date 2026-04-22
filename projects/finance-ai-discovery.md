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

## Technical architecture (future consideration)

A Jira MCP server (read-only) in `.claude/settings.json` would let an agent read procurement tickets, query via JQL, identify missing fields, and draft comments — without a full integration. Confirm whether the Jira instance is cloud or data centre before choosing an MCP option.

## Follow-up session

**Participants:** Jira associate, new starter associate, mid-level finance, head of finance

**Goals:**
1. Get a clean accurate happy path with key conditional branches named
2. Identify the one workflow moment that's most painful and most believable as an AI intervention
3. Surface constraints (data access, approval, trust) that would block or shape the build

## What we've learned

- Finance team may not have chosen to be involved — treat as imposed change throughout
- The prototype needs to surface pain the team recognises as real, not AI looking for a problem
- One scenario done well is more persuasive than a tour of possibilities

## Open questions

- Is Jira instance cloud or data centre?
- Who owns keeping the finance team engaged in week 2?

---

## Decision log

| Date | Decision | Reasoning |
|------|----------|-----------|
| Pre-workshop | Prototype scope: designer + dev, 2 weeks after workshop | Set by exec, not negotiable |
| 2026-04-22 | Core opportunity: Jira procurement workflows | Landed in workshop — stripped back from broader exploration |
| 2026-04-22 | Prototype fidelity: Wizard of Oz | Sponsor framing ("PoC but don't call it that") + imposed change dynamic means needs to feel real without integration risk |
| 2026-04-22 | Follow-up session: one 90-min session, all 4 finance team members together | Time constraints ruled out separate sessions |
