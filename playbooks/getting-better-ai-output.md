---
name: getting-better-ai-output
description: Patterns for getting non-generic, honest output from an AI session — what to fix when the model is anchored, applying frameworks silently, or missing the obvious.
tags: [ai, prompting, session-quality, second-diamond, evaluation]
type: personal
---

# Getting Better AI Output

## Source discipline — what to read before exploring

Agents should read **references and skills** before forming a view. They should not read **playbooks, examples, or session journals** — these are output artefacts that encode prior solutions and will anchor option generation before it starts.

If the task is a second diamond or open exploration: explicitly tell the agent not to read any prior artefacts on the topic. The framing from previous work is part of what's being questioned.

---

## Lens discipline — keep them manual

Automated lens triggers cause silent application — the agent uses a framework without declaring it. This makes the reasoning opaque and unchallengeable. All thinking lenses should be manually triggered. When you want a lens applied, name it explicitly.

If you suspect a lens was applied silently, ask: "what lenses did you use?" — this forces the agent to account for its reasoning.

---

## Breaking consensus anchoring

When options feel like variations of the same answer, use this prompt:

> "Let's say the obvious solutions are off the table. Generate 5 crazy ideas that feel like cheating — they seem wrong until you see the mechanism, then obvious in retrospect. One sentence each: what changes, and why it might actually work."

This breaks the consensus anchor by explicitly ruling it out. The mechanism clause forces specificity — the agent can't hide behind vague novelty.

---

## Blind evaluation

When you want honest ratings, do not let the agent rate its own options relative to each other. Present ideas one-by-one without scores and rate them yourself first, then compare with the agent's assessment.

A scored tier list produced by the agent reflects internal consistency, not absolute value. Blind ratings from you produce more honest signal.

---

## The integration design shortcut

Before generating any architecture options for an integration problem, ask: **"what tools already connect to each other?"** Licensed tools with official connectors are almost always the right answer — they satisfy compliance, require no custom build, and are maintainable. This question should come before any creative option generation, not after exhausting it.

---

## Domain reframe — specify the problem

The "adjacent field" question needs a specific target:

> "How would someone from an adjacent field approach [specific problem]?"

Left open, the agent answers for the most salient version of the problem rather than the specific one you need. Name the mechanism you're trying to unlock (portability, retrieval, behaviour transfer) not just the surface topic.

---

## Second diamond discipline

A proper second diamond suspends all prior framing — including your own previous work on the topic. If the problem has a prior playbook or draft architecture, it should be read only after the exploration, as a check on whether it survives the options analysis. Reading it before exploration anchors the option space in whatever solution it contains.

Signal to give the agent: "explore from scratch — do not read any prior documents on this topic until after you've generated options."
