# Sample Questions (from Exam Guide)

12 official sample questions with answers and explanations. All drawn from the practice test.

---

## Scenario: Customer Support Resolution Agent

### Q1 — Programmatic vs prompt-based enforcement

Agent skips `get_customer` in 12% of cases and calls `lookup_order` using only the customer's stated name, leading to misidentified accounts and incorrect refunds. Most effective fix?

**A) Add a programmatic prerequisite that blocks `lookup_order` and `process_refund` calls until `get_customer` has returned a verified customer ID.**
B) Enhance the system prompt to state that customer verification via `get_customer` is mandatory before any order operations.
C) Add few-shot examples showing the agent always calling `get_customer` first.
D) Implement a routing classifier that enables only the subset of tools appropriate for each request type.

**Answer: A** — When a specific tool sequence is required for critical business logic, programmatic enforcement provides deterministic guarantees that prompt-based approaches cannot. B and C rely on probabilistic LLM compliance — insufficient when errors have financial consequences. D addresses tool availability not tool ordering.

---

### Q2 — Tool description quality

Agent frequently calls `get_customer` when users ask about orders (e.g., "check my order #12345"), instead of `lookup_order`. Both tools have minimal descriptions and accept similar identifier formats. Best first step?

A) Add 5-8 few-shot examples showing correct tool selection patterns.
**B) Expand each tool's description to include input formats, example queries, edge cases, and boundaries explaining when to use it versus similar tools.**
C) Implement a routing layer that pre-selects the appropriate tool based on detected keywords.
D) Consolidate both tools into a single `lookup_entity` tool.

**Answer: B** — Tool descriptions are the primary mechanism LLMs use for tool selection. Minimal descriptions mean models lack context to differentiate similar tools. B directly addresses the root cause. A adds token overhead without fixing the underlying issue. C is over-engineered. D is a valid architectural choice but requires more effort than a "first step" warrants.

---

### Q3 — Escalation calibration

Agent achieves 55% first-contact resolution (target: 80%). Logs show it escalates straightforward cases while attempting autonomous resolution on complex policy exceptions. Most effective fix?

**A) Add explicit escalation criteria to your system prompt with few-shot examples demonstrating when to escalate versus resolve autonomously.**
B) Have the agent self-report a confidence score (1-10) and auto-route to humans when confidence falls below a threshold.
C) Deploy a separate classifier model trained on historical tickets to predict escalation need.
D) Implement sentiment analysis to detect customer frustration levels and auto-escalate on high negative sentiment.

**Answer: A** — Explicit criteria with few-shot examples directly addresses the root cause: unclear decision boundaries. B fails because LLM self-reported confidence is poorly calibrated. C is over-engineered — prompt optimisation hasn't been tried. D solves a different problem; sentiment doesn't correlate with case complexity.

---

## Scenario: Code Generation with Claude Code

### Q4 — Slash command location

You want a custom `/review` slash command available to every developer when they clone or pull the repository. Where should you create it?

**A) In the `.claude/commands/` directory in the project repository.**
B) In `~/.claude/commands/` in each developer's home directory.
C) In the `CLAUDE.md` file at the project root.
D) In a `.claude/config.json` file with a `commands` array.

**Answer: A** — Project-scoped commands in `.claude/commands/` are version-controlled and automatically available to all developers. B is for personal commands not shared via version control. C is for project instructions, not command definitions. D describes a configuration mechanism that doesn't exist in Claude Code.

---

### Q5 — Plan mode vs direct execution

You are restructuring a monolithic application into microservices — changes across dozens of files, decisions about service boundaries and module dependencies. Which approach?

**A) Enter plan mode to explore the codebase, understand dependencies, and design an implementation approach before making changes.**
B) Start with direct execution and make changes incrementally, letting implementation reveal natural service boundaries.
C) Use direct execution with comprehensive upfront instructions detailing exactly how each service should be structured.
D) Begin in direct execution mode and only switch to plan mode if you encounter unexpected complexity.

**Answer: A** — Plan mode is designed for complex tasks with large-scale changes, multiple valid approaches, and architectural decisions — exactly what monolith-to-microservices requires. B risks costly rework. C assumes you know the right structure without exploring. D ignores that complexity is already stated in the requirements.

---

### Q6 — Path-specific rules vs CLAUDE.md hierarchy

Codebase has different conventions per area. Test files are spread throughout (e.g., `Button.test.tsx` next to `Button.tsx`). Most maintainable way to ensure correct conventions are applied for all test files regardless of location?

**A) Create rule files in `.claude/rules/` with YAML frontmatter specifying glob patterns to conditionally apply conventions based on file paths.**
B) Consolidate all conventions in the root CLAUDE.md under headers, relying on Claude to infer which section applies.
C) Create skills in `.claude/skills/` for each code type that include the relevant conventions.
D) Place a separate CLAUDE.md file in each subdirectory containing that area's conventions.

**Answer: A** — `.claude/rules/` with glob patterns (e.g., `**/*.test.tsx`) applies conventions based on file paths regardless of directory location — essential for files spread throughout. B relies on inference, not explicit matching. C requires manual skill invocation or Claude choosing to load them. D can't handle files spread across many directories since CLAUDE.md files are directory-bound.

---

## Scenario: Multi-Agent Research System

### Q7 — Coordinator task decomposition

System runs successfully on topic "impact of AI on creative industries." Each subagent completes correctly. But final reports cover only visual arts — missing music, writing, film production. Coordinator logs show it decomposed to: "AI in digital art creation," "AI in graphic design," "AI in photography." Root cause?

A) The synthesis agent lacks instructions for identifying coverage gaps.
**B) The coordinator agent's task decomposition is too narrow, resulting in subagent assignments that don't cover all relevant domains.**
C) The web search agent's queries are not comprehensive enough.
D) The document analysis agent is filtering out non-visual creative industry sources.

**Answer: B** — The coordinator's logs reveal the root cause directly: it decomposed "creative industries" into only visual arts subtasks. The subagents executed their assigned tasks correctly — the problem is what they were assigned. A, C, and D incorrectly blame downstream agents that are working correctly within their assigned scope.

---

### Q8 — Error propagation

The web search subagent times out. Which error propagation approach best enables intelligent coordinator recovery?

**A) Return structured error context to the coordinator including the failure type, the attempted query, any partial results, and potential alternative approaches.**
B) Implement automatic retry with exponential backoff within the subagent, returning generic "search unavailable" only after all retries are exhausted.
C) Catch the timeout within the subagent and return an empty result set marked as successful.
D) Propagate the timeout exception directly to a top-level handler that terminates the entire workflow.

**Answer: A** — Structured error context gives the coordinator what it needs to make intelligent recovery decisions. B's generic status hides valuable context. C suppresses the error by marking failure as success — prevents recovery and risks incomplete research. D terminates the entire workflow unnecessarily.

---

### Q9 — Scoped cross-role tools

Synthesis agent frequently needs to verify specific claims. Currently each verification requires 2-3 coordinator round trips (+40% latency). 85% are simple fact-checks; 15% require deeper investigation. Most effective approach?

**A) Give the synthesis agent a scoped `verify_fact` tool for simple lookups, while complex verifications continue delegating to the web search agent through the coordinator.**
B) Have the synthesis agent accumulate all verification needs and return them as a batch to the coordinator at the end of its pass.
C) Give the synthesis agent access to all web search tools so it can handle any verification directly.
D) Have the web search agent proactively cache extra context around each source during initial research.

**Answer: A** — Applies the principle of least privilege: gives synthesis agent only what it needs for the 85% common case, preserving the existing coordination pattern for complex cases. B's batching creates blocking dependencies since synthesis steps may depend on earlier verified facts. C over-provisions the synthesis agent. D relies on speculative caching.

---

## Scenario: Claude Code for Continuous Integration

### Q10 — Non-interactive mode

Your pipeline runs `claude "Analyze this pull request for security issues"` but the job hangs waiting for interactive input. Correct approach?

**A) Add the `-p` flag: `claude -p "Analyze this pull request for security issues"`**
B) Set environment variable `CLAUDE_HEADLESS=true` before running.
C) Redirect stdin from /dev/null: `claude "Analyze..." < /dev/null`
D) Add the `--batch` flag: `claude --batch "Analyze..."`

**Answer: A** — The `-p` (or `--print`) flag is the documented way to run Claude Code in non-interactive mode. It processes the prompt, outputs to stdout, and exits. B and D reference non-existent features. C is a Unix workaround that doesn't properly address Claude Code's command syntax.

---

### Q11 — Message Batches API appropriateness

Team wants to reduce API costs. Currently real-time calls power: (1) blocking pre-merge checks, and (2) overnight technical debt reports. Manager proposes switching both to Message Batches API for 50% cost savings. How should you evaluate?

**A) Use batch processing for the technical debt reports only; keep real-time calls for pre-merge checks.**
B) Switch both to batch processing with status polling to check for completion.
C) Keep real-time calls for both to avoid batch result ordering issues.
D) Switch both to batch with a timeout fallback to real-time if batches take too long.

**Answer: A** — Batch API has up to 24-hour processing with no guaranteed latency SLA — unsuitable for blocking pre-merge checks where developers wait. Ideal for overnight jobs like technical debt reports. B is wrong because "often faster" isn't acceptable for blocking workflows. C reflects a misconception — batch results can be correlated using `custom_id` fields. D adds unnecessary complexity.

---

### Q12 — Multi-pass review architecture

A PR modifies 14 files. Single-pass review produces: inconsistent depth, obvious bugs missed, contradictory feedback (flagging a pattern as problematic in one file while approving identical code elsewhere). How to restructure?

**A) Split into focused passes: analyse each file individually for local issues, then run a separate integration-focused pass examining cross-file data flow.**
B) Require developers to split large PRs into smaller submissions of 3-4 files before automated review runs.
C) Switch to a higher-tier model with a larger context window to give all 14 files adequate attention in one pass.
D) Run three independent review passes on the full PR and only flag issues that appear in at least two of three runs.

**Answer: A** — Splitting reviews into focused passes directly addresses attention dilution. File-by-file analysis ensures consistent depth; a separate integration pass catches cross-file issues. B shifts burden to developers without improving the system. C misunderstands that larger context windows don't solve attention quality issues. D would suppress detection of real bugs by requiring consensus on issues that may only be caught intermittently.
