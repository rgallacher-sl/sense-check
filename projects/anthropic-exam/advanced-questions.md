# Advanced Practice Questions

20 questions generated to match or exceed the difficulty of official CCA-F sample questions. Each is scenario-grounded with plausible distractors. Covers all five exam domains across all six exam scenarios.

---

## Scenario: Structured Data Extraction

### Q1 — Targeted schema descriptions for failing fields

You're extracting structured data from 8,000 legal contracts using a 22-field JSON schema. Testing shows 19/22 fields extract correctly. The three failing fields are: `governing_law` (sometimes extracted as a full sentence instead of a state name), `limitation_of_liability` (a dollar amount appearing in multiple clauses — wrong clause selected 40% of the time), and `auto_renewal_period` (inconsistent format: "30 days", "30", or null). Most effective intervention?

A) Add a regex pattern and canonical example to all 22 fields in the schema description
**B) Add field-level descriptions with format constraints and a canonical example for each of the three failing fields only.**
C) Switch to a two-pass approach: extract all fields in pass 1, then reformat the three problematic fields in pass 2
D) Add 3–5 complete contract examples with correct JSON output for all 22 fields

**Answer: B** — Targeted field descriptions fix the root cause (ambiguous format signal) for the failing fields without wasting tokens on the 19 already-working fields. C adds API call cost for a problem solvable by better schema design. D helps but adds significant context regardless of which fields need it. A is the same intervention applied too broadly — over-engineering a narrow problem.

---

### Q2 — Distinguishing failure types in batch extraction

You run nightly extraction of 5,000 invoices via the Message Batches API. Results: 4,700 successful, 180 returned malformed JSON despite using `response_format: {type: "json_object"}`, 120 failed with `overloaded_error`. Most operationally correct approach for the next run?

A) Retry all 300 failures with synchronous calls to get same-day results
B) Re-queue all 300 failures in a new batch immediately
**C) Re-queue the 120 `overloaded_error` failures in a new batch; inspect a sample of the 180 malformed JSON responses to diagnose whether a schema or prompt issue needs fixing before retrying.**
D) Increase `max_tokens` for all retries to prevent truncation causing malformed JSON

**Answer: C** — `overloaded_error` is a transient infrastructure failure — retry directly. Malformed JSON despite `json_object` mode signals a schema or prompt problem; blindly retrying will reproduce the same failures. Diagnosing a sample first determines the right fix. A switches API mode unnecessarily for a batch workload. D misdiagnoses the cause of malformed JSON.

---

### Q3 — Prompt caching strategy for high-volume extraction

You're extracting data from 10,000 legal contracts. Each API call consists of: a 2,000-token system prompt with schema and instructions (identical across all calls), 50–100 tokens of per-contract preamble (slightly variable), and 3,000–8,000 tokens of contract text (unique per contract). API costs are the primary constraint. What caching strategy gives the best cost reduction?

A) Cache the per-contract preamble since it's the most structurally repetitive element
**B) Mark the system prompt with a cache breakpoint so it's served from cache on all 10,000 calls after the first.**
C) Cache both the system prompt and the first 1,000 tokens of each contract since legal contracts often share standard boilerplate openings
D) Use the Message Batches API instead — it provides a guaranteed 50% cost reduction

**Answer: B** — The 2,000-token system prompt is 100% identical across all calls — caching it achieves maximum reuse at minimum complexity. A (preamble caching) is short and variable; savings are marginal. C is operationally complex and cache hits on contract openings are unreliable across diverse contracts. D (batch API) and prompt caching solve different problems and are compatible — if forced to choose one, caching the large shared system prompt gives the best per-call cost reduction.

---

### Q4 — Handling partial extraction with schema design

You're extracting 8 fields from 10,000 insurance claims. Your schema marks all 8 as required. In testing, ~12% of claims return HTTP 400 errors because some fields are genuinely absent from those claims. You currently mark these as failures. What schema change best balances extraction completeness with reliability?

A) Remove all required field constraints and treat every field as optional
**B) Make the 8 fields optional in the schema but add an `extraction_status` enum (`complete`, `partial`, `failed`) and a `missing_fields` array, allowing valid structured output even when source data is incomplete.**
C) Split into two schemas — one strict for complete claims, one lenient for partial — with a routing step
D) Keep required fields but add `null` to each field's type union

**Answer: B** — Adding status and missing_fields fields preserves structured output for all claims while propagating completeness signal downstream. Partial claims can be handled differently from complete ones without failing. A (all optional) loses the signal about what was expected vs. absent. C adds routing complexity for a problem solvable in one schema. D allows null but conflates "field was present and null" with "field was absent."

---

## Scenario: Multi-Agent Research System

### Q5 — Prompt caching for repeated coordinator calls

Your multi-agent research coordinator makes ~200 API calls per research session. The coordinator's system prompt is 1,800 tokens. Each orchestration call adds ~200 tokens of instruction context. Over a session, prompt tokens account for 78% of total cost. Most effective cost optimization?

A) Compress the coordinator's system prompt to under 500 tokens by removing examples
**B) Apply prompt caching to the coordinator's system prompt with the cache breakpoint placed at the end of static content, before any dynamic task context.**
C) Switch the coordinator to the Message Batches API for all subagent orchestration calls
D) Reduce subagent calls by having the coordinator handle simple tasks directly

**Answer: B** — Prompt caching eliminates write cost for the 1,800-token system prompt on every call after the first. Placing the breakpoint at the end of static content before dynamic context ensures maximum cache hit rate. A degrades coordinator quality to save cost. C is incompatible with iterative orchestration — the coordinator must process each subagent result before spawning the next. D changes architecture without addressing the prompt token cost.

---

### Q6 — Parallel vs sequential subagent spawning with dependencies

Your research coordinator spawns four subagents: (1) recent news search, (2) academic paper retrieval, (3) company financial data lookup, (4) regulatory filing search. Subagents 3 and 4 both require a company identifier that must first be resolved by a preliminary `resolve_company_id` call. Optimal spawning strategy?

A) Spawn all 4 subagents in parallel immediately; pass the company identifier once resolved
**B) Spawn subagents 1 and 2 immediately in parallel; call `resolve_company_id`; then spawn subagents 3 and 4 in parallel once the identifier is available.**
C) Run all operations sequentially to ensure the coordinator has full context before each spawn decision
D) Spawn all 4 in parallel and have subagents 3 and 4 call `resolve_company_id` themselves internally

**Answer: B** — Subagents 1 and 2 have no dependency on the identifier and can run immediately, reducing total latency. Subagents 3 and 4 must wait for it — spawning them after the resolve call is correct. A fails because subagents 3 and 4 need the identifier before they can do meaningful work. C is unnecessarily sequential. D moves identifier resolution into subagents, creating redundant calls and violating least-privilege.

---

### Q7 — Cross-session memory for a multi-user system

Your research system serves 50 analysts running multiple sessions daily. After 3 months, analysts report: (1) the system re-researches topics covered last week, (2) contradictory conclusions appear across sessions on the same topic, (3) no institutional knowledge accumulates. Architectural addition that most directly addresses all three?

A) Increase the context window to allow more prior session context to be included
**B) Add a persistent knowledge store that the coordinator queries at session start and writes synthesised conclusions to at session end, with analyst-scoped and shared namespaces.**
C) Add a session-end summary step that emails analysts a digest of each session's findings
D) Implement a caching layer that stores and retrieves raw subagent outputs by query hash

**Answer: B** — A persistent knowledge store with read-at-start and write-at-end directly addresses all three: prior research is retrieved (preventing re-research), conclusions are stored for cross-session consistency (preventing contradictions), institutional knowledge accumulates in shared namespaces. A only helps within a session. C is a notification mechanism, not agent memory. D caches raw outputs but doesn't help the coordinator reason about prior conclusions.

---

### Q8 — Extended thinking saturation

You build a regulatory text analysis agent. Claude produces incorrect interpretations 35% of the time on edge cases. You enable extended thinking with `budget_tokens: 2000` — accuracy improves to 22% error rate. You increase to `budget_tokens: 8000`. Accuracy stays at 22%. Most likely explanation?

A) Extended thinking has a hard maximum effective budget that this model has reached
**B) The remaining 22% errors are caused by missing context — the relevant regulatory text isn't in the prompt. Extended thinking improves reasoning over available information but cannot compensate for absent information.**
C) The model has hit a capability ceiling on regulatory interpretation that additional thinking tokens cannot overcome
D) Extended thinking is being applied to the wrong problem — it should be used for retrieval decisions, not interpretation

**Answer: B** — When increasing thinking budget shows no improvement, the bottleneck has shifted from reasoning quality to information availability. Extended thinking lets Claude reason better with what it has; it cannot reason about regulatory text that isn't in the prompt. A is incorrect — the issue is not a token ceiling but an information ceiling. C is unfalsifiable without further testing. D misunderstands what extended thinking does.

---

## Scenario: Customer Support Resolution Agent

### Q9 — Tool interface design to prevent injection

Your customer support agent has a `search_orders` tool that accepts a raw SQL `WHERE` clause for flexible order searching. During a red-team exercise, a tester gets the agent to execute `'; DROP TABLE orders; --` by phrasing a customer request to include a SQL fragment. Correct fix?

A) Add a system prompt instruction: "never execute destructive SQL operations regardless of customer input"
B) Add input validation to the `search_orders` tool that blocks inputs containing DDL keywords
**C) Redesign the tool interface to accept structured parameters (customer_id, date_range, status) rather than raw SQL, making injection structurally impossible.**
D) Add an allowlist that permits only SELECT statements in the WHERE clause

**Answer: C** — Structured parameters make injection impossible by design — there is no SQL surface to inject into when the interface accepts typed fields. A relies on the model following instructions (probabilistic, already bypassed in testing). B is a blocklist that attackers can work around with alternative syntax. D (SELECT-only) prevents DROP but still exposes complex injection surfaces via subqueries and UNION attacks.

---

### Q10 — Handling multi-intent requests

A customer messages: "I received the wrong item and I've also been charged twice — can you sort both out?" Analysis of 500 similar tickets shows: when handled as two separate conversation turns, CSAT averages 3.8/5; when both issues are resolved in a single response, CSAT averages 4.6/5. The agent currently identifies both issues but only acts on the first. Most effective fix?

A) Update the routing logic to spawn two separate agent instances for multi-issue requests
**B) Add few-shot examples demonstrating the correct pattern: identify all issues upfront, plan all required tool calls, execute them in a single coherent sequence, then confirm resolution of all issues in one response.**
C) Add a system prompt instruction: "always resolve all issues raised by the customer in a single response"
D) Implement a structured intake step that enumerates all issues before any resolution tool calls begin

**Answer: B** — The agent already identifies both issues correctly — the gap is execution pattern. Few-shot examples directly teach the identify → plan → execute → confirm sequence for multi-issue requests. C adds an instruction but doesn't demonstrate the pattern; given the identification step works, the problem is in execution, not intent detection. A over-engineers a prompt-solvable problem. D adds a step but doesn't fix the execution gap.

---

### Q11 — LLM self-reported confidence as an escalation signal

Your agent self-reports a confidence score (1–10) before deciding whether to escalate. In production: when it reports 9–10 confidence, human review finds it is actually wrong 22% of the time. When it reports 1–4 confidence, it is actually correct 67% of the time. Operators want to use confidence scores to gate escalation. Most accurate characterisation of the problem?

A) The threshold should be adjusted — confidence below 8 should trigger escalation to correct for overconfidence
**B) LLM self-reported confidence is poorly calibrated and should not be used as a reliable escalation gate; replace with observable behavioural signals such as tool call count, detected policy gaps, or explicit ambiguity markers.**
C) The model's confidence is inverted — scores of 1–4 should be treated as high confidence and 9–10 as low confidence
D) Add calibration examples to the system prompt showing cases where the agent was confident but wrong

**Answer: B** — The data shows self-reported confidence scores correlate poorly with actual correctness in both directions — a known property of LLMs. The correct response is to replace the unreliable signal with observable behavioural signals that are more predictive of error risk. A treats a signal quality problem as a threshold problem. C mischaracterises the issue as a systematic inversion. D attempts to calibrate what research shows is difficult to reliably fix.

---

### Q12 — Contrastive few-shot examples for classification

You're classifying customer complaints into 12 categories with 89% accuracy (5 examples per category, 60 total). Target is 95%. Your confusion matrix shows errors are concentrated in 3 pairs of similar categories; general examples aren't improving accuracy further. Most targeted intervention?

A) Increase examples to 10 per category to give Claude more patterns to learn from
**B) Add contrastive examples for each of the 3 confusable pairs — showing side-by-side cases that differ by the key discriminating feature, explicitly labelling which category each belongs to and why.**
C) Switch to chain-of-thought requiring Claude to reason about category choice before classifying
D) Replace few-shot classification with fine-tuning on labelled examples

**Answer: B** — Contrastive examples directly address the root cause: the model can't reliably distinguish between the confusable pairs. Showing what makes a similar-looking complaint belong to category A vs B teaches the discriminating features precisely. A increases examples across all categories indiscriminately — wasteful when errors are concentrated in 3 pairs. C may help but adds latency across all 12 categories for a problem concentrated in 3. D is significant infrastructure investment for a narrow problem.

---

## Scenario: Developer Productivity Tools

### Q13 — Pre-commit hook scoping

Your team uses a `pre-commit-check.py` hook that runs the full test suite before every commit. The hook takes 4 minutes. Developers report that for trivial changes (typos, comment edits, `.json` config files) the wait is causing them to bypass the hook with `--no-verify`. Most appropriate fix?

A) Remove the pre-commit hook and rely on CI to catch test failures
**B) Add logic to the hook that inspects the changed file extensions and skips the test suite when only non-code files are modified, running tests only when source files change.**
C) Replace the pre-commit hook with a post-commit hook to eliminate the blocking wait
D) Implement a faster "smoke test" mode that runs a subset of tests for any commit

**Answer: B** — Selectively skipping tests for non-code changes addresses the root cause — tests don't apply to those changes — while preserving the quality gate for code changes. A eliminates a meaningful safety check. C (post-commit) doesn't prevent broken commits from entering history. D still runs tests on trivial changes unnecessarily — the issue is that the hook should not apply to those changes at all.

---

### Q14 — Mandatory context gathering for modification tasks

Your developer productivity agent performs well on greenfield tasks but produces inconsistent output for code modification: it sometimes refactors adjacent functions, misses type constraint implications, and generates changes incompatible with callers in other files. The agent has `read_file` and `search_codebase` tools but uses them reactively — only when it encounters an unrecognised reference. Most effective architectural fix?

A) Add a system prompt instruction: "before modifying any function, read all files in the same module"
**B) Add a mandatory pre-modification research phase: before any code change, the agent must call `search_codebase` to find the function's callers and read the type signatures of all parameters and return values.**
C) Add few-shot examples showing the agent reading relevant context before making changes
D) Add a post-modification validation pass that checks changes don't break any callers

**Answer: B** — A mandatory research phase ensures the agent always has caller context and type information before modifying — the missing context that causes inconsistency. This is a structural constraint, not reliance on the agent choosing to gather context. A is too broad (full module reads are wasteful and may not get the right context). C helps establish patterns but doesn't guarantee context is always gathered. D detects problems after they occur rather than preventing them.

---

### Q15 — MCP tool granularity for IDE integration

You're designing an MCP server for IDE integration. A colleague proposes a single `execute_ide_action` tool with an `action_type` enum ("rename", "find_references", "extract_method", "run_tests", "git_commit") and a flexible `parameters` object. You propose separate dedicated tools for each action. Which principle most strongly supports separate tools?

A) Separate tools enable independent rate limiting and monitoring per action type
**B) Tool name and description are the primary signals the model uses for tool selection; a polymorphic tool with an opaque enum discriminator collapses all semantic signal into one shared description, reducing dispatch reliability compared to dedicated tools with targeted descriptions.**
C) Separate tools allow the MCP client to grant or revoke permissions for individual actions independently
D) A single tool with complex union parameter validation is harder to maintain than separate focused tools

**Answer: B** — The model uses tool name, description, and parameter schema to select the right tool. Dedicated tools give each action its own targeted description and schema, making selection reliable. A polymorphic tool forces the model to infer dispatch from examples rather than descriptions, reducing reliability. C (permission granularity) and A (monitoring) are valid considerations but not the core tool design principle. D is a software engineering concern, not the primary argument.

---

### Q16 — LLM-as-judge length bias

Your agent generates code. You use a Claude judge to score each output 1–5 on correctness, readability, and efficiency. Judge scores correlate with human ratings at r=0.71 overall. You notice the judge consistently assigns higher scores to longer responses regardless of quality. Most appropriate response?

A) Add a length normalisation step that divides each score by response length
**B) Add an explicit instruction to the judge prompt: "do not let response length influence your scores; evaluate correctness, readability, and efficiency independently of response length" — then re-validate correlation.**
C) Switch to a comparative format (A is better/equal/worse than B) to reduce absolute scoring biases
D) Replace the LLM judge with rule-based metrics (cyclomatic complexity, coverage, lint score)

**Answer: B** — Length bias in LLM judges is a documented, correctable bias. The primary intervention is explicit instruction to evaluate independently of length, followed by re-validation to measure whether the bias was corrected. C (comparative evaluation) is a valid alternative that can reduce certain biases but adds pairing complexity. A (length normalisation) is a post-hoc correction that doesn't fix the judge's reasoning process. D abandons the LLM judge before attempting the standard fix.

---

## Scenario: Claude Code for Continuous Integration

### Q17 — Least-privilege tool configuration for CI agents

Your CI agent performs PR reviews and currently has: `read_file`, `run_tests`, `write_file`, `git_commit`, `send_slack_message`, `deploy_to_staging`. During a red-team exercise, a crafted test file caused the agent to write files outside review scope and trigger a staging deployment. Most appropriate fix?

A) Add a system prompt instruction: "only use tools necessary for code review; do not deploy or commit during PR review"
**B) Restrict the agent's `allowed-tools` configuration to only `read_file` and `run_tests` for PR review tasks; remove write, commit, deploy, and notification tools from this agent's tool list.**
C) Add a confirmation prompt before the agent uses any write or deploy tools
D) Implement input sanitisation that strips potentially dangerous instructions from PR content before passing to the agent

**Answer: B** — Removing unnecessary tools makes misuse structurally impossible — the agent cannot deploy or write files if those tools aren't available. This is least-privilege applied at the tool level. A relies on the model following instructions, which the red-team exercise already demonstrated can be bypassed. C adds friction but does not prevent the action. D is incomplete — exhaustively sanitising all injection vectors in PR content is not reliable.

---

### Q18 — System prompt structure for long instructions

You have a 4,000-token agent system prompt. In testing: safety guidelines (defined early in the prompt) are correctly applied in 97% of cases. Task-specific formatting rules (defined in the final third of the prompt) are ignored in 31% of cases. Edge case handling (described in the middle third) is inconsistently applied. What structural change most directly addresses the ignored formatting rules?

A) Move all formatting rules into a separate user message so they arrive closer to the task
**B) Restructure the system prompt to place formatting rules immediately after role and context, before the longer middle section — ensuring critical task-specific instructions are in a high-attention position rather than buried after a long middle section.**
C) Add a "key rules" summary section at the very end of the system prompt repeating the most critical formatting instructions
D) Split the system prompt: keep role and safety in the system turn, inject formatting rules and edge cases in the first user turn

**Answer: B** — Content in the middle and late sections of a long prompt receives less reliable attention (lost-in-the-middle effect). Formatting rules placed near the beginning — after role/context but before the long middle section — are much more reliably applied. C (end summary) uses recency effect but doesn't fix the structural cause of the middle-section inconsistency. A (user message) may help but changes the prompt architecture significantly. D splits responsibility in a way that may cause formatting rules to conflict with system-turn safety guidelines.

---

### Q19 — Structured output enforcement for downstream pipeline integration

Your CI pipeline runs Claude Code reviews and pipes output to a downstream tool that posts inline PR comments via the GitHub API. The downstream tool expects JSON with fields: `file_path`, `line_number`, `severity` (critical/major/minor), `description`, `suggested_fix`. The pipeline breaks ~15% of the time because Claude includes narrative paragraphs around the JSON. Most reliable fix?

A) Add post-processing that extracts JSON from Claude's output using regex
B) Add a system prompt instruction: "output only valid JSON, no surrounding text"
**C) Use `--output-format json` with `--json-schema` specifying the required schema to enforce structured output at the CLI level.**
D) Add a retry mechanism that re-runs the review when JSON parsing fails

**Answer: C** — CLI-level structured output enforcement guarantees well-formed JSON matching the schema on every run, eliminating parsing failures. B (system prompt instructions) doesn't guarantee compliance — that's why the 15% failure rate exists. A (regex extraction) is fragile and can fail when Claude embeds the JSON inside a code block or changes the surrounding text. D reduces failures but doesn't fix the root cause and adds latency.

---

### Q20 — Incremental review to avoid duplicate findings

A PR modifies 14 files. After initial review identifies 12 findings, the developer pushes 3 commits addressing the issues. Re-running the full review produces 8 findings — 5 of which are on code already confirmed as fixed in the new commits. The pipeline doesn't track which findings were previously surfaced. Best fix?

A) Run the review only on changed files (git diff) to avoid re-analysing previously reviewed code
B) Implement a finding ID system to deduplicate findings across review runs in the downstream tool
C) Use git diff to provide Claude only with changed lines since the last review
**D) Include the previous review's findings in the context and instruct Claude to report only new issues or findings that remain unresolved in the current code.**
 
**Answer: D** — Including prior findings lets Claude distinguish new problems from already-addressed ones, preserving thoroughness while eliminating redundant feedback on fixed code. A and C are diff-only approaches that may miss issues introduced by the interaction between new and existing code. B deduplicates after the fact but doesn't stop Claude from re-generating the same findings — it fixes the symptom, not the cause.
