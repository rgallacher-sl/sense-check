---
name: multi-agent-systems
description: When should I use a multi-agent system vs a single agent, what coordination architectures exist, and what are the key coordination challenges and how do I mitigate them?
type: reference
last_verified: 2026-05-31
---

# Multi-Agent Systems

## Single agent vs multi-agent decision rule

**Stay with a single agent when:**
- Task is well-defined and narrow
- Fewer than 5–7 tools are needed
- Workflow is linear and predictable
- Tight latency requirements (multi-agent adds overhead from coordination)

**Consider multi-agent when:**
- Task spans multiple domains requiring separate expertise
- Different steps need different permission levels
- Parts of the system should be developed, tested, and deployed independently
- Different capabilities need to scale at different rates
- Fault isolation is required — one part failing should not crash everything

| Problem with single agent | How multi-agent helps |
|--------------------------|----------------------|
| Prompt grows enormous | Each agent gets a focused, manageable prompt |
| Too many tools cause selection errors | Each agent sees only tools for its role |
| One failure crashes the whole workflow | Failures isolated to one agent |
| Hard to parallelize | Independent agents run concurrently |
| Difficult to test | Each agent testable in isolation |
| Single permission boundary | Agents can have different permission levels |

## Coordination architectures

| Architecture | Flow | When to use | Key trade-off |
|-------------|------|-------------|---------------|
| Sequential | Linear pipeline — agent A outputs to B to C | Ordered multi-stage tasks with clear dependencies | Simple to reason about; only as fast as slowest agent |
| Hierarchical | Tree — manager agent delegates to specialized worker agents | Dynamic task decomposition; tasks requiring central quality control | Manager is a bottleneck; manager must decompose well |
| Collaborative | Mesh — agents share a workspace and build on each other's output | Problems benefiting from diverse perspectives; no clear decomposition | Harder to predict; risk of circular discussion |
| Competitive | Multiple agents tackle same problem; a judge selects best output | High-stakes decisions where quality matters more than cost | N× the compute; requires a reliable evaluation mechanism |

## Common agent roles

| Role | Responsibility |
|------|---------------|
| Planner | Interpret goal, decompose into subtasks, determine dependencies |
| Retriever | Find information from external sources — databases, APIs, documents |
| Executor | Take actions in the real world — call APIs, write files, send messages |
| Evaluator | Check quality of other agents' work; verify correctness and safety |

## Communication patterns

| Pattern | How it works | When to use |
|---------|-------------|-------------|
| Direct messaging | Agent A sends request directly to Agent B | Simple request-response flows between two known agents |
| Shared blackboard | All agents read from and write to a shared workspace | Multiple agents building on shared context; loose coupling |
| Event-based | Agents publish events to a bus; subscribers react | Microservice-style systems with many agents; production at scale |

## Coordination challenges and mitigations

| Challenge | What happens | Mitigation |
|-----------|-------------|-----------|
| Deadlocks | Two agents wait for each other; nothing progresses | Design unidirectional data flows; add timeouts to all agent-to-agent communication; use central orchestrator to detect and break cycles |
| Circular delegation | Agent A delegates to B which delegates back to A | Set maximum delegation depth (e.g., 3 handoffs); track delegation history and reject cycles |
| Conflicting actions | Two agents take contradictory actions on the same resource | Designate a single agent as owner of each resource; use locking; implement conflict resolution policy |
| Resource contention | Multiple agents simultaneously hit an API rate limit | System-level rate limiting and queuing; per-agent resource budgets; priority queues for critical agents |
| Inconsistent state | Agents have different views of the world; stale reads lead to bad decisions | Single source of truth for shared state; optimistic locking with version numbers; design agents to verify before acting |

## Design principles

- Start with a single agent. Add agents only when hitting clear limitations.
- Define clear scope boundaries per agent. Vague boundaries cause duplication and conflicts.
- Assume any agent can fail at any time. Use timeouts, retries, and circuit breakers.
- Log every inter-agent message. Without this, debugging distributed agent behavior is not practical.
- Each agent holds the minimum permissions it needs. Limits blast radius when an agent misbehaves.
- Include human-in-the-loop checkpoints for high-stakes decisions.
