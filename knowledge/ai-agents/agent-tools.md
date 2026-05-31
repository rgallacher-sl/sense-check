---
name: agent-tools
description: What is function calling, how should tools be designed for agents, when should tool calls run in parallel vs sequentially, and how should errors be handled?
type: reference
last_verified: 2026-05-31
---

# Agent Tools

## What function calling is

The model does not execute tools. It proposes tool calls (function name + arguments). Your code executes them and returns results. The model then reasons over the results.

**Execution flow:**
1. Send user message + tool definitions to model
2. Model returns a structured tool call (name + arguments)
3. Your code executes the function
4. Send the result back to the model
5. Model generates a response or makes another tool call

This means you retain full control. The model never touches your databases or APIs directly.

## Tool types

| Type | What it is | When to use |
|------|-----------|-------------|
| Function tools | Custom functions you define and control | Any agent-specific capability — the most common type |
| Built-in tools | Platform-provided (e.g., Google Search, Code Execution) | When the platform already covers your need |
| Agent tools | Another agent used as a tool | When a subtask is complex enough to warrant its own agent |

## Tool design principles

### 1. Clear, descriptive names

Name format: verb + noun. Examples: `search_knowledge_base`, `create_support_ticket`, `get_order_by_id`.

Avoid: `do_thing`, `api_call`, `process`, `get_data`.

### 2. Single responsibility

Each tool does one thing. Splitting by action (get, create, cancel) is better than a single multi-action tool. Multi-action tools force the model to reason about both which action and which parameters — increasing error rate.

### 3. Descriptive parameters

Include in each parameter description:
- What the parameter means
- Expected format (with example values)
- Valid range or enum options
- Whether it is required or optional and what the default is

Avoid abbreviations (`q`, `n`). Use full names (`query`, `max_results`).

### 4. Concise, useful output

Return only what the agent needs. Returning raw API responses with all fields wastes context tokens and dilutes relevance. Filter, select, and summarize before returning.

### 5. Actionable error messages

Error messages must help the model understand what went wrong and what to try next.

| Error type | Bad | Good |
|-----------|-----|------|
| Not found | `{"error": true}` | `{"error": "ORDER_NOT_FOUND", "message": "No order with ID 'ORD-99'. IDs follow the format ORD-XXXXX."}` |
| Invalid input | `500 Internal Server Error` | `{"error": "INVALID_DATE_FORMAT", "message": "Expected YYYY-MM-DD, got '03/15/2024'"}` |
| Rate limited | `{"error": "fail"}` | `{"error": "RATE_LIMITED", "message": "Too many requests. Retry in 30 seconds."}` |

### 6. Document in the tool description

The description is the model's guide to when and how to use the tool. Include:
- What the tool does
- When to call it (conditions)
- What it returns (output format)
- What it cannot do (limitations)

## Parallel vs sequential tool calls

**Sequential:** Use when tool B requires output from tool A.

Example: Look up user ID, then fetch orders for that user ID.

**Parallel:** Use when tool calls are independent.

Example: Check weather in Tokyo, London, and New York simultaneously.

Parallel tool calls reduce latency. Identify independent calls and execute them concurrently. Some models return multiple tool call proposals in a single response — execute all before sending results back.

## Tool selection — how many tools

| Tool count | Guidance |
|-----------|----------|
| 1–5 | No special handling needed |
| 5–15 | Works well with clear, distinct names and descriptions |
| 15–30 | Consider grouping related tools or a tool selection step |
| 30+ | Use a two-stage approach: model picks a category first, then sees only tools in that category |

Fewer, well-designed tools consistently outperform many poorly-designed ones.

## Error handling patterns

- Set timeouts on all external calls. Return a descriptive error on timeout rather than hanging.
- Authentication and credentials belong in tool code, not in the model's context or prompt.
- On failure, return enough information that the model can either retry with different parameters or inform the user clearly.
- Bound output size through truncation, pagination, or summarization to prevent context overflow.

## Tool design checklist

- [ ] Name clearly describes the action (verb + noun)
- [ ] Description explains what, when, and what it returns
- [ ] Single responsibility per tool
- [ ] Parameters have descriptive names (not abbreviations)
- [ ] Parameters include format examples
- [ ] Required vs optional clearly marked
- [ ] Output is concise — only fields the agent needs
- [ ] Error messages are descriptive and actionable
- [ ] Timeouts implemented for all external calls
- [ ] Authentication handled in tool code, not by the model
- [ ] Output size is bounded
- [ ] Tool tested independently before connecting to the agent
