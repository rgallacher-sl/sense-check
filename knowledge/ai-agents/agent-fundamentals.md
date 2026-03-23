---
name: agent-fundamentals
description: What is an AI agent, how does it differ from a plain LLM, what are the capability levels, and when should I use an agent vs a simpler approach?
type: reference
---

# AI Agent Fundamentals

## Definition

An AI agent is a software system that uses a language model as its core reasoning engine combined with the ability to take actions. Three components are required: a model (brain), tools (hands), and an orchestration layer (control loop).

An LLM alone generates text. An agent pursues goals through autonomous loops of thought and action.

| Component | Role |
|-----------|------|
| Model | Understands goals, reasons about steps, decides which tool to call |
| Tools | Interact with the outside world — APIs, databases, files, code execution |
| Orchestration layer | Manages the think → act → observe loop, state, error handling, termination |

## The core loop

1. Receive user goal
2. Send goal + available tools to model
3. Model returns either a final answer (done) or a tool call
4. Execute the tool, append result to context
5. Repeat from step 2

## Capability levels (taxonomy)

| Level | Name | Key feature | When it works |
|-------|------|-------------|---------------|
| 0 | Basic reasoning | Text in, text out. No tools, no memory | General knowledge, summarization of provided text |
| 1 | Connected problem-solver | Function calling, single-step tool use | Tasks needing live data, simple API integrations |
| 2 | Strategic agent | Multi-step planning, working memory, self-evaluation | Research, complex troubleshooting, path-dependent workflows |
| 3 | Collaborative multi-agent | Agent-to-agent communication, specialization, parallel subtasks | Complex projects needing multiple domains or quality gates |
| 4 | Self-evolving | Learns from past runs, updates strategies, performance monitoring | Recurring tasks with patterns that improve over time |

Most production systems operate at Level 1 or 2. Levels 3–4 add significant complexity.

## Decision rule: agent vs simpler approach

**Use a simple prompt when:**
- Task completes in one step
- No external data or real-world actions are needed
- Answer exists in the model's training data
- Low latency is critical (agents add multiple model round trips)
- Cost of multiple model calls is not justified

**Use an agent when:**
- Task requires multiple steps that depend on each other
- External tools are needed (APIs, databases, search)
- Real-time or current information is required
- Approach must change based on intermediate results
- Task involves taking actions, not just generating text

**Use RAG (not a full agent) when:**
- A single retrieval step would satisfy the need
- No multi-step reasoning is required after retrieval

## Trade-offs of using agents

| Dimension | Impact |
|-----------|--------|
| Latency | Each model call takes 1–10 seconds. A 5-step agent adds 15–30 seconds total |
| Cost | Agent workflows consume 10–50× more tokens than a single prompt |
| Reliability | More steps = more chances for errors or hallucinations to compound |
| Unpredictability | Non-deterministic behavior is harder to test and guarantee |
| Auditability | The reasoning trace makes it easier to debug than a black-box LLM call |

## Engineering principle

Use the simplest approach that gets the job done. Add agent capabilities only when the task genuinely requires tools, multi-step reasoning, or real-world actions.
