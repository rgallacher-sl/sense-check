---
name: agent-design-patterns
description: What are the four agentic design patterns (ReAct, Reflection, Tool Use, Planning), when should I use each one, when should I avoid them, and what are the key pitfalls?
type: reference
---

# Agentic Design Patterns

## Overview

Four core patterns structure how agents reason, act, and improve output. Patterns are combinable; most production agents use at least two.

| Pattern | Core idea | Strength | Weakness | Relative cost |
|---------|-----------|----------|----------|---------------|
| ReAct | Think → act → observe loop | Flexible, transparent, adaptive | Can loop, slower | Medium |
| Reflection | Self-review and revision | Higher quality output | Adds latency | High |
| Tool Use | Orchestrate external tools | Extends agent capabilities | Depends on tool quality | Varies |
| Planning | Plan before executing | Structured, enables parallelism | Brittle if plan is wrong | Medium–high |

## ReAct (Reason + Act)

The fundamental agentic pattern. Every other pattern builds on top of it.

**How it works:** Agent interleaves reasoning ("I need to do X") with action (calling a tool), then observes the result before reasoning again.

**Use when:**
- Task needs external information or actions
- Path through the task is uncertain upfront
- An audit trail of reasoning is needed
- Task requires adapting to newly discovered information

**Avoid when:**
- Pure text generation with no tool use
- Latency is critical
- Task sequence is fixed and known in advance

**Key pitfalls:**
- Reasoning loops — agent repeats the same thought without progress. Fix: set a maximum iteration count.
- Hallucinated tool calls — agent references a tool that does not exist. Fix: validate tool names before execution.
- Observation blindness — agent ignores what the tool returned and continues with prior assumptions. Fix: ensure tool results are injected clearly into context.

## Reflection

**How it works:** Agent generates a draft output, then critiques it against specific criteria, then revises. Repeat up to a fixed number of rounds.

**Variations:**

| Variation | How it works |
|-----------|-------------|
| Self-reflection | Same LLM reviews its own output |
| Critic agent | Separate LLM instance reviews |
| Rubric-based | Reflection guided by explicit criteria |
| Test-driven | Output tested against concrete checks (e.g., unit tests) |

**Use when:**
- Code generation — catch bugs before shipping
- Writing tasks — improve clarity and structure
- Quality matters more than speed
- Complex reasoning where logical errors are costly

**Avoid when:**
- Real-time conversational responses
- Simple factual lookups
- Speed matters more than quality

**Key pitfalls:**
- Diminishing returns beyond 2–3 rounds. Cap reflection rounds.
- Vague criteria produce vague critique. Specify exactly what to check (e.g., "Check for SQL injection, missing error handling, and N+1 queries").

## Tool Use

**How it works:** Agent decides which tools to call, with what arguments, and in what order. The model acts as a reasoning engine orchestrating external capabilities.

**Tool selection strategies:**

| Strategy | Description | Trade-off |
|----------|-------------|-----------|
| Direct matching | Tool name matches the need | Fast but brittle with poor naming |
| Capability reasoning | Agent reasons about what each tool can do | Flexible, uses more tokens |
| Few-shot examples | Prompt shows when to use each tool | Reliable, consumes context space |
| Tool recommendations | System suggests relevant tools | Reduces decision burden on the model |

**Parallel vs sequential:**
- Sequential: tool B requires output from tool A (e.g., look up user, then look up their orders)
- Parallel: tools are independent (e.g., check weather in three cities simultaneously)

Parallel tool calls reduce latency. Identify independent calls and run them concurrently.

**Use when:**
- Agent needs to interact with any external system
- Task requires real-time or live data

**Key pitfalls:**
- Too many tools (30+) leads to decision paralysis and wrong tool selection. Keep tool sets focused (3–15 well-designed tools).
- Poor tool descriptions cause incorrect tool selection. Descriptions should state what, when, and what it returns.

## Planning

**How it works:** Agent creates a plan before taking action. Executes steps in order, with the option to re-plan if new information changes the approach.

**Planning strategies:**

| Strategy | How it works | Best for |
|----------|-------------|----------|
| Sequential | Linear list of steps | Simple, well-understood tasks |
| Hierarchical | High-level goals → sub-tasks | Complex multi-phase projects |
| Conditional | If/then branches in the plan | Tasks with uncertain outcomes |
| Iterative | Plan a few steps, execute, re-plan | Tasks where later steps depend on early results |

**Plan-then-execute vs ReAct:**

| Aspect | Planning | ReAct |
|--------|----------|-------|
| When decisions are made | Mostly upfront | Step by step |
| Adaptability | Requires explicit re-planning | Naturally adaptive |
| Efficiency | Can parallelize independent steps | Typically sequential |
| Risk of wasted work | Higher if plan turns out wrong | Lower, adapts as it goes |
| Best for | Well-structured tasks | Exploratory tasks |

**Use when:**
- Multi-step task with clear structure and known dependencies
- Work can be parallelized
- Progress tracking or communication matters
- Failure is costly (plan upfront reveals issues)

**Avoid when:**
- Task is simple (fewer than 3 steps)
- Path is completely unknown
- Quick ad-hoc requests

**Key pitfalls:**
- Over-planning simple tasks. Estimate complexity first; skip planning for single-step tasks.
- Rigid plans fail when reality diverges. Build in re-planning checkpoints.

## Pattern selection decision table

| Question | Answer → Pattern |
|----------|-----------------|
| Does the agent need external data or actions? | Yes → Tool Use |
| Is the task multi-step with an uncertain path? | Yes → ReAct |
| Is quality critical and the task has clear criteria? | Yes → Reflection |
| Is the task complex but well-structured? | Yes → Planning |
| Are most of the above true? | Combine patterns |

## Common combinations

- **ReAct + Tool Use** — backbone of most practical agents
- **Planning + ReAct + Tool Use** — structured tasks with adaptive execution
- **Planning + Reflection** — plan, execute, review, revise before delivering
- **Planning + ReAct + Tool Use + Reflection** — complex high-stakes tasks

More patterns adds capability but also latency, cost, and complexity. Start with the minimum combination that meets the requirement.
