---
type: personal
---

A framework for deciding whether a workflow task calls for rules-based automation, an LLM classifier, or a genuine agentic system. Derived from procurement workflow analysis.

---

## The core distinction

**Volume problem → automation.** The task is hard because of quantity, not complexity. A script or scheduled job is the right tool.

**Judgment problem → AI.** The task is hard because a human has to weigh multiple signals, apply uncodified knowledge, or reason about an ambiguous case. This is where AI earns its place.

High frequency + high manual effort is necessary but not sufficient. Always ask: is this hard because of volume, or hard because of judgment?

---

## Decision table

| Task type | Right tool | Signal |
|-----------|-----------|--------|
| Structured inputs, deterministic logic | Rules-based automation | Can be expressed as an if/else tree |
| Structured inputs, policy-driven mapping | LLM classifier | Rules exist in a document; a human would consult it to make the call |
| Unstructured inputs, ambiguous matching, judgment required | Agent | A human weighs multiple signals; no single field gives the answer |

---

## When rules-based automation is sufficient

- Inputs are structured and complete
- Logic is deterministic and can be written as an if/else tree
- The happy path covers the majority of cases
- Edge cases are rare enough to handle manually

**Examples:** creating child issues from structured fields, sending notifications on status transitions, generating pre-payment sweep reports.

---

## When an LLM classifier is the right answer

- Inputs are structured but the mapping to output is complex or policy-driven
- Rules exist (e.g. in a policy document) but are expressed in natural language
- A human would consult a reference document to make the call

**Examples:** payment type validation against documented criteria, routing logic based on a policy document.

Note: this is not agentic. It is a rules engine with an LLM doing the matching. Confidence scores from a classifier are self-reported, not calibrated — treat them as qualitative signals until you have evaluation data.

---

## When a genuine agent is the right answer

Four factors, ideally all present:

1. **Unstructured input** — free text, PDFs, email, freeform fields
2. **Ambiguous matching or classification** — multiple signals must be weighed simultaneously; no single field gives the answer
3. **High frequency** — the judgment call happens repeatedly, not occasionally
4. **Human currently doing it manually with uncodified institutional knowledge** — the logic lives in someone's head, not in a document

The clearest signal: a human resolves this by reasoning, not by looking something up. If you can write the logic as an if/else tree, you do not need an agent.

---

## The happy path trap

Many tasks have a clean happy path (deterministic, structured, rule-following) and a messy minority (ambiguous, unstructured, judgment required). The happy path is automation. The minority may warrant an agent.

Before designing an agent, ask: what proportion of cases are actually ambiguous? If the minority case is 10% of volume, you may be building an agent for the edge, not the core. If it is 50%, the agent is the solution.

Do not design an agent around the happy path and retrofit it for the edge cases. The happy path is a script.

---

## Quick test

Ask: would a human doing this task need to **think**, or just **look something up**?

- Look something up → automation or classifier
- Think — weigh signals, handle a case the rules don't cover, make a judgment call → agent candidate

---

## What genuine agentic value looks like

- Multi-source retrieval and synthesis (not a single field read)
- Reasoning across unstructured documents (invoices, free-text justifications, email)
- Matching under ambiguity (no clean identifier, must infer from context)
- Adapting based on intermediate results
- Handling novel situations the rules do not cover

**Counter-examples that are not agentic:** creating N issues from structured fields, sending scheduled reports, validating field presence, matching on a unique identifier, classifying against a clean rule set.
