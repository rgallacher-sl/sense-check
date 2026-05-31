---
name: agent-orchestration
description: What are the orchestration patterns for multi-agent systems, when should each be used, and how do I choose between a framework and a custom orchestrator?
type: reference
last_verified: 2026-05-31
---

## What an orchestrator does

An orchestrator manages four concerns: control flow (what happens next), context assembly (what goes into the LLM's window), state management (what has been done and what remains), and error handling (retry, fallback, or escalate).

---

## Two fundamental control types

| Type | How routing is decided | Predictability | Cost | Limitation |
|------|------------------------|---------------|------|------------|
| Deterministic (workflow-based) | Predefined code logic — no LLM involved in orchestration | High | Low | Cannot handle tasks outside the defined paths |
| LLM-driven (dynamic) | LLM reasons at each step to choose the next action | Low | High | Harder to debug; can loop or diverge |
| Hybrid | Deterministic outer structure; LLM flexibility within steps | Medium | Medium | Most production systems use this |

Use deterministic for known, repeatable task structures. Use LLM-driven for open-ended tasks where the plan cannot be specified upfront. Default to hybrid.

---

## Core orchestration patterns

| Pattern | Structure | Best for | Avoid when |
|---------|-----------|----------|------------|
| Sequential (pipeline) | Agents run in fixed order; output of each feeds the next | Clear stages that build on each other — draft, review, edit | Stages are independent and could parallelise |
| Parallel (fan-out/gather) | Multiple agents run simultaneously on the same input; results combined | Independent analysis from multiple perspectives; latency reduction | Agents need each other's output; no conflict-resolution strategy |
| Loop (iterative refinement) | Agent(s) repeat until a condition is met | Quality-sensitive tasks with clear acceptance criteria | No definable stopping condition — infinite loop risk |
| Routing (handoff/dispatch) | Classifier sends input to one specialist agent | Multi-domain systems; customer support triage | Input spans multiple categories; multiple agents must collaborate |
| Hierarchical (coordinator-worker) | Lead agent breaks goal into subtasks and delegates to specialists | Complex tasks requiring multiple expertise types; emergent planning | Simple tasks — coordination overhead exceeds benefit |
| Group chat (roundtable) | Multiple agents share a conversation managed by a chat manager | Consensus-building; brainstorming; iterative expert review | Efficiency matters; more than ~3 agents (conversations become chaotic) |

---

## Pattern selection decision rules

- Task has clear sequential stages → Sequential
- Subtasks are independent and time matters → Parallel
- Output quality requires multiple passes → Loop (set `max_iterations`)
- Task type determines which specialist handles it → Routing
- Task is complex and the plan must emerge → Hierarchical
- Task benefits from debate between multiple viewpoints → Group Chat

Patterns compose. A sequential pipeline can contain a parallel fan-out and a refinement loop as inner nodes.

---

## Loop pattern: mandatory constraint

Every loop must have a maximum iteration count. Without it, an agent that never satisfies its exit condition runs forever. A default of 3–5 iterations is appropriate for refinement loops.

---

## Framework comparison

| Framework | Orchestration model | Strengths | Trade-offs |
|-----------|---------------------|-----------|------------|
| Google ADK | Three deterministic primitives (Sequential, Parallel, Loop) + LLM-driven `LlmAgent` | Clean separation of workflow logic vs. reasoning; Vertex AI deployment | Newer, smaller community |
| LangGraph | Graph-based nodes and edges | Strongest support for complex branching and conditional logic; mature observability | Steeper learning curve |
| CrewAI | Role-based team model with YAML-driven config | Fastest time-to-value; intuitive setup | May lack sophistication for complex enterprise scenarios |
| AutoGen (Microsoft) | Conversational with dynamic role-playing | Good for human-in-the-loop and multi-party conversations | Significant production setup complexity |
| Claude Agent SDK | Orchestrator-worker with isolated context windows | Sub-agents use isolated context; only relevant output returned | Anthropic-specific |

---

## When to build custom vs. use a framework

Use a framework when the built-in primitives cover the required patterns and deployment integration matters (e.g., ADK + Vertex AI).

Build a custom orchestrator (`BaseAgent` extension or equivalent) when:
- The required control flow cannot be expressed with the framework's primitives
- You need orchestration logic that is tightly coupled to domain state
- Framework abstractions add overhead without benefit for the specific task type

---

## Key failure modes of orchestration

| Anti-pattern | Problem | Fix |
|-------------|---------|-----|
| Orchestration overkill | Multi-agent system for a task a single agent can handle | Start with one agent; add coordination only when demonstrably needed |
| Agents without distinct roles | Multiple agents doing the same thing | Each agent must have a clearly distinct function and expertise scope |
| Shared mutable state in parallel agents | Race conditions when concurrent agents write to the same state | Use immutable messages or proper state locking |
| No iteration limits | Loops run forever when exit condition is never met | Always set `max_iterations` |
| Context window bloat | Full conversation history passed through every pipeline step | Summarise and prune outputs between agents |
| Deterministic pipeline for adaptive tasks | Fixed flow fails when input varies unpredictably | Use LLM-driven routing for tasks with unknown shape |
| LLM routing for known-sequence tasks | Adds cost and unpredictability where none is needed | Use deterministic workflow agents |

---

## Context management in multi-agent systems

Each agent receives only the context it needs — not the full conversation history. Strategies to control window growth:

- Summarise agent outputs before passing to the next step
- Store large shared state in an external store; pass references not data
- Use context compaction (sliding window or summarisation) for long-running tasks

---

## Observability requirements

Track per agent and per orchestration run: latency per step, token usage per agent, success/failure rate per step, end-to-end task completion rate. Use distributed tracing (e.g., OpenTelemetry) to follow a request through multiple agents. Required for production debugging.

---

## Escalation and error handling hierarchy

1. Retry with backoff — transient errors (API timeouts, rate limits)
2. Fallback strategy — persistent failures (different tool, simpler model)
3. Circuit breaker — prevent cascading failures
4. Human escalation — last resort for critical tasks
