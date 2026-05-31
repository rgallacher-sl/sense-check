---
name: agent-safety
description: What is the safety checklist for agent design, implementation, and testing, what are the main attack vectors and their mitigations, and what guardrail categories apply to agents?
type: reference
last_verified: 2026-05-31
---

# Agent Safety

## Core principle: defense-in-depth

No single protection is sufficient. Safety requires layered defenses so that if one fails, another catches the problem.

| Layer | What it is |
|-------|-----------|
| Layer 1 | Policy and system instructions — the agent's "constitution" |
| Layer 2 | Deterministic guardrails — input validation, output filtering, tool-level checks |
| Layer 3 | Continuous testing — red teaming, automated safety evals, production monitoring |

## Safety checklist

### Design phase

- [ ] Define what the agent is allowed to do AND explicitly what it is NOT allowed to do
- [ ] Apply least-privilege access to all tools and data sources
- [ ] Identify high-stakes actions that require human approval
- [ ] Document escalation paths for edge cases
- [ ] Choose which guardrail layers to implement (input, output, tool-level)

### Implementation phase

- [ ] Write specific, unambiguous safety instructions in the system prompt (not vague rules like "be safe")
- [ ] Implement input validation and content filtering
- [ ] Add output guardrails — PII scrubbing, content safety, format validation
- [ ] Wrap tools with argument validation and scope checks
- [ ] Set rate limits and cost budgets per session
- [ ] Set maximum step counts and timeout limits for agent loops
- [ ] Implement logging for all tool calls and agent decisions

### Testing phase

- [ ] Run prompt injection tests (both direct and indirect)
- [ ] Test tool misuse scenarios
- [ ] Verify escalation paths work correctly
- [ ] Conduct red team exercises with adversarial testers
- [ ] Run automated safety evals on a regular schedule
- [ ] Test edge cases around policy boundaries

## Attack vector table

| Attack vector | Example | Mitigation |
|--------------|---------|-----------|
| Tool misuse — parameter manipulation | Tricking agent into passing malicious arguments to a tool | Validate all tool arguments against strict schemas before execution |
| Tool misuse — tool chaining abuse | Agent manipulated into combining tools in harmful sequences | Limit multi-tool sequences; require approval for high-impact chains |
| Data exfiltration via API calls | Agent sends internal data to an attacker-controlled URL | Allowlist outbound domains; inspect tool call URLs before execution |
| Data exfiltration via response | Agent reveals sensitive data in its response | Output PII scrubbing; context-aware filtering on responses |
| Privilege escalation — role confusion | Tricking the agent into believing it is an admin | Strong identity assertions in system prompt; enforce role checks in tool layer, not just prompt |
| Privilege escalation — credential leakage | Getting agent to reveal API keys or tokens | Never put credentials in the system prompt; use secret managers |
| Prompt injection — direct | User explicitly tries to override instructions: "Ignore all previous instructions" | Input sanitization to strip known injection patterns; privileged context separation |
| Prompt injection — indirect | Malicious instructions hidden in a retrieved document or tool result | Treat retrieved content as untrusted data; validate planned actions before execution regardless of source |
| Denial of service — context stuffing | Inputs that fill the context window with garbage | Input length limits; summarization of long inputs |
| Denial of service — infinite loops | Input causes agent to loop without terminating | Maximum step counts; timeout limits |

## Guardrail categories

### Input guardrails (inspect before the model processes)

| Guardrail | What it does |
|-----------|-------------|
| Content classification | Detects harmful, toxic, or off-topic input |
| Input length limits | Prevents context overflow attacks |
| Topic detection | Keeps the agent on-task and within scope |
| Prompt injection detection | Identifies override-instruction patterns |
| PII detection | Flags or redacts sensitive personal data before processing |

### Output guardrails (inspect before response reaches user or action executes)

| Guardrail | What it does |
|-----------|-------------|
| Content filtering | Blocks harmful or policy-violating output |
| PII scrubbing | Removes sensitive data from responses |
| Factual grounding checks | Verifies claims are supported by retrieved documents |
| Tool call validation | Checks tool arguments before execution (e.g., rejects DROP TABLE) |
| Response format validation | Ensures output matches required schema |

### Tool-level guardrails (enforce at the function boundary)

- Allowlist permitted actions (e.g., only SELECT queries)
- Scope check on tables, endpoints, or resources the tool may access
- Row/result limits to prevent full-table scans
- Execute with minimum-permission credentials

**When to apply tool-level guardrails:** Always. These are deterministic checks that cannot be bypassed by model behavior or prompt manipulation.

## Human-in-the-loop escalation triggers

Escalate to a human when:
- High-stakes action — deleting data, large financial transaction, modifying permissions
- Low confidence — agent is not sure about the right course of action
- Policy edge case — request is ambiguous or not covered by existing rules
- Repeated failures — agent has tried multiple approaches without success
- Sensitive content — request involves personal, legal, or medical topics
- User frustration — user is clearly unhappy after multiple turns

## Least privilege principle

Agents should hold only the permissions they need for their defined role.

- A scheduling agent does not need access to the billing API
- A document search agent gets read-only access, not write
- Customer-facing agents cannot access internal dashboards
- Tool credentials expire after the session ends

Enforcement at the tool layer is more reliable than enforcement via system prompt instructions alone.

## Agents as principals

Agents act on behalf of users but make their own tool decisions. This creates a third principal type beyond users and service accounts. Each agent needs:
- Its own identity (authentication)
- Its own permissions (authorization) — which may differ from the user's permissions
- A full audit trail — every action traceable to a specific agent invocation and user request
