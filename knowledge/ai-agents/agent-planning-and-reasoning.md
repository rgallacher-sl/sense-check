---
name: agent-planning-and-reasoning
description: What planning strategies do agents use, how does plan-then-execute compare to ReAct, and what are the specific countermeasures for common agent failure modes?
type: reference
last_verified: 2026-05-31
---

# Agent Planning and Reasoning

## Planning strategies

| Strategy | How it works | Best for |
|----------|-------------|----------|
| Sequential | Linear list of steps executed in order | Simple, well-understood tasks with known sequence |
| Hierarchical | Goals → sub-goals → tasks → steps | Complex multi-phase work; enables delegation in multi-agent systems |
| Conditional | If/then branches in the plan | Tasks with uncertain outcomes (path depends on what is found) |
| Iterative | Plan a few steps, execute, re-plan | Tasks where later steps cannot be determined until earlier steps complete |

## Plan-then-execute vs ReAct

| Aspect | Plan-then-execute | ReAct |
|--------|-----------------|-------|
| When decisions are made | Mostly upfront | Step by step |
| Adaptability | Requires explicit re-planning when reality diverges | Naturally adaptive — each step informed by previous observation |
| Efficiency | Can parallelize independent steps once plan is laid out | Typically sequential |
| Transparency | Full plan visible upfront | Reasoning visible per step |
| Risk of wasted work | Higher if plan proves wrong | Lower — adapts before committing |
| Progress tracking | Clear — check plan against completed steps | Harder — no fixed milestone list |
| Best for | Well-structured tasks with known path | Exploratory tasks where path is unknown |

**Pragmatic hybrid (most production systems):** Create a rough 3–7 step plan upfront, then use ReAct-style reasoning within each step, and re-plan after major phases based on what was discovered.

## When to favour each approach

| Situation | Favour planning | Favour ReAct |
|-----------|---------------|-------------|
| Task is well-understood with clear phases | Yes | |
| Task is exploratory — unknown what you will find | | Yes |
| Multiple independent subtasks exist | Yes | |
| High uncertainty about intermediate results | | Yes |
| Need to communicate or track progress | Yes | |
| Speed matters more than thoroughness | | Yes |
| Failure is costly | Yes | |
| Task is fewer than 3 steps | | Yes |

## Failure mode prevention table

| Failure mode | Symptom | Specific countermeasure |
|-------------|---------|------------------------|
| Infinite loops | Same action repeated without progress | Set a maximum iteration count; track actions taken and detect repetition; force a different approach after N failures; include a "give up and ask the user" option |
| Plan drift | Agent wanders off the original goal following tangents | Include the original goal in every reasoning step; add periodic goal-alignment checks; set explicit scope boundaries in the plan |
| Over-planning | Excessive planning time for simple tasks | Estimate task complexity before planning; skip planning entirely for tasks with fewer than 3 steps; use planning time proportional to task complexity |
| Cascading failures | Wrong root cause reported because agent does not trace back through failures | Treat each step's output as input validation for the next; on failure, trace back to find the root cause rather than reporting the latest symptom; fail fast on critical dependencies |
| Context exhaustion | Agent loses coherence as plan history fills the context window | Summarize completed steps instead of keeping full details; store intermediate results externally and reference by ID; reserve a fixed token budget for current-step reasoning |

## The agentic problem-solving loop

Every planning agent operates through five phases:

1. **Get mission** — receive the task
2. **Scan scene** — gather context (available tools, known constraints, existing information)
3. **Think** — reason about what to do next (this is where planning happens)
4. **Act** — execute an action (tool call, content generation, decision)
5. **Observe** — examine the result; is the mission complete? If not, return to Think

## Re-planning triggers and responses

| Trigger | Response |
|---------|----------|
| Tool call fails | Local adjustment — try alternative parameters or different tool |
| New information changes assumptions | Step insertion — add new steps to handle the unexpected situation |
| Early steps more complex than expected | Plan revision — restructure remaining steps |
| Original goal is not achievable | Goal modification — propose a revised goal with explanation |

Re-plan locally first. Restructure only when a local fix is not possible. Flag goal modification explicitly to the user.

## Reasoning techniques

| Technique | Approach | Strength | Cost | Best for |
|-----------|----------|----------|------|----------|
| Chain-of-Thought | Step-by-step linear reasoning shown explicitly | Thoroughness, catches nuances | 1× (single pass) | Most multi-step reasoning tasks |
| Tree-of-Thoughts | Explore multiple possible reasoning paths; evaluate and select best | Finds best approach among alternatives | 3–5× (multiple branches) | Strategic decisions, architecture choices |
| Self-consistency | Solve the same problem multiple times via different paths; check agreement | Confidence calibration, catches errors | 3–5× (multiple passes) | High-stakes decisions where errors are costly |
