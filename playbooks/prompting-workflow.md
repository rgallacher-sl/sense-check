---
type: personal
---

# Prompting Workflow

A practical workflow for writing better prompts — designed for building the habit before the techniques become automatic.

---

## Before you send: three questions

Answer these explicitly in every prompt:

1. **What is the task?** — stated first, one sentence
2. **Who is the output for, or what will it be used for?**
3. **What format and length do you want?**

Template:

```
[Task]. For [audience]. Output: [format].
```

That covers the most common reasons prompts produce mediocre output.

---

## When output is wrong: diagnose before rewriting

Identify which dimension is off, then add one targeted constraint. Don't rewrite the whole prompt.

| Output problem | Fix |
|----------------|-----|
| Wrong depth or level | Specify the audience more precisely |
| Wrong format | Describe the format explicitly |
| Shallow reasoning | Add "think through this step by step before answering" |
| Wrong tone | Give a one-sentence example of the target tone |
| Too broad | Add what you don't want |

---

## When stuck: meta-prompt

Paste your prompt and ask:

> "What's ambiguous, what information would help you give a better answer, and what format would work best for this task?"

Use this to learn what the model keeps flagging about your prompts — over time you'll internalise those patterns and need it less.

---

## Should the agent ask questions first, or should you iterate?

**Iterate through drafts when:**
- The task is creative, exploratory, or you don't fully know what you want yet
- Each iteration is cheap and quick
- You need to see options to make a decision
- The output might change what you actually want

**Ask clarifying questions first when:**
- The task is expensive or long-running (wrong direction wastes significant time)
- The action is irreversible — sending emails, deploying, deleting data
- A genuine ambiguity would send the agent completely wrong, not just suboptimally

**The heuristic:** if you can produce a cheap approximation quickly, do that first. Only ask questions when the first attempt would be expensive or irreversible.

---

## Task examples

**Clarifying questions first**

- Send this email to the client about the project delay
- Deploy the updated config to production
- Delete all the test records from the database
- Refactor this entire codebase to use a new pattern

**Iterate through drafts**

- Write me a pitch for this idea
- Help me structure this presentation
- Draft a strategy for entering this market
- Rewrite this paragraph to sound more confident
- Generate some names for this product

**Depends on cost**

- Build me a dashboard *(cheap if mockup, expensive if real code)*
- Write a case study *(short = iterate, long = clarify first)*
- Design the onboarding flow *(wireframe = iterate, full build = clarify)*

---

## Prompt engineering by task type

The techniques that matter shift depending on what you're asking for.

| Task type | What matters most |
|-----------|-------------------|
| Retrieval / factual | Specify domain and timeframe; ask for caveats; avoid open-ended framing |
| Reasoning / logic | Chain-of-thought is near-mandatory — "think step by step"; break multi-step problems into stages |
| Classification | Define categories explicitly; give examples of each; specify what to do when nothing fits |
| Creative writing | Constraints help — specify format, tone, audience, and what to avoid; leave room to fill in |
| Summarisation | Specify the audience and what they'll do with it; state the length target |
| Code generation | Specify language, framework, version, constraints; describe existing patterns if fitting into a codebase |
| Editing / rewriting | State what's off-limits; specify the transformation type; give a tone example rather than a description |
| Extraction / structured output | Define the schema first, then pass the material; specify how to handle missing values |

---

## What improves over time, what doesn't

**Becomes less necessary as models improve:** magic phrases, formatting tricks, specific incantations.

**Stays relevant regardless:** being specific about task, audience, and format — because that's just thinking clearly about what you want, not a model-specific workaround.
