---
type: general
---

# Agent Design Primer

A reference for thinking about when and how to use AI agents in product and engineering contexts.

---

## What is an agent

An LLM alone generates text. An agent pursues goals through autonomous loops of thought and action.

Three components are required:

| Component | Role |
|-----------|------|
| Model | Understands goals, reasons about steps, decides which tool to call |
| Tools | Interact with the outside world — APIs, databases, files, code execution |
| Orchestration layer | Manages the think → act → observe loop, state, error handling, termination |

---

## Capability levels

| Level | Name | Key feature | When it works |
|-------|------|-------------|---------------|
| 0 | Basic reasoning | Text in, text out. No tools, no memory | General knowledge, summarization |
| 1 | Connected | Function calling, single-step tool use | Live data, simple API integrations |
| 2 | Strategic | Multi-step planning, working memory, self-evaluation | Research, complex troubleshooting |
| 3 | Multi-agent | Agent-to-agent communication, specialization, parallel subtasks | Projects needing multiple domains or quality gates |
| 4 | Self-evolving | Learns from past runs, updates strategies | Recurring tasks with patterns that improve over time |

Most production systems operate at Level 1 or 2. Levels 3–4 add significant complexity.

---

## When to use an agent vs simpler approaches

**Use a simple prompt when:**
- Task completes in one step
- No external data or actions needed
- Answer exists in training data
- Low latency is critical

**Use RAG (not a full agent) when:**
- A single retrieval step satisfies the need
- No multi-step reasoning is required after retrieval

**Use an agent when:**
- Task requires multiple dependent steps
- External tools are needed
- Real-time information is required
- Approach must change based on intermediate results

**Cost of using agents:**

| Dimension | Impact |
|-----------|--------|
| Latency | 15–30 seconds for a 5-step agent vs 1–3 for a single call |
| Cost | 10–50× more tokens than a single prompt |
| Reliability | More steps = more chances for errors to compound |
| Auditability | Reasoning trace makes debugging easier |

Use the simplest approach that gets the job done.

---

## The four patterns

| Pattern | Core idea | Strength | Weakness |
|---------|-----------|----------|----------|
| ReAct | Think → act → observe loop | Flexible, adaptive, transparent | Can loop; slower |
| Reflection | Self-review and revision | Higher quality output | Adds latency |
| Tool Use | Orchestrate external tools | Extends capabilities | Depends on tool quality |
| Planning | Plan before executing | Structured, enables parallelism | Brittle if plan is wrong |

Patterns are combinable. Most production agents use at least two.

### ReAct
The fundamental pattern everything else builds on. Agent interleaves reasoning with action, observes the result, then reasons again.

Use when the path is uncertain or adapting to new information matters. Avoid when latency is critical or the task sequence is fixed.

Key pitfalls: reasoning loops (fix: max iteration count), hallucinated tool calls (fix: validate tool names), ignoring tool results (fix: inject results clearly into context).

### Reflection
Agent generates a draft, critiques it against criteria, revises. Repeat up to a fixed number of rounds.

Use when quality matters more than speed — code generation, complex writing, logical reasoning. Cap at 2–3 rounds; vague criteria produce vague critique.

### Tool Use
Agent decides which tools to call, in what order, with what arguments. Keep tool sets focused (3–15 tools) — 30+ causes decision paralysis. Tool descriptions must state what, when, and what it returns.

Parallel vs sequential: if tool B requires output from tool A, sequential. If tools are independent, run concurrently to reduce latency.

### Planning
Agent creates a plan before acting. Executes steps in order, re-plans if new information changes the approach.

Use for multi-step tasks with clear structure, where parallelism is possible or failure is costly. Build in re-planning checkpoints — rigid plans fail when reality diverges.

---

## Pattern selection

| Question | Pattern |
|----------|---------|
| Needs external data or actions? | Tool Use |
| Multi-step with uncertain path? | ReAct |
| Quality critical with clear criteria? | Reflection |
| Complex but well-structured? | Planning |
| Most of the above? | Combine |

## Common combinations

- **ReAct + Tool Use** — backbone of most practical agents
- **Planning + ReAct + Tool Use** — structured tasks with adaptive execution
- **Planning + Reflection** — plan, execute, review before delivering
- **Planning + ReAct + Tool Use + Reflection** — complex high-stakes tasks

More patterns adds capability but also latency, cost, and complexity. Start with the minimum combination that meets the requirement.
