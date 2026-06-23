# Domain 1: Agentic Architecture & Orchestration

**Weight: 27% of exam** — highest weighted domain.

---

## Task 1.1 — Agentic loop lifecycle

**Know:**
- Loop cycle: send request → inspect `stop_reason` → if `"tool_use"`: execute tool, append result, loop again → if `"end_turn"`: terminate
- Tool results must be appended to conversation history so the model can reason about next action
- Claude decides which tool to call next based on context (not pre-configured sequences)

**Anti-patterns to avoid:**
- Parsing natural language signals to decide when to stop
- Setting arbitrary iteration caps as the primary stopping mechanism
- Checking assistant text content as a completion indicator

---

## Task 1.2 — Multi-agent coordinator-subagent patterns

**Know:**
- Hub-and-spoke: coordinator manages all inter-subagent communication, error handling, routing
- Subagents have **isolated context** — they do NOT inherit coordinator conversation history
- Coordinator role: task decomposition, delegation, result aggregation, dynamic subagent selection
- Risk: overly narrow decomposition → incomplete topic coverage

**Skills:**
- Coordinator dynamically selects subagents based on query (not always running full pipeline)
- Partition research scope across subagents to minimise duplication (distinct subtopics/source types per agent)
- Iterative refinement: coordinator evaluates gaps → re-delegates → re-invokes synthesis
- Route ALL subagent communication through coordinator for observability and consistent error handling

---

## Task 1.3 — Subagent invocation, context passing, spawning

**Know:**
- `Task` tool is the mechanism for spawning subagents
- `allowedTools` must include `"Task"` for a coordinator to invoke subagents
- Subagent context must be **explicitly provided** in the prompt — no automatic inheritance
- `AgentDefinition` configures descriptions, system prompts, and tool restrictions per subagent type
- Fork-based session management for exploring divergent approaches from shared baseline

**Skills:**
- Pass complete findings from prior agents directly in the subagent's prompt
- Use structured data formats to separate content from metadata (source URLs, page numbers) to preserve attribution
- Spawn **parallel** subagents by emitting multiple `Task` tool calls in a **single coordinator response** (not across separate turns)
- Coordinator prompts specify research goals and quality criteria — not step-by-step instructions

---

## Task 1.4 — Multi-step workflows with enforcement and handoff

**Know:**
- **Programmatic enforcement** (hooks, prerequisite gates) vs **prompt-based guidance** — only programmatic provides deterministic compliance
- When identity verification is required before financial operations: prompt instructions alone have a **non-zero failure rate**
- Structured handoff protocols must include: customer details, root cause analysis, recommended actions

**Skills:**
- Implement programmatic prerequisites that block downstream tool calls until prerequisites complete (e.g., block `process_refund` until `get_customer` returns verified ID)
- Decompose multi-concern requests into distinct items, investigate in parallel with shared context, then synthesise unified resolution
- Compile structured handoff summaries when escalating to human agents who lack transcript access

---

## Task 1.5 — Agent SDK hooks

**Know:**
- `PostToolUse` hook: intercepts tool results for transformation before the model processes them
- Tool call interception hook: blocks outgoing tool calls to enforce compliance rules
- Hooks = deterministic guarantees; prompt instructions = probabilistic compliance

**Skills:**
- `PostToolUse` hooks to normalise heterogeneous data formats (Unix timestamps, ISO 8601, numeric status codes) from different MCP tools
- Tool call interception to block policy-violating actions (e.g., refunds exceeding $500) and redirect to alternative workflows
- Choose hooks over prompt-based enforcement when business rules require **guaranteed** compliance

---

## Task 1.6 — Task decomposition strategies

**Know:**
- **Prompt chaining** (fixed sequential pipeline): for predictable multi-aspect reviews
- **Dynamic adaptive decomposition**: for open-ended investigation tasks based on intermediate findings
- Value of adaptive plans that generate subtasks based on what is discovered at each step

**Skills:**
- Prompt chaining: per-file analysis passes + separate cross-file integration pass (avoids attention dilution)
- Dynamic decomposition: for open-ended tasks, first map structure → identify high-impact areas → create prioritised plan that adapts as dependencies are discovered

---

## Task 1.7 — Session state, resumption, forking

**Know:**
- `--resume <session-name>` to continue a specific prior named session
- `fork_session` for independent branches from a shared analysis baseline
- Inform the agent about changed files when resuming after code modifications
- Starting fresh with a structured summary is more reliable than resuming with stale tool results

**Skills:**
- `--resume` with session names to continue named investigation sessions
- `fork_session` to compare two testing strategies or refactoring approaches from a shared codebase analysis
- Choose: session resumption (prior context mostly valid) vs fresh start with injected summaries (prior tool results stale)
- On resume: inform agent of specific file changes for targeted re-analysis only

---

## Key decision rules

| Situation | Answer |
|---|---|
| Need guaranteed tool ordering | Programmatic prerequisite gate, not prompt instruction |
| Subagent needs prior agent's findings | Explicitly pass findings in the prompt |
| Multiple independent subtasks | Emit multiple `Task` calls in one coordinator response |
| Context becoming stale | Fresh session with structured summary injection |
| Business rule compliance | Hook, not prompt |
| Predictable multi-step review | Prompt chaining |
| Open-ended investigation | Dynamic adaptive decomposition |
