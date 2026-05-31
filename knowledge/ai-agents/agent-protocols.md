---
name: agent-protocols
description: What are MCP and A2A, when should I use MCP vs A2A, what are the security considerations for each, and how do they work together?
type: reference
last_verified: 2026-05-31
---

# Agent Protocols: MCP and A2A

## The N × M integration problem

Without standards, N agent frameworks × M tools = N×M custom integrations. Each new framework or tool multiplies the integration cost.

MCP and A2A solve this by establishing universal interfaces. With a standard protocol, each side implements once: N + M integrations instead of N×M.

## Two kinds of communication, two protocols

| Communication type | Description | Protocol |
|-------------------|-------------|---------|
| Agent to tool | "Call this function with these parameters and return the result." Specific, synchronous. | MCP |
| Agent to agent | "Achieve this goal. Figure out how." Open-ended, goal-oriented, potentially async. | A2A |

## Model Context Protocol (MCP)

### What it is

MCP is an open standard for connecting language models and agents to external tools and data sources. Created by Anthropic, widely adopted across the industry. Provides a universal interface between AI applications and the services they access.

### Architecture

Three roles:
- **Host** — the AI application (IDE, chatbot, agent framework)
- **Client** — lives inside the host, manages connections to MCP servers
- **Server** — wraps a specific tool or data source and exposes it through the MCP protocol

Any agent that supports MCP can use any MCP-compatible server without custom integration code.

### Key primitives

| Primitive | What it is | Example |
|-----------|-----------|---------|
| Tools | Functions the model can call; server executes | `search_database(query)`, `send_email(to, body)` |
| Resources | Read-only data the model can access | File contents, database records |
| Prompts | Pre-built interaction templates the server offers | "Summarize this document" |

Tools are the most commonly used primitive.

### When to use MCP

- Connecting an agent to a specific tool or data source with a defined interface
- You want to use a community-built server for a common service (database, API, SaaS tool)
- You want tools built once to be usable across multiple agent frameworks
- The agent needs to call a function and get a result — not delegate a goal

### Security considerations for MCP

| Risk | Mitigation |
|------|-----------|
| Tool shadowing — two servers expose similarly-named tools | Audit tool names before connecting; limit number of connected servers |
| Context window bloat — each server adds tool definitions (100–500 tokens each) | Connect only servers the agent actually needs |
| No native scope limiting — server may expose more data than needed | Enforce authorization at the server level; add guardrails |
| Supply chain risk — community servers are third-party code | Review code before use; run in sandboxed environments; pin versions |
| Latency — each tool call involves network round trip | Use local servers during development; implement caching where possible |

Always use TLS. Log all MCP tool calls. Never pass credentials through the model — handle authentication in the server.

## Agent-to-Agent Protocol (A2A)

### What it is

A2A is an open protocol developed by Google for enabling agents to discover, communicate with, and delegate tasks to other agents across organizations, teams, and frameworks.

### Key concepts

**Agent Card** — a standardized JSON document hosted at a well-known URL (`/.well-known/agent.json`) that describes an agent's capabilities, skills, endpoint, and authentication requirements. Used for discovery.

**Task** — the fundamental unit of work in A2A. One agent sends a task (a description of what needs to be done) to another. Tasks move through states: submitted → working → input-required → completed / failed.

**Artifacts** — the outputs of a completed task (text, files, structured data).

**Event queues** — A2A supports streaming progress updates via Server-Sent Events, so the calling agent can monitor long-running tasks.

### When to use A2A

- You need one agent to delegate a goal to another agent (not call a specific function)
- The other agent has its own reasoning, tools, and expertise
- The task requires judgment and multi-step execution, not just data retrieval
- You want to collaborate with agents built by different teams or vendors

### Security considerations for A2A

| Risk | Mitigation |
|------|-----------|
| Unverified remote agents | Verify remote agent identity through Agent Card and authentication scheme before delegating |
| Over-sharing context | Only send information the remote agent needs for the task; minimize data transmitted |
| Unvalidated results | Treat results from remote agents with appropriate skepticism; verify critical outputs before acting |
| Unauthorized task reception | Define access controls for which agents can invoke your agent's capabilities |

Use TLS for all communication. Log all inter-agent messages. Define clear data minimization policies for what context to share.

## MCP vs A2A decision rule

| Question | If yes → use |
|---------|-------------|
| Do I know exactly which function to call and with what parameters? | MCP |
| Is the "other side" a tool with no reasoning of its own? | MCP |
| Do I need to delegate a goal and let the other side figure out how? | A2A |
| Does the other side have its own reasoning, planning, and tools? | A2A |
| Am I connecting to a database, file system, or third-party API? | MCP |
| Am I collaborating with a specialized agent (hotel booking, legal review, etc.)? | A2A |

**In one sentence:** MCP is for tools (using a calculator). A2A is for agents (hiring a consultant).

## How they work together

MCP and A2A are complementary layers, not competing alternatives.

```
Your agent
├── MCP connections (tools) — specific data retrieval and function calls
│   ├── Flight search API
│   ├── Calendar access
│   └── Weather data
└── A2A connections (agents) — delegated goal-oriented tasks
    ├── Hotel booking agent (has its own tools and reasoning)
    └── Local activities agent (has its own tools and reasoning)
```

**The pattern:** Use MCP for direct data retrieval and function execution where you control the exact call. Use A2A to delegate goals to other agents who will use their own MCP tools and reasoning to accomplish them.

A task that uses both: your travel agent (1) checks the user's calendar via MCP, (2) delegates hotel search to a hotel booking agent via A2A, and (3) fetches weather data via MCP — all in service of planning a single trip.
