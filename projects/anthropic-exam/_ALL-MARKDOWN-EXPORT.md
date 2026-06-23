# Anthropic Exam — Combined Markdown Export

_All .md files in projects/anthropic-exam/, concatenated. HTML and .excalidraw excluded. Generated 2026-06-22._

## Contents
- advanced-questions.md
- api-course-notes.md
- cheat-sheet.md
- claude-code-in-action-notes.md
- claude-config-filesystem-and-frontmatter-reference.md
- course-tips-and-gotchas.md
- domain-1-agentic-architecture.md
- domain-2-tool-design-mcp.md
- domain-3-claude-code.md
- domain-4-prompt-engineering.md
- domain-5-context-management.md
- exam-guide-scenarios.md
- mcp-course-notes.md
- plain-english-explainers.md
- practical-test-questions.md
- practice-exam-questions.md
- sample-questions.md
- spec.md



<!-- ======================================================= -->
# ===== FILE: advanced-questions.md =====
<!-- ======================================================= -->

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



<!-- ======================================================= -->
# ===== FILE: api-course-notes.md =====
<!-- ======================================================= -->

# API Course Notes (Building with the Claude API)

Supplementary study material from the prerequisite API course. Covers implementation-level detail behind the exam domain concepts. Cross-reference with domain files for exam-oriented framing.

---

## Models

| Model | Priority | Trade-off |
|---|---|---|
| Opus | Highest intelligence, complex multi-step tasks | Highest cost + latency |
| Sonnet | Balanced intelligence, speed, cost | Best default choice |
| Haiku | Fastest, cheapest, high-volume real-time use | No reasoning capabilities |

Use multiple models in the same application based on task type (e.g., Haiku for dataset generation, Sonnet/Opus for final responses).

---

## API request structure

```python
client.messages.create(
    model="claude-...",
    max_tokens=1000,        # safety ceiling, not target length
    system="...",           # optional system prompt
    messages=[{"role": "user", "content": "..."}]
)
```

- **`stop_reason`** — why the model stopped: `"end_turn"` (natural end) or `"tool_use"` (wants to call a tool)
- Response text: `message.content[0].text`

---

## Multi-turn conversations

The API stores **no state**. Each request is independent. To maintain context:
1. Keep a `messages` list in your code
2. Append every user + assistant turn to it
3. Send the **complete history** with each follow-up request

---

## System prompts

- Passed as a plain string via the `system` keyword argument
- Sets *how* Claude responds, not *what* it responds to
- Assign a role + behavioural instructions (e.g., "You are a patient math tutor — give hints, not answers")

---

## Temperature

| Value | Use when |
|---|---|
| Near 0 | Extraction, factual tasks, consistency required |
| Near 1 | Creative tasks — brainstorming, writing, marketing copy |

Temperature shifts the probability distribution of token selection. It does not guarantee different outputs at higher values — it increases the probability.

---

## Output control

### Pre-filling assistant messages
Add an assistant message at the end of the messages list to steer the response. Claude continues from the exact end of the pre-fill. Stitch pre-fill + generated output together in final display.

### Stop sequences
Pass a `stop_sequences` list. Claude halts when it generates the specified string; the string itself is not included in output.

### Structured data via prefilling (simple approach)
```
User: "Return JSON for..."
Assistant prefill: "```json"
Stop sequence: "```"
```
Strips markdown wrapping; returns raw structured output. Works for any structured type (JSON, Python, regex).

---

## Tool use

### Flow
1. Send request with tool schemas + user message
2. Claude returns `stop_reason = "tool_use"` with a `tool_use` block (name + input)
3. Execute the function; wrap result in a `tool_result` block
4. Send follow-up with full history including the tool result
5. Claude processes result and continues (may call more tools or return `end_turn`)

### Tool schema structure
```json
{
  "name": "function_name",
  "description": "3-4 sentences: what it does, when to use it, what it returns",
  "input_schema": { ...JSON schema of function arguments... }
}
```
Description quality is the primary mechanism for correct tool selection.

### Tool result block
```python
{
  "type": "tool_result",
  "tool_use_id": "<id from the tool_use block>",
  "content": "<string output>",
  "is_error": False
}
```
- `tool_use_id` links result to the originating request (critical for parallel tool calls)
- `is_error: True` + error message string in `content` — Claude can retry with corrected parameters
- Tool results go in a **user** message, not assistant

### Multi-turn tool loop
```python
while response.stop_reason == "tool_use":
    # execute tools, build tool_result blocks
    # append assistant response + tool results to messages
    response = client.messages.create(...)
```

### tool_choice
| Value | Behaviour |
|---|---|
| `"auto"` | Model may use a tool or return text |
| `"any"` | Model must call a tool (chooses which) |
| `{"type": "tool", "name": "..."}` | Model must call this specific tool |

### Structured data via tool_use (reliable approach)
Force a named tool with `tool_choice = {"type": "tool", "name": "..."}`. Extract structured data from `response.content[0].input`. More reliable than prefilling but more setup required. No need to send a tool result back — just extract the input.

---

## Batch processing (Message Batches API)

- **50% cost savings**, processing window up to **24 hours** (no latency SLA)
- Use `custom_id` fields to correlate requests with responses
- **Does NOT support multi-turn tool calling** within a single batch request
- Appropriate for: overnight reports, weekly audits, nightly test generation
- Not appropriate for: blocking workflows where a user/pipeline is waiting

---

## Prompt evaluation

Typical eval workflow:
1. Write initial prompt
2. Create evaluation dataset (hand-written or LLM-generated test cases)
3. Generate prompt variations (interpolate each test case into prompt template)
4. Get LLM responses
5. Grade responses (code-based or model-based graders)
6. Iterate on prompt; compare versions by average score

Grader types:
- **Code graders** — syntax validation (JSON parsing, AST parsing, regex compilation)
- **Model graders** — LLM evaluates quality; ask for strengths/weaknesses/reasoning + score to avoid middling defaults
- **Human graders** — most accurate but slow

Use `custom_id` equivalent (dataset index) to pair inputs with outputs. Use Haiku for dataset generation to reduce cost.

---

## Prompt engineering techniques

| Technique | When to use |
|---|---|
| Clear first line with action verb | Always — sets foundation for response |
| Attributes (output length, structure) | Almost always |
| Steps (reasoning process) | Complex tasks needing broader perspective |
| XML tags for sections | When interpolating large content blocks |
| Few-shot examples | When instructions alone produce inconsistent results |

XML tag naming: use descriptive names (`<sales_records>`, `<athlete_information>`) not generic ones (`<data>`).

Few-shot best practices: include reasoning explaining *why* the example output is ideal; place after main instructions; use your highest-scoring eval examples as templates.

---

## Streaming

- `client.messages.stream()` with `text_stream` for real-time display
- `stream.get_final_message()` to assemble complete message for storage
- Tool streaming adds `input_json_delta` events alongside standard `content_block_delta`
- **Fine-grained mode** (`fine_grained: True`): disables API-side JSON validation → immediate chunks, but client must handle invalid JSON

---

## RAG (Retrieval-Augmented Generation)

### When to use RAG vs full-document in prompt
| Approach | Use when |
|---|---|
| Full document in prompt | Document fits in context, quality > cost |
| RAG | Document too large, multiple documents, cost-sensitive |

### Chunking strategies
| Strategy | Best for |
|---|---|
| Size-based (with overlap) | Any document type; most common in production |
| Structure-based (headers/paragraphs) | Structured markdown/HTML |
| Semantic (NLP sentence grouping) | High accuracy, complex documents |

### Retrieval pipeline
1. Chunk document → generate embeddings → store in vector index
2. At query time: embed query → cosine similarity search → retrieve top-k chunks
3. Inject chunks into prompt as context

### Hybrid retrieval (better accuracy)
- **Vector search** (semantic): embedding similarity — good at intent matching
- **BM25 lexical search**: keyword frequency weighting — good at exact term matching
- Merge results with **Reciprocal Rank Fusion**: score = Σ 1/(rank + 1) across all indexes

### Reranking
After hybrid retrieval, pass candidates to an LLM to reorder by relevance. Increases accuracy, increases latency. Most valuable when initial retrieval misses nuanced query intent.

### Contextual retrieval
Before indexing, prepend LLM-generated context to each chunk explaining its relationship to the full document. Improves retrieval when chunks lose meaning out of context.

---

## Extended thinking

- Allocates a thinking budget (min 1024 tokens) before generating the final response
- Charged for thinking tokens; adds latency
- `max_tokens` must exceed thinking budget
- Use only when prompt optimisation has already been tried and accuracy is still insufficient
- Use eval pipeline to determine whether extended thinking is actually improving scores



<!-- ======================================================= -->
# ===== FILE: cheat-sheet.md =====
<!-- ======================================================= -->

# CCA-F Cheat Sheet
*Source: preporato.com/blog/claude-certified-architect-cheat-sheet-2026 — captured 2026-06-11*

## Core Exam Structure
- **Duration:** 120 minutes for 60 multiple-choice questions
- **Passing Score:** 720/1000
- **Scenario Format:** Choose 4 of 6 scenario-based sections
- **Exam Fee:** $99 USD with proctoring

## The Golden Rule
**Programmatic enforcement > prompt-based guidance.**

Solutions using hooks, gates, and schema validation consistently outrank those relying on prompts alone. This principle underlies the majority of correct answers across all five domains.

---

## Domain Breakdown & Weights

### Domain 1: Agentic Architecture (27%)
- Agentic loops terminate on `stop_reason = "end_turn"`, continue on `"tool_use"`
- Hub-and-spoke isolates subagent contexts; coordinators explicitly pass relevant findings
- Escalate on ambiguity or policy conflicts — never on frustration or low confidence scores
- Token budgets require programmatic hard stops at 100%, not self-termination

### Domain 2: Tool Design & MCP (18%)
- Tool descriptions (not names) drive selection accuracy
- Optimal range: 4–5 tools per agent; 18+ tools degrades performance significantly
- `tool_choice` with specific schema enforces structured output; `"auto"` allows flexibility
- Environment variables in `.mcp.json` prevent secret exposure

### Domain 3: Claude Code Configuration (20%)
- `.claude/CLAUDE.md` is project-level and version-controlled; `~/.claude/CLAUDE.md` is personal only
- Hooks in `settings.json` programmatically enforce compliance (`preToolUse`, `postToolUse`, `preCommit`)
- `-p` flag enables CI/CD headless mode; `--output-format json` for machine parsing
- Skills use `context: fork` for isolated execution

### Domain 4: Prompt Engineering (20%)
- Explicit criteria outperform vague guidance; testable thresholds replace sentiment-based decisions
- Few-shot examples teach format and reasoning — not tool ordering (requires programmatic gates)
- Schemas with nullable fields and `"unclear"` enums handle missing/ambiguous data gracefully
- Batch API provides 50% savings but no SLA; use for overnight processing, not user-blocking workflows

### Domain 5: Context Management (15%)
- Lost-in-the-middle effect requires extracting key facts to prompt beginning or splitting into focused passes
- Structured error responses enable recovery; silent empty results prevent retry attempts
- Stratified sampling by document type and field catches per-category failures masked by aggregate metrics
- Crash recovery uses manifest files with checkpoint state for resumption

---

## 7 Critical Anti-Patterns

| Anti-Pattern | Problem | Solution |
|---|---|---|
| Few-shot for tool ordering | Probabilistic, not enforced | Hooks or workflow gates |
| Confidence scores for escalation | Poorly calibrated | Deterministic policy thresholds |
| Batch API for user-facing workflows | No SLA (up to 24h delay) | Real-time API with streaming |
| Bigger context window | Doesn't fix lost-in-the-middle | Per-file focused passes |
| Silent empty results | Blocks recovery attempts | Structured error context + alternatives |
| All tools to all agents | 18+ tools degrade accuracy | Scope 4–5 tools per agent |
| Prompt-only JSON enforcement | Syntax errors still occur | Schema validation + retry loops |

---

## 5 Mental Models for Answer Evaluation

1. **Determinism Test:** Does this fail silently? → Needs programmatic enforcement.
2. **Isolation Principle:** Does every subagent need all this context? → Scope it down.
3. **Recovery Question:** Can the system self-recover at 3 AM? → Add error context and checkpoints.
4. **Attention Budget:** Is critical info buried in the middle? → Extract to beginning or split passes.
5. **Calibration Check:** Relying on Claude's self-assessment? → Replace with external validation.

---

## Configuration Quick Reference

### CLAUDE.md Hierarchy
| Level | Location | Scope |
|---|---|---|
| User-level | `~/.claude/CLAUDE.md` | Personal, not shared |
| Project-level | `.claude/CLAUDE.md` | Team standards, version-controlled |
| Directory-level | `subdirectory/CLAUDE.md` | Scoped rules for specific folders |

### Hooks (deterministic enforcement)
```
preToolUse:  Block dangerous operations before execution
postToolUse: Run linters or validation after tools complete
preCommit:   Enforce tests or secret scanning before git commits
```

---

## Critical Distinctions

| Concept A | Concept B | Differentiator |
|---|---|---|
| `stop_reason: end_turn` | `stop_reason: tool_use` | Done vs. continue loop |
| `tool_choice: any` | `tool_choice: auto` | Must call tool vs. may return text |
| Syntax errors | Semantic errors | Schema fixes first; human reviews second |
| Batch API | Real-time API | 50% cheaper, 24h vs. instant SLA |
| Hooks | CLAUDE.md | Deterministic vs. probabilistic |
| Stratified sampling | Random sampling | Per-type performance vs. aggregate masking |

---

## Exam Day Strategy

- **Minutes 0–10:** Review all 6 scenarios; choose your 4 strongest
- **Minutes 10–90:** Work scenarios (≤20 minutes each)
- **Minutes 90–110:** Standalone questions
- **Minutes 110–120:** Flag review only

**Watch for traps:** "Update the system prompt" answers, "increase context window" solutions, and confidence-score-based escalations are typically wrong when alternatives exist.



<!-- ======================================================= -->
# ===== FILE: claude-code-in-action-notes.md =====
<!-- ======================================================= -->

# Claude Code in Action — Course Notes

---

## What is a Coding Assistant?

A coding assistant uses a language model to write code and complete development tasks. The core loop: receive a task → gather context (read files, understand codebase) → formulate a plan → take action (edit files, run tests).

Language models only process text — they can't directly read files or run commands. **Tool use** bridges this gap: the model outputs a formatted action request, the assistant executes it, and results are sent back.

Claude's advantage: superior tool use — better at understanding what tools do and combining them for complex tasks, without sending your codebase to external servers.

---

## Adding Context

**`/init`** — analyzes your codebase and creates a `CLAUDE.md` file included in every request.

Three `CLAUDE.md` scopes:

| Scope | Description |
|---|---|
| **Project level** | Shared with team, committed to source control |
| **Local level** | Personal instructions, not committed |
| **Machine level** | Global, applies to all projects |

- **`#` symbol** — edits `CLAUDE.md` intelligently with natural language (memory mode)
- **`@` symbol** — mention specific files to include targeted context instead of letting Claude search

Rule: provide just enough relevant context. Too much irrelevant info degrades performance.

---

## Making Changes

- **Screenshot paste** — `Control-V` (not `Cmd-V`) pastes screenshots so Claude can see UI context
- **Plan Mode** — `Shift+Tab` twice. Claude researches more files and creates a detailed plan before acting. Best for **breadth** — multi-step tasks spanning the codebase.
- **Thinking Mode** — triggered by phrases like "Ultra think". Gives Claude an extended reasoning budget. Best for **depth** — tricky logic or debugging specific issues.
- Both modes consume additional tokens. They can be combined for complex tasks.

---

## Controlling Context

| Tool | What it does |
|------|-------------|
| **Escape** | Stops Claude mid-response to redirect |
| **Escape + `#`** | Stop Claude, add a memory to prevent repeated mistakes |
| **Double Escape** | Rewinds the conversation — jump back to an earlier message |
| **`/compact`** | Summarizes conversation history while preserving Claude's learned task knowledge |
| **`/clear`** | Deletes entire conversation history for a fresh start |

---

## Custom Commands

Commands live in `.claude/commands/`. The filename becomes the command name — `audit.md` creates `/audit`. Restart Claude Code after creating a command.

- Commands are markdown files with instructions for Claude to execute
- Use `$arguments` as a placeholder for runtime parameters
- Activated with `/commandname [optional args]`
- Can be project-scoped (`.claude/commands/`) or personal (`~/.claude/commands/`)

---

## Extending with MCP Servers

MCP servers add capabilities beyond code editing (e.g., browser control via Playwright).

```
claude mcp add [name] [start-command]
```

Auto-approve tool use by adding `MCP__[servername]` to `settings.local.json` allow array.

Practical example: Claude used Playwright to navigate localhost:3000, analyse styling, then automatically update generation prompts based on visual feedback — automated prompt refinement loop.

---

## GitHub Integration

Run `/install GitHub app` to set up. Two default actions are added:

1. **Mention support** — tag `@Claude` in issues/PRs to assign tasks
2. **PR review** — automatic code review on new pull requests

Actions are customizable via `.github/workflows/`. MCP servers can be integrated. All permissions must be explicitly listed — no shortcuts.

Example: integrated Playwright MCP server, dev server spun up before Claude runs, Claude visits app in browser, tests functionality, creates checklists.

---

## Hooks

Hooks run commands before or after Claude executes tools.

| Type | When | Can block? |
|------|------|-----------|
| **Pre-tool use** | Before tool execution | Yes (exit code 2) |
| **Post-tool use** | After tool execution | No |

**Hook data:** Hooks receive a JSON object via stdin with `tool_name` and input parameters.

**Exit codes:**
- `0` — allow the tool call
- `2` — block it (pre-tool use only); stderr output becomes feedback to Claude

**Config location:** Claude settings file (global/project/personal), with a matcher and a command.

### Implementing a hook (example: block `.env` reads)

Config in `.claude/settings.local.json`:
```json
{
  "preToolUse": [
    {
      "matcher": "read|grep",
      "command": "node ./hooks/read_hook.js"
    }
  ]
}
```

Hook script receives JSON via stdin: `session_id`, `tool_name`, `tool_input` (with `path`).

```js
// read_hook.js
const data = JSON.parse(await readStdin());
if (data.tool_input?.path?.includes('.env')) {
  console.error('Blocked: cannot read .env file');
  process.exit(2);
}
process.exit(0);
```

Must restart Claude Code after hook changes.

### Two high-value hooks

**TypeScript type checker (post-tool-use)**
- Runs `tsc --no-emit` after TS file edits
- Claude receives type errors and fixes call sites automatically
- Works for any typed language; use tests for untyped languages

**Duplicate code prevention (post-tool-use)**
- Monitors a watched directory (e.g., `queries/`)
- Launches a separate Claude SDK instance to compare new code against existing code
- Exits with code 2 + feedback if a duplicate is found
- Trade-off: extra time/cost vs. a cleaner codebase
- Recommendation: only watch critical directories

---

## The Claude Code SDK

Programmatic interface (CLI, TypeScript, Python) for integrating Claude Code into larger pipelines.

- Same tools as the terminal version
- **Default permissions: read-only** (files, directories, grep)
- **Write permissions** must be explicitly enabled via `options.allowTools` (e.g., `"edit"`)
- Output is the raw message-by-message conversation; the final message is Claude's response

Best suited for: helper commands, scripts, and hooks within existing projects. Shows raw conversation between local Claude Code and the language model.

---

## Key principles

- Claude Code is extensible — tool use quality directly impacts effectiveness
- Context management is critical — too much irrelevant info decreases performance
- Hooks create automated feedback loops that catch Claude Code weaknesses (type errors, code duplication)
- MCP servers enable complex multi-step workflows involving external systems
- Plan Mode = breadth; Thinking Mode = depth; combine for complex tasks



<!-- ======================================================= -->
# ===== FILE: claude-config-filesystem-and-frontmatter-reference.md =====
<!-- ======================================================= -->

# Claude config: filesystem layout & frontmatter reference

**Source:** Robert Pilling's CCA-F exam prep notes (shared 2026-06-22). Only the parts *not* already covered by the existing corpus are kept here — the domain 1–5 content is covered (more sharply) by [course-tips-and-gotchas.md](course-tips-and-gotchas.md), [cheat-sheet.md](cheat-sheet.md), and [domain-1](domain-1-agentic-architecture.md)–[domain-5](domain-5-context-management.md). This file captures the **technical reference** bits worth memorising for the exam.

---

## `.claude` filesystem layout

Local/personal preferences live in `~`; repo/project preferences live in the repo (same mental model as git or unix dotfiles).

```
~/
    .claude.json            # app state & UI prefs (personal MCP servers, /config, etc.)
    .claude/
        CLAUDE.md           # global instructions, loaded always
        settings.json       # personal settings (perms, hooks, env, etc.)
        keybindings.json    # /keybindings
        themes/*            # colourschemes
        projects/
            $project/memory/
                MEMORY.md   # toggle with /memory. Indexed and loaded each session.
                            #   First 200 lines OR 25KB (whichever comes first) is loaded.
                            #   Claude writes it itself.
                $topic.md   # read on demand; split out from MEMORY.md
        rules/              # see global docs
        skills/
            $skill/SKILL.md # invoked with /$skill
        commands/
            $command/COMMAND.md   # like skills but no supporting files
        output-styles/
        agents/
        workflows/
        agent-memory/
        plugins/            # cloned marketplaces, plugins, etc.

project/
    CLAUDE.md               # project instructions (can exist at any level of the hierarchy)
    .mcp.json               # [project only] project-scoped MCP servers; ${ENV_VAR} expanded
    .worktreeinclude        # [project only] gitignore'd files to copy into new worktrees (e.g. .env)
    .claude/
        settings.json       # permissions, hooks, statusLine, model, env, outputStyle
        settings.local.json # [project only] personal, local — DO NOT COMMIT
        rules/
            $rule.md        # loaded when its `paths:` frontmatter matches
        skills/
            $skill/
                SKILL.md    # invocable by Claude or user (/$skill $args)
                checklist.md
        commands/
            $command.md     # single-file skill ($ARGUMENTS / $0 / $1 ...); skills override
        output-styles/
            $topic.md       # /config → outputStyle := $topic
        agents/
            $agent.md       # fresh context window; `tools:` frontmatter; selectable with @
        workflows/
            $workflow.js    # called by Claude; spawns and coordinates subagents
        agent-memory/
            $agent/MEMORY.md
```

Key facts:
- `MEMORY.md`: first **200 lines or 25KB** (whichever first) is loaded each session; Claude maintains it.
- `.mcp.json` is **project-only and committed**; personal MCP servers go in `~/.claude.json`. `${ENV_VAR}` is expanded.
- `settings.local.json` is personal/local — never commit.
- Project config takes precedence over `~` config for skills/commands of the same name.

---

## Skill frontmatter (full field list)

```yaml
---
name: ...
description: ...
when_to_use: ...
argument-hint: <branch-or-path>   # shown during /-autocomplete
parallel: true
arguments: [a b c]                # $0 → $a, $1 → $b, ... (substituted in the markdown)
disable-model-invocation: true    # Claude can't auto-invoke; user-only
user-invocable: true              # set false to hide from the /-menu
allowed-tools: ...
disallowed-tools: ...
model: ...
effort: ...
context: fork                     # `fork` runs the skill in an isolated subagent
hooks: ...                        # scope hooks to this skill's lifecycle
paths: ...                        # limit when this skill activates
shell: sh                         # interpreter for !`command` and ```!...``` blocks
---
```

Invocation: `/abc "hi there" you` runs `abc/SKILL.md` (project takes precedence over `~`), with `$ARGUMENTS = ["hi there", "you"]` (shell-style parsing).

## Agent frontmatter

```yaml
---
name: xyz
description: ...
tools: Read, Grep, Glob
memory: project     # dedicated dir in .claude/agent-memory/
memory: local       # → .claude/agent-memory-local/
---
```

---

## Other technical points worth memorising

- **Tool differences:** Glob matches files **by name/path** (`*`, `**/`); Grep matches **file contents** (regex). Traverse a codebase Grep → Read (read only the hits, not the whole tree); Grep for a function's exported name, then Grep usages.
- **CLI args to know:** `-p` / `--print` (headless/non-interactive), `--append-system-prompt` vs `--system-prompt`, `--output-format json`, `--json-schema <path>`, `--allowedTools`.
- **Cache:** know how cache breakpoints and expiration interact with overnight batch jobs.
- **Possible exam topics not always in domain notes:** model families (Haiku/Sonnet/Opus tradeoffs, context windows, pricing tiers); Constitutional AI (*Constitutional AI: Harmlessness from AI Feedback* — was NOT on the 2026-05 sitting); JSON schema for tool definitions and how Claude decides when to call a tool; prompt-engineering anti-patterns and how they cause poor output.



<!-- ======================================================= -->
# ===== FILE: course-tips-and-gotchas.md =====
<!-- ======================================================= -->

# CCA-F Course — Tips & Gotchas (all 30 lessons)

**Source:** anthropiccertifications.com — *Claude Certified Architect – Foundations* course (30 public lesson pages), captured 2026-06-22.
**Status:** Third-party prep course, but corroborated by people who have sat the exam and consistent with the official domain task statements in [domain-1](domain-1-agentic-architecture.md)–[domain-5](domain-5-context-management.md). Sharper "reject this answer" framing than the official notes.

> **The one meta-pattern (read this first).** The wrong answer is almost always either a **capacity/intensity fix** (bigger window, stronger prompt, "be more careful," summarise harder, trust the aggregate/confidence score) or a **decision-removing fix** (silent suppression, abort the pipeline, guess the customer). The right answer is **structural**: a deterministic gate, a schema, an independent instance, separate passes, protected/structured facts, calibration against ground truth, escalation on explicit signals, keeping the human/coordinator informed enough to decide. **When stuck, eliminate every "make it bigger / try harder / trust the model's self-assessment" option first.**

---

## Domain 1 — Agentic Architecture & Orchestration (27%)

### 1.1 Agentic loops
- Early-stop / runaway bug → the answer is **`stop_reason`** (`tool_use` = continue, `end_turn` = done).
- **Never parse prose** to detect completion — natural language is ambiguous; `stop_reason` is deterministic.
- API is **stateless** ("each call is a blank slate") — append tool results and resend or it loops infinitely.
- Iteration caps are safety nets, **never** completion logic. Text and `tool_use` can appear together — content-type checks are unreliable.
- Subtle gotcha: a text note right after a tool result trains the model to end its turn early.
- Reject: "strengthen the prompt / add a cap / check the text / force `tool_choice:any`."

### 1.2 Multi-agent orchestration
- Coverage gaps = **coordinator's decomposition problem**, not the worker. Read the decomposition logs first.
- **Hub-and-spoke**: no subagent→subagent communication; everything routes through the coordinator.
- Subagents inherit **nothing** (no parent history, peer results, or prior-invocation memory) — coordinator passes everything explicitly.
- Choose multi-agent by **shape of work** (parallelisable, context-exceeding, breadth-first), **not difficulty**. ~15× token cost; token usage explains ~80% of success variance.

### 1.3 Subagent invocation & context passing
- Four misconceptions: assuming inheritance; blaming the worker (uncited synthesis = coordinator stripped source metadata in transit); sequential spawning (emit parallel Agent calls in one response); over-specifying (give goal + quality criteria, let subagent choose method).
- **No nesting** — hierarchy is exactly one level deep.
- Only the subagent's **final message** returns to the parent (verbatim).
- Pass findings as **structured data** so each claim carries source metadata through every hop.
- Coordinator's `allowed-tools` **must include Agent/Task** or delegation silently never happens.

### 1.4 Workflow enforcement & handoff
- Financial / security / compliance → **programmatic enforcement (gate)**; low-stakes formatting/style → a prompt suffices.
- High-stakes questions bait with **3 probabilistic distractors** (stronger prompt, extra few-shot, routing classifier) + **1 deterministic answer** — pick deterministic.
- Routing classifiers control tool **availability**, not **order** — wrong layer for sequencing.
- Multi-concern requests: decompose → investigate in parallel → synthesise **one** unified response.
- Human handoffs need a structured brief (customer ID, summary, root cause, recommended action, partial results).

### 1.5 Agent SDK hooks
- "**Before blocks, after reshapes**": PreToolUse fires before execution (can block); PostToolUse fires after (can only reshape).
- **Exit-code trap (frequently tested): exit 1 does NOT block — only exit 2 blocks** (0 = allow).
- Decision via exit codes **OR** JSON (`{"decision":"block","reason":"..."}` on exit 0), never both.
- Use hooks for guarantees (fires every time); never rely on prompts for 100% compliance.

### 1.6 Task decomposition strategies
- Bigger model / larger window is the **wrong** fix for attention dilution — "capacity was never the problem."
- Steps knowable in advance → **fixed pipeline (prompt-chaining)**; not knowable → **dynamic decomposition**.
- 14-file review with thin/contradictory feedback → per-file passes + integration pass.
- Answer strategy: ask "structural or capability?" — usually restructure the work, not upgrade the model.

### 1.7 Session state, resumption & forking
- Ask "**Is the old context still TRUE?**" Resume if yes; fork to compare alternatives; fresh-start-with-summary if stale.
- Stale-context trap (most tested): after editing analysed files → **fresh session + structured summary + name the changed files** for targeted re-analysis.
- **Fork copies the baseline as-is** — both branches inherit the same stale facts; fork is NOT a way to escape stale context or a "clean start."
- Don't re-explore all 50 files when only 3 changed; don't re-read on top of stale results.

---

## Domain 2 — Tool Design & MCP Integration (18%)

### 2.1 Tool interface design
- **Tool descriptions (not names) are the primary selection mechanism.**
- Production description = purpose + input expectations + example queries + edge cases + explicit boundaries vs similar tools.
- Misrouting → **expand/differentiate descriptions first** (not few-shot, not a routing classifier, not a bigger model).
- Watch: keyword-sensitive system-prompt wording can override even well-written descriptions.

### 2.2 Structured error responses
- **Access failure (couldn't execute → may retry) vs valid empty result (ran fine, zero matches → "none" IS the answer, do NOT retry).**
- Four categories: transient (retry w/ backoff), validation (fix input then retry), business (no retry — explain/escalate), permission (no retry — escalate).
- Never generic "operation failed" — include category, retryable flag, readable description.
- Silent failure (empty marked "success" on a timeout) hides multi-agent gaps.

### 2.3 Tool distribution & tool_choice
- **~4–5 tools per agent**; 18+ degrades accuracy significantly. "More tools is not more capable."
- `auto` (may return prose) · `any` (must call some tool — use for structured output) · `{type:"tool",name}` (force specific) · `none` (disabled).
- Forcing a tool **every turn** can prevent the loop from ever ending.
- **85/15 pattern**: scoped local tool for the common 85%, route the complex 15% through the coordinator.
- Traps: over-provisioning (full web_search "to verify anything"), over-routing every simple case, leaving `auto` when you must get a tool call.

### 2.4 MCP server integration
- Connect a server once → all its tools auto-discovered.
- **Project scope = `.mcp.json` at repo root, committed (team-shared); user scope = `~/.claude.json`, private.** Teammate missing a server = it's in user scope.
- Secrets via env-var expansion (`${GITHUB_TOKEN}`) — never commit keys.
- Use community servers for standard integrations (Jira, GitHub, Slack, Postgres); build custom only for proprietary workflows.
- MCP **resources** = read-only content catalogs so the agent sees what's available without exploratory calls.

### 2.5 Selecting built-in tools
- **"Grep finds what's INSIDE files; Glob finds files by their NAMES."**
- Don't read all files upfront (floods context) — go incrementally **Grep → Read → Grep**.
- Prefer surgical **Edit** over Read+Write (exam explicitly penalises defaulting to Read+Write for small changes).
- Edit needs a **unique** anchor — widen the anchor or use replace-all rather than abandoning Edit.

---

## Domain 3 — Claude Code Configuration & Workflows (20%)

### 3.1 CLAUDE.md hierarchy & scoping
- Three levels: user (`~/.claude`, private, all projects), project (committed, team-shared), directory (subdirectory-scoped).
- Files are **concatenated broad→specific, conflicts resolved arbitrarily** — NOT a CSS-style cascade where "specific wins."
- CLAUDE.md is **context, not enforced configuration** — for must-honor rules use **hooks / settings.json**.
- `@import` organises but **does NOT reduce context** (loads in full at launch). Keep under ~200 lines. `/memory` shows what's loaded.
- "Teammate missing conventions" → suspect user-level scope; move to project level.

### 3.2 Custom commands & skills
- "Always relevant → CLAUDE.md; task-specific → Skill."
- Team commands → `.claude/commands/` committed (not `~/.claude/commands/`).
- Frontmatter: `context: fork` (isolate verbose skills), `allowed-tools` (security boundary), `argument-hint` (prompt for params).
- **`.claude/config.json` with a `commands` array is fictional** (distractor).

### 3.3 Path-specific rules
- `.claude/rules/` markdown + YAML `paths:` glob → loads **only** on matching files (automatic, deterministic, per-file).
- **No `paths` field = loads unconditionally every session.**
- Decision: universal→root CLAUDE.md; one dir→directory CLAUDE.md; file-type across many dirs→path rule; on-demand workflow→skill.

### 3.4 Plan mode vs direct execution
- Trigger is **ambiguity + scope (valid approaches, # files, architectural decisions), NOT difficulty.** A hard but clearly-scoped fix stays direct execution.
- If scope is already stated, choose plan mode **up front** — reject "start direct, switch later" (most common wrong answer).
- "Plan for the thinking, execute for the doing." Explore subagent isolates verbose discovery.

### 3.5 Iterative refinement techniques
- Inconsistent prose interpretation → **examples** (2–3 beat any amount of prose). Checkable transforms → **test-driven iteration**. Unfamiliar domain → **interview pattern** (Claude asks questions first).
- Interacting fixes → one message; independent issues → sequential.
- "Be confident"-style instructions / confidence thresholds are not refinement techniques.

### 3.6 CI/CD integration
- **`-p` / `--print` is THE fix for hanging CI jobs.** `CLAUDE_HEADLESS=true`, `--batch`, stdin redirects are all wrong/fake.
- `--output-format json` + `--json-schema` → machine-parseable, schema-conforming findings to post as inline PR comments.
- **Independent `claude -p` invocation reviews code, not the generating session** (a generating session confirms its own decisions).
- Incremental review: pass prior findings on re-runs, report only new/unaddressed (avoid duplicate comments).
- Blocking pre-merge → real-time API; latency-tolerant overnight/weekly → Batch API (~50% cheaper, ≤24h).

---

## Domain 4 — Prompt Engineering & Structured Output (20%)

### 4.1 Prompts with explicit criteria
- 40% false-positive category → **explicit categorical criteria** + **temporarily disable** the noisy category while refining with examples.
- Reject "be more conservative / raise the confidence threshold / confidence-filter findings."
- **A high false-positive rate in ONE category erodes trust in ALL categories.**
- Criteria must be **verifiable** — anyone applying them reaches the same conclusion; vague instructions give no decision boundary.

### 4.2 Few-shot prompting
- Triggers: inconsistent **formatting**, inconsistent **judgment** on ambiguous cases, empty/null extraction of info that **exists** but is expressed unusually.
- **2–4 targeted examples showing the REASONING**, covering the failing scenarios.
- Beats more prose / temperature / confidence thresholds.
- Does NOT guarantee JSON syntax (tool_use), prevent fabrication (nullable fields), or catch math errors (validation-retry).

### 4.3 Structured output via tool_use
- Guarantees **syntax, not semantics** — line items that don't sum, wrong-field values, and fabrication all pass schema validation.
- Four `tool_choice` values incl. **`none`**; use `any` or a forced specific tool (`strict:true`), **never `auto`**, for guaranteed structure.
- **All-required fields pressure the model to fabricate** absent data → make maybe-absent fields nullable/optional (honest `null`).
- Correctness needs separate validation-retry logic (4.4).

### 4.4 Validation & retry loops
- Retry must include **document + failed output + specific error** (not naive re-run).
- Retry fixes recoverable errors (format, structure, misplaced values, math); **cannot fix info absent from source** → flag for human / return null (retrying risks fabrication).
- Return **calculated vs stated** values so discrepancies surface; `conflict_detected` booleans for inconsistent source data.
- tool_use = form (syntax); validation-retry = substance (semantics) — partners.

### 4.5 Batch processing strategies
- 50% cheaper; most <1h but **up to 24h, no latency SLA, expires after 24h**; **no tool-calling within a batched request**; `custom_id` correlates request/response.
- Synchronous for **blocking** (pre-merge, user-facing); Batch for **latency-tolerant** (overnight report, weekly audit). Evaluate each workflow separately.
- Failures: resubmit only failed `custom_id`s (chunk over-limit docs). Sample-refine first (90% vs 60% first-pass ≈ 100 vs 400 retries on 1,000 docs).

### 4.6 Multi-instance & multi-pass review
- Self-review is **structurally biased toward approval**; extended thinking in-session doesn't fix it → **independent instance, no prior context**.
- Bigger model/window doesn't fix attention dilution → **per-file passes + integration pass**.
- Don't route on raw self-confidence → **calibrate against a labelled validation set first.**

---

## Domain 5 — Context Management & Reliability (15%)

### 5.1 Managing conversation context
- **Persistent "case-facts block" in every prompt, outside summarised history** — amounts/dates/IDs/customer expectations never compressed. "Protect facts separately, then trim history freely."
- Lost-in-the-middle → front-load key info + section headers (placement, not pleading); telling the model to "pay attention to everything" doesn't work.
- Trim 40-field tool payloads to the ~5 relevant fields before they accumulate.

### 5.2 Escalation & ambiguity resolution
- Escalate on: **explicit human request (immediately — no investigation first)**; **policy gap/silence** (not mere complexity); **no progress (after a real attempt)**.
- **Sentiment and self-reported confidence are unreliable** (frustration ≠ complexity; confidently wrong on hard cases).
- Multiple customer matches → **ask for additional identifiers**, never heuristic/recency guess (privacy + correctness failure).
- Fix calibration with explicit criteria + few-shot **first**, not classifiers/sentiment models.

### 5.3 Error propagation in multi-agent systems
- Both anti-patterns "take the decision away from the coordinator."
- Worst = **silent suppression** (empty marked "success"). Also bad: generic status, aborting the whole pipeline on one failure, skipping local recovery.
- Correct report = **failure type + attempted query + partial results + alternatives**; retry transient locally, propagate only non-recoverable. Annotate coverage gaps; distinguish well-supported from gapped findings.

### 5.4 Context in large codebase exploration
- Drift-to-generic = **attention quality, not capacity** → bigger window is wrong.
- Fixes: **scratchpad files (primary)**, subagent **isolation** (not just speed), **state manifests** for resumable/crash recovery, **proactive `/compact`**.

### 5.5 Human review & confidence calibration
- **Aggregate accuracy hides per-type/field failures** (e.g. handwritten 60%, international 45% under "97% overall").
- Validate **by document type AND field** before automating; only failing segments keep human review.
- Calibrate confidence against **labelled data** (raw 0.95 ≠ 88–99% real accuracy depending on context).
- **Stratified sampling that includes high-confidence items** catches novel error modes; route highest-uncertainty items first.

### 5.6 Information provenance & multi-source synthesis
- Preserve a **5-field claim-source mapping** (claim, source URL, document name, relevant excerpt, **publication date**) through synthesis.
- Conflicting credible values → **annotate both with attribution**; distinguish established from contested — don't pick one as fact.
- Different-dated figures may be a **trend, not a contradiction** (use dates).
- Render by content type (tables for financial, prose for news, lists for technical) — not one uniform format.

---

## Cross-domain quick traps (memorise these)

| If the answer says… | It's usually… |
|---|---|
| "bigger model / larger context window" | **wrong** — attention quality, not capacity |
| "be more conservative / careful / confident" | **wrong** — no decision boundary |
| "raise/use the confidence threshold" | **wrong** — self-confidence is poorly calibrated |
| "strengthen the system prompt" for high-stakes ordering | **wrong** — needs a programmatic gate |
| "exit 1 to block a tool" | **wrong** — only **exit 2** blocks |
| "specificity overrides in CLAUDE.md" | **wrong** — concatenated, conflicts arbitrary |
| "fork to escape stale context" | **wrong** — fork inherits the baseline |
| "retry the extraction" when info is absent | **wrong** — flag for human / null |
| "strict schema ensures accuracy" | **wrong** — syntax only, not semantics |
| "97% aggregate, safe to automate" | **wrong** — segment by type + field first |
| a deterministic gate / schema / independent instance / structured facts | **usually right** |



<!-- ======================================================= -->
# ===== FILE: domain-1-agentic-architecture.md =====
<!-- ======================================================= -->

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



<!-- ======================================================= -->
# ===== FILE: domain-2-tool-design-mcp.md =====
<!-- ======================================================= -->

# Domain 2: Tool Design & MCP Integration

**Weight: 18% of exam.**

---

## Task 2.1 — Tool interface design

**Know:**
- Tool descriptions are the **primary mechanism LLMs use for tool selection** — minimal descriptions cause unreliable selection
- Descriptions must include: input formats, example queries, edge cases, boundary explanations
- Ambiguous/overlapping descriptions cause misrouting (e.g., `analyze_content` vs `analyze_document` with near-identical descriptions)
- System prompt wording affects tool selection: keyword-sensitive instructions can create unintended tool associations

**Skills:**
- Write descriptions that clearly differentiate purpose, expected inputs, outputs, and when to use vs alternatives
- Rename tools to eliminate overlap (e.g., rename `analyze_content` → `extract_web_results` with a web-specific description)
- Split generic tools into purpose-specific tools with defined input/output contracts (e.g., `analyze_document` → `extract_data_points`, `summarize_content`, `verify_claim_against_source`)
- Review system prompts for keyword-sensitive instructions that might override well-written tool descriptions

---

## Task 2.2 — Structured error responses for MCP tools

**Know:**
- `isError` flag pattern for communicating tool failures back to the agent
- Error categories:
  - **Transient**: timeouts, service unavailability (retryable)
  - **Validation**: invalid input (not retryable)
  - **Business**: policy violations (not retryable, needs explanation)
  - **Permission**: access denied (not retryable)
- Generic `"Operation failed"` responses prevent appropriate recovery decisions
- Retryable vs non-retryable distinction prevents wasted retry attempts

**Skills:**
- Return structured error metadata: `errorCategory`, `isRetryable` boolean, human-readable description
- Include `retriable: false` flags and customer-friendly explanations for business rule violations
- Subagents implement **local recovery** for transient failures; propagate to coordinator only errors they cannot resolve (include partial results + what was attempted)
- Distinguish access failures (needs retry decision) from valid empty results (successful query with no matches)

---

## Task 2.3 — Tool distribution and tool_choice

**Know:**
- Too many tools (e.g., 18 instead of 4-5) degrades tool selection reliability by increasing decision complexity
- Agents with out-of-scope tools tend to misuse them (e.g., synthesis agent attempting web searches)
- Scoped tool access: give agents only tools needed for their role
- `tool_choice` options:
  - `"auto"`: model may return text instead of calling a tool
  - `"any"`: model must call a tool but can choose which
  - `{"type": "tool", "name": "..."}`: forced — model must call this specific tool

**Skills:**
- Restrict each subagent's tool set to role-relevant tools
- Replace generic tools with constrained alternatives (e.g., `fetch_url` → `load_document` that validates document URLs)
- Provide scoped cross-role tools for high-frequency needs (e.g., `verify_fact` for synthesis agent) while routing complex cases through coordinator
- Use forced `tool_choice` to ensure a specific tool is called first (e.g., force `extract_metadata` before enrichment tools), then process subsequent steps in follow-up turns
- Set `tool_choice: "any"` to **guarantee** the model calls a tool rather than returning conversational text

---

## Task 2.4 — MCP server integration

**Know:**
- **Project-level** (`.mcp.json`): shared team tooling, version controlled
- **User-level** (`~/.claude.json`): personal/experimental servers
- Environment variable expansion in `.mcp.json` (e.g., `${GITHUB_TOKEN}`) for credentials without committing secrets
- Tools from all configured MCP servers are discovered at **connection time** and available simultaneously
- MCP **resources** expose content catalogs (issue summaries, documentation hierarchies, database schemas) to reduce exploratory tool calls

**Skills:**
- Configure shared MCP servers in `.mcp.json` with env var expansion for auth tokens
- Configure personal/experimental servers in `~/.claude.json`
- Enhance MCP tool descriptions so agent prefers capable MCP tools over built-ins (like Grep)
- Prefer existing community MCP servers over custom implementations for standard integrations (e.g., Jira); custom only for team-specific workflows
- Expose content catalogs as MCP resources for agent visibility without exploratory tool calls

---

## Task 2.5 — Built-in tools

| Tool | Use for |
|---|---|
| `Grep` | Content search — finding patterns in file contents (function names, error messages, import statements) |
| `Glob` | File path pattern matching — finding files by name/extension patterns (`**/*.test.tsx`) |
| `Read` | Full file contents |
| `Write` | Full file write/create |
| `Edit` | Targeted modification using unique text matching |
| `Bash` | Shell commands |

**When `Edit` fails** (non-unique text match): fall back to `Read` + `Write`.

**Codebase exploration pattern:**
1. `Grep` to find entry points
2. `Read` to follow imports and trace flows
3. Do NOT read all files upfront

**Tracing function usage:**
1. Identify all exported names
2. `Grep` each name across the codebase

---

## Key decision rules

| Situation | Answer |
|---|---|
| Tool selection unreliable | Improve tool descriptions first |
| Business error from tool | `isRetryable: false` + explanation |
| Transient error from tool | Handle locally in subagent; retry before propagating |
| Need to guarantee a tool is called | `tool_choice: "any"` or forced selection |
| Need to force a specific tool | `tool_choice: {"type": "tool", "name": "..."}` |
| Shared team MCP server | `.mcp.json` in project repo |
| Personal/experimental MCP server | `~/.claude.json` |
| Search file contents | `Grep` |
| Find files by pattern | `Glob` |



<!-- ======================================================= -->
# ===== FILE: domain-3-claude-code.md =====
<!-- ======================================================= -->

# Domain 3: Claude Code Configuration & Workflows

**Weight: 20% of exam.**

---

## Task 3.1 — CLAUDE.md hierarchy

**Know the three levels:**

| Level | Location | Scope |
|---|---|---|
| User | `~/.claude/CLAUDE.md` | This user only — NOT version controlled |
| Project | `.claude/CLAUDE.md` or root `CLAUDE.md` | All team members via version control |
| Directory | Subdirectory `CLAUDE.md` files | Files in that directory and below |

- `@import` syntax: reference external files to keep CLAUDE.md modular (e.g., import specific standards files per package)
- `.claude/rules/` directory: organise topic-specific rule files as alternative to monolithic CLAUDE.md
- `/memory` command: verify which memory files are loaded; diagnose inconsistent behaviour across sessions

**Skills:**
- Diagnose config hierarchy issues (e.g., new team member not getting instructions because they're in user-level `~/.claude/CLAUDE.md` instead of project-level)
- Use `@import` to include relevant standards per package
- Split large CLAUDE.md into focused files: `testing.md`, `api-conventions.md`, `deployment.md` in `.claude/rules/`

---

## Task 3.2 — Custom slash commands and skills

**Know:**

| Type | Location | Scope |
|---|---|---|
| Project commands | `.claude/commands/` | All developers via version control |
| Personal commands | `~/.claude/commands/` | This user only |
| Project skills | `.claude/skills/<name>/SKILL.md` | All developers via version control |
| Personal skills | `~/.claude/skills/` | This user only |

**SKILL.md frontmatter options:**
- `context: fork` — runs skill in isolated sub-agent context, preventing skill output from polluting main conversation
- `allowed-tools` — restricts tool access during skill execution
- `argument-hint` — prompts developer for required parameters when invoked without arguments

**Difference: skills vs CLAUDE.md:**
- **Skills**: on-demand invocation for task-specific workflows
- **CLAUDE.md**: always-loaded universal standards

**Skills:**
- Create project-scoped slash commands in `.claude/commands/` for team-wide availability
- Use `context: fork` for verbose skills (codebase analysis, brainstorming alternatives) to avoid polluting main session
- `allowed-tools` restricts e.g., to file write operations only, preventing destructive actions
- `argument-hint` ensures developers are prompted for required parameters
- Personal variants: `~/.claude/skills/` with different names to avoid affecting teammates

---

## Task 3.3 — Path-specific rules

**Know:**
- `.claude/rules/` files with YAML frontmatter `paths` field containing glob patterns
- Path-scoped rules load **only** when editing matching files → reduces irrelevant context and token usage
- Advantage over directory-level CLAUDE.md: works for files spread across multiple directories (e.g., test files throughout codebase)

**Skills:**
- Create `.claude/rules/` files with frontmatter:
  ```yaml
  paths: ["terraform/**/*"]
  ```
- Use glob patterns for file-type conventions regardless of location:
  ```yaml
  paths: ["**/*.test.tsx"]
  ```
- Choose path-specific rules over subdirectory CLAUDE.md when conventions must apply to files spread across the codebase

---

## Task 3.4 — Plan mode vs direct execution

**Know:**
- **Plan mode**: complex tasks with large-scale changes, multiple valid approaches, architectural decisions, multi-file modifications
- **Direct execution**: simple, well-scoped changes (single file, clear scope)
- Plan mode = safe exploration before committing to changes, preventing costly rework
- **Explore subagent**: isolates verbose discovery output, returns summaries to preserve main conversation context

**Skills:**

| Use plan mode for | Use direct execution for |
|---|---|
| Microservice restructuring | Single-file bug fix with clear stack trace |
| Library migrations affecting 45+ files | Adding a date validation conditional |
| Choosing between integration approaches with different infrastructure requirements | Small well-understood changes |

- Use Explore subagent for verbose discovery phases to prevent context window exhaustion
- Combine: plan mode for investigation, direct execution for implementation

---

## Task 3.5 — Iterative refinement

**Know:**
- Concrete input/output examples: most effective way to communicate expected transformations when prose descriptions produce inconsistent results
- Test-driven iteration: write tests first → share test failures to guide progressive improvement
- Interview pattern: have Claude ask questions to surface considerations before implementing
- When multiple issues interact: provide all in one message. When independent: fix sequentially

**Skills:**
- Provide 2-3 concrete input/output examples when natural language produces inconsistent results
- Write test suites covering behaviour, edge cases, and performance before implementation
- Use interview pattern to surface design considerations (cache invalidation strategies, failure modes) before implementing in unfamiliar domains
- Provide specific test cases with example input + expected output for edge case handling
- Interacting issues → single detailed message; independent issues → sequential iteration

---

## Task 3.6 — CI/CD integration

**Know:**
- `-p` / `--print` flag: runs Claude Code in **non-interactive mode** (required in automated pipelines)
- `--output-format json` + `--json-schema`: structured output for CI contexts
- CLAUDE.md provides project context (testing standards, fixture conventions, review criteria) to CI-invoked Claude Code
- **Session context isolation**: the same Claude session that generated code is less effective at reviewing its own changes — use an independent review instance

**Skills:**
- Run Claude Code in CI with `-p` flag to prevent interactive input hangs
- Use `--output-format json` + `--json-schema` to produce machine-parseable findings for automated posting as inline PR comments
- Include prior review findings in context when re-running after new commits; instruct Claude to report only new or still-unaddressed issues (avoid duplicate comments)
- Provide existing test files in context so test generation doesn't suggest duplicate scenarios
- Document testing standards, valuable test criteria, and available fixtures in CLAUDE.md

---

## Key decision rules

| Situation | Answer |
|---|---|
| Team instructions not reaching new developer | Check if instructions are in user-level vs project-level CLAUDE.md |
| Conventions for test files spread throughout codebase | `.claude/rules/` with glob pattern, not subdirectory CLAUDE.md |
| Skill produces verbose output | `context: fork` to isolate from main session |
| Running Claude Code in CI | `-p` flag |
| Structured output from CI | `--output-format json --json-schema` |
| Complex architectural task | Plan mode |
| Simple single-file change | Direct execution |
| Commands shared with whole team | `.claude/commands/` in repo |
| Personal commands only | `~/.claude/commands/` |



<!-- ======================================================= -->
# ===== FILE: domain-4-prompt-engineering.md =====
<!-- ======================================================= -->

# Domain 4: Prompt Engineering & Structured Output

**Weight: 20% of exam.**

---

## Task 4.1 — Explicit criteria prompts

**Know:**
- Explicit categorical criteria > vague instructions
  - Good: "flag comments only when claimed behaviour contradicts actual code behaviour"
  - Bad: "check that comments are accurate"
- General instructions ("be conservative", "only report high-confidence findings") do NOT improve precision
- High false positive rate in one category undermines developer trust in accurate categories too

**Skills:**
- Write specific review criteria defining which issues to report (bugs, security) vs skip (minor style, local patterns) — do NOT rely on confidence-based filtering
- Temporarily disable high false-positive categories to restore developer trust while improving prompts
- Define explicit severity criteria with concrete code examples for each severity level to achieve consistent classification

---

## Task 4.2 — Few-shot prompting

**Know:**
- Few-shot examples are the **most effective technique** for consistently formatted, actionable output when instructions alone produce inconsistent results
- Few-shot examples demonstrate ambiguous-case handling (e.g., tool selection for ambiguous requests, branch-level test coverage gaps)
- Few-shot examples enable generalisation to novel patterns (not just pre-specified cases)
- Effective for reducing hallucination in extraction tasks (handling informal measurements, varied document structures)

**Skills:**
- Create 2-4 targeted few-shot examples for ambiguous scenarios, showing reasoning for why one action was chosen over plausible alternatives
- Include examples demonstrating specific desired output format (location, issue, severity, suggested fix) for consistency
- Provide examples distinguishing acceptable code patterns from genuine issues to reduce false positives
- Use examples demonstrating correct handling of varied document structures (inline citations vs bibliographies, methodology sections vs embedded details)
- Add examples showing correct extraction from varied formats to address empty/null extraction of required fields

---

## Task 4.3 — Structured output via tool_use and JSON schemas

**Know:**
- `tool_use` with JSON schemas = **most reliable approach** for guaranteed schema-compliant structured output (eliminates JSON syntax errors)
- `tool_choice` options:
  - `"auto"`: model may return text instead of calling a tool
  - `"any"`: model must call a tool but can choose which
  - `{"type": "tool", "name": "..."}`: model must call this specific named tool
- Strict JSON schemas eliminate **syntax errors** but do NOT prevent **semantic errors** (e.g., line items that don't sum to total, values in wrong fields)
- Schema design: required vs optional fields; `enum` with `"other"` + detail string for extensible categories; nullable fields

**Skills:**
- Define extraction tools with JSON schemas as input parameters; extract structured data from the `tool_use` response
- Set `tool_choice: "any"` when multiple extraction schemas exist and document type is unknown
- Force a specific tool: `tool_choice: {"type": "tool", "name": "extract_metadata"}` to ensure it runs before enrichment steps
- Design nullable fields when source documents may not contain the information — prevents model from fabricating values to satisfy required fields
- Add `"unclear"` enum values for ambiguous cases; `"other"` + detail field for extensible categorisation
- Include format normalisation rules in prompts alongside strict output schemas for inconsistent source formatting

---

## Task 4.4 — Validation, retry, and feedback loops

**Know:**
- **Retry-with-error-feedback**: append specific validation errors to the prompt on retry to guide correction
- **Limits of retry**: retries are ineffective when the required information is simply **absent** from the source document (vs format/structural errors — those are fixable by retry)
- `detected_pattern` field: tracks which code constructs trigger findings, enabling systematic analysis of dismissal patterns
- Semantic validation errors (values don't sum, wrong field placement) ≠ schema syntax errors (eliminated by `tool_use`)

**Skills:**
- Implement follow-up requests including: original document + failed extraction + specific validation errors
- Identify when retries will be ineffective (information exists only in an external document not provided)
- Add `detected_pattern` fields to structured findings to enable false positive pattern analysis when developers dismiss findings
- Design self-correction validation flows: extract `calculated_total` alongside `stated_total` to flag discrepancies; add `conflict_detected` booleans for inconsistent source data

---

## Task 4.5 — Batch processing

**Know:**
- **Message Batches API**: 50% cost savings, up to 24-hour processing window, no guaranteed latency SLA
- Appropriate for: non-blocking, latency-tolerant workloads (overnight reports, weekly audits, nightly test generation)
- **NOT appropriate for**: blocking workflows (pre-merge checks where developers wait for results)
- Batch API does **not** support multi-turn tool calling within a single request
- `custom_id` fields correlate batch request/response pairs

**Skills:**
- Match API to latency requirements: synchronous for blocking pre-merge checks; batch for overnight/weekly analysis
- Calculate batch submission frequency based on SLA constraints (e.g., submit every 4 hours to guarantee 30-hour SLA with 24-hour batch processing)
- Handle batch failures: resubmit only failed documents by `custom_id` with appropriate modifications (e.g., chunk documents that exceeded context limits)
- Use prompt refinement on a sample set **before** batch-processing large volumes to maximise first-pass success rates

---

## Task 4.6 — Multi-instance and multi-pass review

**Know:**
- **Self-review limitation**: a model retains reasoning context from generation, making it less likely to question its own decisions in the same session
- **Independent review instances** (without prior reasoning context) are more effective than self-review instructions or extended thinking
- **Multi-pass review**: per-file local analysis + cross-file integration pass → avoids attention dilution and contradictory findings

**Skills:**
- Use a second independent Claude instance to review generated code without the generator's reasoning context
- Split large multi-file reviews: focused per-file passes for local issues + separate integration passes for cross-file data flow analysis
- Run verification passes where the model self-reports confidence alongside each finding for calibrated review routing

---

## Key decision rules

| Situation | Answer |
|---|---|
| Instructions produce inconsistent output | Add few-shot examples |
| Need guaranteed structured output | `tool_use` with JSON schema |
| Model returning text instead of calling tool | `tool_choice: "any"` |
| Force specific tool to run first | `tool_choice: {"type": "tool", "name": "..."}` |
| Extraction retry isn't helping | Information probably absent from document — don't retry |
| Blocking pre-merge check | Synchronous API |
| Overnight report / audit | Message Batches API (50% savings) |
| Large multi-file code review | Per-file passes + cross-file integration pass |
| Review own generated code | Use independent second instance |
| False positives too high | Write explicit categorical criteria, not confidence filters |



<!-- ======================================================= -->
# ===== FILE: domain-5-context-management.md =====
<!-- ======================================================= -->

# Domain 5: Context Management & Reliability

**Weight: 15% of exam.**

---

## Task 5.1 — Context preservation across long interactions

**Know:**
- **Progressive summarisation risk**: condensing numerical values, percentages, dates, and customer-stated expectations into vague summaries loses critical facts
- **"Lost in the middle" effect**: models reliably process information at the beginning and end of long inputs but may omit findings from middle sections
- Tool results accumulate in context and consume tokens disproportionately to their relevance (e.g., 40+ fields per order lookup when only 5 are relevant)
- Pass complete conversation history in subsequent API requests to maintain conversational coherence

**Skills:**
- Extract transactional facts (amounts, dates, order numbers, statuses) into a persistent **"case facts" block** included in each prompt, outside summarised history
- Persist structured issue data (order IDs, amounts, statuses) into a separate context layer for multi-issue sessions
- Trim verbose tool outputs to only relevant fields before they accumulate in context
- Place key findings summaries at the **beginning** of aggregated inputs; organise detailed results with explicit section headers to mitigate position effects
- Require subagents to include metadata (dates, source locations, methodological context) in structured outputs
- Modify upstream agents to return structured data (key facts, citations, relevance scores) instead of verbose content when downstream agents have limited context budgets

---

## Task 5.2 — Escalation and ambiguity resolution

**Know:**
Escalation triggers (when to escalate):
1. Customer explicitly requests a human
2. Policy exceptions/gaps (not just complexity)
3. Inability to make meaningful progress

- Customer explicitly demands human → escalate **immediately** without first attempting investigation
- Sentiment-based escalation and self-reported confidence scores are **unreliable proxies** for actual case complexity
- Multiple customer matches → ask for additional identifiers, do NOT select based on heuristics

**Skills:**
- Add explicit escalation criteria to system prompt with few-shot examples showing when to escalate vs resolve autonomously
- Honour explicit customer requests for human agents immediately (no investigation attempt first)
- Acknowledge frustration + offer resolution if issue is within agent's capability; escalate only if customer reiterates preference
- Escalate when policy is ambiguous or silent on the customer's specific request (e.g., competitor price matching when policy only covers own-site adjustments)
- Ask for additional identifiers when tool returns multiple matches, rather than selecting based on heuristics

---

## Task 5.3 — Error propagation across multi-agent systems

**Know:**
- Structured error context enables intelligent coordinator recovery: include failure type, attempted query, partial results, alternative approaches
- Access failure (timeout) ≠ valid empty result (successful query with no matches) — must distinguish these
- Generic error statuses ("search unavailable") hide valuable context from coordinator
- **Anti-patterns**: silently suppressing errors (returning empty as success) OR terminating entire workflow on single failure

**Skills:**
- Return structured error context: failure type, what was attempted, partial results, potential alternatives
- Distinguish access failures from valid empty results in error reporting
- Subagents handle local recovery for transient failures; only propagate errors they cannot resolve (include what was attempted + partial results)
- Structure synthesis output with **coverage annotations**: indicate which findings are well-supported vs which topic areas have gaps due to unavailable sources

---

## Task 5.4 — Context management in large codebase exploration

**Know:**
- **Context degradation** in extended sessions: models start giving inconsistent answers and referencing "typical patterns" rather than specific classes discovered earlier
- **Scratchpad files**: persist key findings across context boundaries
- Subagent delegation: isolates verbose exploration output while main agent coordinates high-level understanding
- **Structured state persistence** for crash recovery: each agent exports state to a known location; coordinator loads a manifest on resume

**Skills:**
- Spawn subagents to investigate specific questions ("find all test files", "trace refund flow dependencies") while main agent preserves high-level coordination
- Have agents maintain scratchpad files recording key findings; reference them for subsequent questions to counteract context degradation
- Summarise key findings from one exploration phase before spawning sub-agents for the next phase, injecting summaries into initial context
- Design crash recovery using structured agent state exports (manifests) that the coordinator loads on resume and injects into agent prompts
- Use `/compact` to reduce context usage during extended exploration sessions

---

## Task 5.5 — Human review workflows and confidence calibration

**Know:**
- Aggregate accuracy metrics (e.g., 97% overall) may mask poor performance on specific document types or fields
- **Stratified random sampling**: measures error rates in high-confidence extractions; detects novel error patterns
- Field-level confidence scores calibrated using labelled validation sets for routing review attention
- Validate accuracy by document type AND field segment before automating high-confidence extractions

**Skills:**
- Implement stratified random sampling of high-confidence extractions for ongoing error rate measurement
- Analyse accuracy by document type and field to verify consistent performance across all segments before reducing human review
- Have models output field-level confidence scores; calibrate review thresholds using labelled validation sets
- Route extractions with low confidence or ambiguous/contradictory source documents to human review

---

## Task 5.6 — Information provenance and uncertainty in multi-source synthesis

**Know:**
- Source attribution is lost during summarisation when findings are compressed without preserving claim-source mappings
- Synthesis agent must preserve and merge structured claim-source mappings when combining findings
- Conflicting statistics from credible sources: **annotate the conflict with source attribution** rather than arbitrarily selecting one value
- Temporal data: require publication/collection dates to prevent temporal differences being misinterpreted as contradictions

**Skills:**
- Require subagents to output structured claim-source mappings (source URLs, document names, relevant excerpts) that downstream agents preserve through synthesis
- Structure reports with explicit sections distinguishing well-established findings from contested ones; preserve original source characterisations and methodological context
- Complete document analysis with conflicting values **included and explicitly annotated**; let coordinator decide how to reconcile before synthesis
- Require subagents to include publication or data collection dates in structured outputs
- Render different content types appropriately: financial data as tables, news as prose, technical findings as structured lists — not everything as a uniform format

---

## Key decision rules

| Situation | Answer |
|---|---|
| Critical facts getting lost in long conversations | Extract into persistent "case facts" block outside summarised history |
| Verbose tool output accumulating in context | Trim to only relevant fields before appending |
| Key findings buried in middle of long input | Move summaries to beginning; use section headers |
| Customer explicitly asks for a human | Escalate immediately, no investigation attempt first |
| Policy gap/ambiguity | Escalate (don't attempt autonomous resolution) |
| Multiple customer matches returned | Ask for additional identifiers; never heuristic select |
| Subagent times out | Return structured error context with failure type + partial results + alternatives |
| Empty result vs error | Explicitly distinguish in error reporting |
| Extended session context degrading | Scratchpad files + /compact |
| Crash recovery in multi-agent | Structured state exports (manifests) per agent |
| Two sources have conflicting statistics | Include both with source attribution; annotate the conflict |
| Aggregate accuracy looks good | Segment by document type and field before automating |



<!-- ======================================================= -->
# ===== FILE: exam-guide-scenarios.md =====
<!-- ======================================================= -->

# CCA-F Exam Guide — Scenarios (verbatim)

Source: *Claude Certified Architect – Foundations Certification Exam Guide* (official PDF, Version 0.1, Last Updated Feb 10 2025). Quoted verbatim from the guide.

> The exam uses scenario-based questions. Each scenario presents a realistic production context that frames a set of questions. **During the exam, 4 scenarios will be presented and picked at random from the full set of the 6 scenarios below.**

---

## Scenario 1: Customer Support Resolution Agent

> You are building a **customer support resolution agent** using the Claude Agent SDK. The agent handles high-ambiguity requests like returns, billing disputes, and account issues. It has access to your backend systems through custom Model Context Protocol (MCP) tools (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`). Your target is 80%+ first-contact resolution while knowing when to escalate.

**Primary domains:** Agentic Architecture & Orchestration, Tool Design & MCP Integration, Context Management & Reliability

---

## Scenario 2: Code Generation with Claude Code

> You are using **Claude Code** to accelerate software development. Your team uses it for code generation, refactoring, debugging, and documentation. You need to integrate it into your development workflow with custom slash commands, CLAUDE.md configurations, and understand when to use plan mode vs direct execution.

**Primary domains:** Claude Code Configuration & Workflows, Context Management & Reliability

---

## Scenario 3: Multi-Agent Research System

> You are building a **multi-agent research system** using the Claude Agent SDK. A coordinator agent delegates to specialized subagents: one searches the web, one analyzes documents, one synthesizes findings, and one generates reports. The system researches topics and produces comprehensive, cited reports.

**Primary domains:** Agentic Architecture & Orchestration, Tool Design & MCP Integration, Context Management & Reliability

---

## Scenario 4: Developer Productivity with Claude

> You are building **developer productivity tools** using the Claude Agent SDK. The agent helps engineers explore unfamiliar codebases, understand legacy systems, generate boilerplate code, and automate repetitive tasks. It uses the built-in tools (Read, Write, Bash, Grep, Glob) and integrates with Model Context Protocol (MCP) servers.

**Primary domains:** Tool Design & MCP Integration, Claude Code Configuration & Workflows, Agentic Architecture & Orchestration

---

## Scenario 5: Claude Code for Continuous Integration

> You are integrating **Claude Code into your Continuous Integration/Continuous Deployment (CI/CD) pipeline**. The system runs automated code reviews, generates test cases, and provides feedback on pull requests. You need to design prompts that provide actionable feedback and minimize false positives.

**Primary domains:** Claude Code Configuration & Workflows, Prompt Engineering & Structured Output

---

## Scenario 6: Structured Data Extraction

> You are building a **structured data extraction system** using Claude. The system extracts information from unstructured documents, validates the output using JavaScript Object Notation (JSON) schemas, and maintains high accuracy. It must handle edge cases gracefully and integrate with downstream systems.

**Primary domains:** Prompt Engineering & Structured Output, Context Management & Reliability

---

## Exam facts (corrected from the official guide)

- 60 multiple-choice questions; one correct response + three distractors; no penalty for guessing (unanswered = incorrect).
- **Scoring is scaled 100–1,000; minimum passing score is 720** (not a raw 72% — scaled scoring equates across forms).
- Domain weights: D1 Agentic Architecture & Orchestration **27%** · D2 Tool Design & MCP **18%** · D3 Claude Code Config & Workflows **20%** · D4 Prompt Engineering & Structured Output **20%** · D5 Context Management & Reliability **15%**.

## Notes on scenario titles vs. earlier notes

The official titles are **"Scenario 4: Developer Productivity with Claude"** and **"Scenario 5: Claude Code for Continuous Integration"** — slightly different from the working titles in `spec.md` ("Developer Productivity Tools", "Claude Code in CI/CD"). Content is the same.



<!-- ======================================================= -->
# ===== FILE: mcp-course-notes.md =====
<!-- ======================================================= -->

# MCP Course Notes (Anthropic Intro to MCP)

Supplementary study material from Anthropic's intro to MCP course. Covers implementation-level detail for building MCP clients and servers. Cross-reference with `domain-2-tool-design-mcp.md` for exam-oriented framing.

---

## What MCP is

MCP = Model Context Protocol — a communication layer that provides Claude with context and tools without requiring developers to manually write tool schemas and function implementations.

**Problem solved:** Traditional approach requires developers to author tool schemas and functions for every service integration. MCP shifts that authoring burden to dedicated MCP servers — someone else defines the tools, you just connect.

**Core architecture:**
```
MCP Client ↔ MCP Server [tools | resources | prompts]
```

**Relationship to tool use:** MCP and tool use are complementary, not identical. MCP focuses on *who does the work* of creating tools — with MCP, someone else authors and maintains them.

---

## MCP server primitives

Three primitive types, each with a different control pattern:

| Primitive | Controlled by | Purpose |
|---|---|---|
| **Tools** | Model — Claude decides when to call | Add capabilities to Claude (e.g., code execution) |
| **Resources** | App — application code decides when to fetch | Get data into the app (e.g., document listings, UI autocomplete) |
| **Prompts** | User — triggered by user actions | Predefined workflows (e.g., slash commands, chat starters) |

Decision rule:
- Need Claude to do something → **tool**
- Need data in the app/prompt → **resource**
- Need a reusable user workflow → **prompt**

---

## How MCP clients work

MCP client = communication interface between your server and the MCP server. It does not execute tools itself — it facilitates communication.

**Transport:** Client/server are transport-agnostic (stdin/stdout, HTTP, WebSockets). Common setup: both on same machine using stdin/stdout.

**Key message types:**
- `list tools request/result` — client asks server what tools are available
- `call tool request/result` — client asks server to execute a tool with given arguments

**Typical flow:**
1. User query → your server asks MCP client for tool list
2. MCP client sends `list_tools` request → gets tool list
3. Server sends query + tools to Claude
4. Claude requests tool execution
5. Server asks MCP client to `call_tool`
6. MCP server executes (e.g., GitHub API call) → results flow back
7. Claude formulates final response

**Common practice:** Wrap client session in a larger class rather than using it directly — handles resource cleanup (connect/cleanup/async enter/async exit).

---

## Defining tools (Python SDK)

MCP Python SDK auto-generates JSON schemas from decorated functions — no manual schema writing.

```python
from mcp import tool
from pydantic import Field

@mcp.tool
def read_doc_contents(doc_id: str = Field(description="ID of the document to read")) -> str:
    if doc_id not in docs:
        raise ValueError(f"Document {doc_id} not found")
    return docs[doc_id]

@mcp.tool
def edit_document(
    doc_id: str = Field(description="ID of the document to edit"),
    old_string: str = Field(description="Text to replace"),
    new_string: str = Field(description="Replacement text")
) -> str:
    if doc_id not in docs:
        raise ValueError(f"Document {doc_id} not found")
    docs[doc_id] = docs[doc_id].replace(old_string, new_string)
    return "Success"
```

**Pattern:** `@mcp.tool` decorator → typed parameters with `Field(description=...)` → validation → core logic.

---

## Implementing an MCP client

```python
class MCPClient:
    async def list_tools(self):
        result = await self.session.list_tools()
        return result.tools

    async def call_tool(self, tool_name: str, tool_input: dict):
        return await self.session.call_tool(tool_name, tool_input)
```

Test the client directly with a harness before integrating — verify connection and tool listing work independently.

---

## Defining resources

Resources expose data for read operations. Two types:

**Direct/static** — fixed URI:
```python
@mcp.resource("docs://documents", mime_type="application/json")
def list_documents():
    return list(docs.keys())
```

**Templated** — parameterized URI:
```python
@mcp.resource("documents/{doc_id}", mime_type="text/plain")
def get_document(doc_id: str):
    return docs[doc_id]
```

URI parameters become function keyword arguments. Python MCP SDK auto-serializes return values to strings. MIME type hints the client how to deserialize.

---

## Accessing resources from a client

```python
async def read_resource(self, uri: str):
    result = await self.session.read_resource(AnyUrl(uri))
    resource = result.contents[0]
    if resource.mime_type == "application/json":
        return json.loads(resource.text)
    return resource.text
```

Resources accessed by the app can be injected into prompts directly — eliminates the need for Claude to call a tool to read content during the conversation.

---

## Defining prompts

Prompts are pre-written, tested instructions that MCP servers expose to clients. Users invoke them via slash commands or buttons.

```python
@mcp.prompt(name="format", description="Rewrites document in markdown")
def format_document(doc_id: str) -> list:
    prompt_text = f"Reformat document {doc_id} as clean markdown..."
    return [base.user_message(prompt_text)]
```

Returns a list of messages sent directly to Claude. Server authors embed domain expertise into the prompt so users don't need to write their own.

---

## Accessing prompts from a client

```python
async def list_prompts(self):
    result = await self.session.list_prompts()
    return result.prompts

async def get_prompt(self, prompt_name: str, arguments: dict):
    result = await self.session.get_prompt(prompt_name, arguments)
    return result.messages
```

Arguments are interpolated into the prompt template server-side. Client passes a dict; the server inserts values into the prompt text.

---

## MCP Inspector (debugging)

```bash
mcp dev server_file.py
```

Opens an in-browser debugger for testing MCP servers without a full application. Navigate to the provided localhost address → connect → test tools by entering parameters manually and clicking Run Tool.

Use this during development before wiring up to an actual client.

---

## Key architecture notes

- **Real projects** implement either a client OR a server, not both. Building both in one project is an educational pattern only.
- **Who authors MCP servers?** Anyone — but often service providers create official implementations for their own APIs.
- **Why use MCP instead of direct API calls?** Saves developer time: pre-built schemas and function implementations rather than manual authoring for each service.



<!-- ======================================================= -->
# ===== FILE: plain-english-explainers.md =====
<!-- ======================================================= -->

# Plain-English Explainers

Plain-language explanations of exam concepts I found confusing, built up from discussions. Each entry: the simplest framing + an analogy that makes it stick. Not a course summary — those live in `*-course-notes.md`. This is the "explain it like I'm new" file.

---

## Agents and subagents

**What an agent is**
A worker that can take *actions* to get a job done — not just reply with words. It can read files, run commands, edit code.

> Chatbot = a librarian answering questions from the desk.
> Agent = an assistant who gets up, pulls the books, photocopies the pages, and brings you the result.

**An agent is just three things:**

| Ingredient | Plain meaning | Hiring analogy |
|---|---|---|
| Instructions | Its job description / how it behaves | What the role does |
| Tools | What it's allowed to touch (files, terminal, web) | Which rooms it has keys to |
| Model | Which brain it uses (faster/cheaper vs. smarter) | How senior it needs to be |

Write those three down in a file and you've "created an agent."

**Agent vs. subagent = same thing, different role.**
"Agent" and "subagent" are the same object. An agent becomes a "subagent" *the moment another agent hands it a task* — it's running *under* the main one.

> Like "passenger": a person is just a person, but the moment they get in your car they're a passenger. Role, not a different kind of thing.

**Built-in vs. custom = where it comes from.**

| Type | Where from | Skills allowed? |
|---|---|---|
| Built-in (Explore, Plan, general-purpose) | Ship with Claude Code, used automatically | **No — cannot use skills at all** |
| Custom | A file *you* write in `.claude/agents/` | Yes, but **only** the ones listed in its `skills:` field |

**Why subagents exist:**
1. **Keep the main conversation clean** — the helper does its messy work (reading 40 files) in its own context and hands back *only the answer*.
2. **Make specialists** — a "frontend reviewer" and "backend reviewer" each with their own expertise and tools.

> Main Claude = manager with full project memory.
> Subagent = a contractor called in for one task. Shows up knowing nothing about the project, does the one thing, hands back a one-page summary, leaves.

**The skills wrinkle (the exam gotcha):**
A *skill* is a reusable checklist/playbook. The main agent grabs skills freely. A freshly-spawned subagent starts with an **empty desk** — it does NOT inherit the repo's skills. If you want a custom subagent to follow a checklist, you **staple it on when you create it** (list it in `skills:`). Built-in subagents can't have skills at all.

> Trap to avoid: "the repo has skills → therefore any agent in the repo has them." No. Skills travel with *whoever was explicitly given them*, not with the repo.

**Naming collision to watch for:** "Plan *mode*" (the toggle where the main Claude proposes a plan before editing) is NOT a subagent — it's a *mode of the main agent*. There also happens to be a built-in subagent *named* "Plan." Same word, two different things.

---

## Two worlds the word "agent" lives in

Don't infer which from the wording — infer it from **which course/domain you're in**.

| | A · Claude Code custom agent | B · API / Agent SDK agent |
|---|---|---|
| What it is | A config file (`.claude/agents/*.md`) | A system you build in code |
| Who it serves | **You**, while coding | **Your users** (or a job/event) |
| How you "build" it | Write a small Markdown file | Write a coordinator + subagents in code |
| Cert domain | Domain 3 (Claude Code Config) | Domain 1 (Agentic Architecture) |
| Source we saw it in | The Skills course excerpt | CCA-F 1.2 Multi-Agent Orchestration |

> **A = a tool you use. B = a product you make.** The *concepts* (isolation, one-shot delegation, "the brief carries everything") are identical in both — only the **layer** differs.

---

## Multi-agent orchestration (CCA-F 1.2 — Domain 1, biggest at 27%)

Interactive demo of all this: `multi-agent-orchestration-interactive.html`. See also [[agents-and-subagents]].

**The one idea:** a *coordinator* breaks a big task into pieces and delegates each to a specialized subagent. Buys **parallelism** + avoids **context overflow** — at the cost of complexity and **~15× tokens**.

**Everything is the same building block — an agent.** "Coordinator" and "subagent" are **roles**, not types. The agent only *becomes* a coordinator when it decides to delegate. If a task doesn't need help, it just answers solo and stays a **single agent** (Lesson 1.1). Subagents are **optional**.

**Hub-and-spoke (the only shape the exam wants):**
- Coordinator = the **hub**. Each subagent = end of a **spoke**.
- Defining rule: **spokes connect only to the hub, never to each other.** All communication routes through the coordinator.
- Buys: observability, consistent error handling, controlled information flow.
- Exam: *any answer proposing direct subagent-to-subagent communication is wrong.*

**Isolation principle (MOST tested):** subagents start **BLANK** — no coordinator history, no peers' results, no memory between runs. "The brief must carry everything it needs, explicitly." A brief needs: **objective, output format, tool/source guidance, boundaries.**

**Note on "blank":** blank *conversation*, not blank *configuration*. A subagent still has its own baked-in setup (instructions, tools, and — in Claude Code — any skills explicitly attached). It just inherits nothing from the main conversation. Skills can ride along **only** if explicitly attached at definition time; built-in subagents get none.

**Coordinator's four jobs:** (1) **decompose & select** — split into the right pieces AND invoke only the subagents this query needs (don't always run the full pipeline); (2) **partition scope** — distinct slices, no duplication; (3) **refine iteratively** — check for gaps, re-delegate; (4) **route everything** through itself.

**Spawning:** happens the moment the coordinator *decides* it needs help — it's a **tool call** (`delegate(brief)`). Emit **several delegate calls in one turn → they run in parallel.** One-at-a-time → sequential. Parallelism is not automatic.

**Signature failure (the trap):** result is incomplete but **every subagent succeeded** → cause is the coordinator's **too-narrow decomposition**, upstream of the workers. *"Read the decomposition logs first."* Wrong fixes: blame a worker, add more subagents, expand queries, bolt on a gap-detector. Right fix: **broaden the decomposition.**

**When to go multi-agent — it's about the SHAPE of the work, not difficulty:**

| Reach for multi-agent | Stick with single agent |
|---|---|
| Heavily parallelizable | Each step depends on the previous |
| Exceeds one context window | Fits comfortably in one context |
| Breadth-first (many directions) | Narrow and deep |
| Many complex tools | Agents would all need the same shared state |

Numbers: Opus-4 lead + Sonnet-4 subagents beat single Opus-4 by **90.2%** on research, but used **~15×** tokens (general agents ~4×); token usage explains **~80%** of the variance in success. Simple query = 1 agent, 3–10 tool calls; complex research = 10+ subagents.

---

## The loop spectrum: single call → workflow → agent → multi-agent

The confusion: "isn't every loop agentic?" No. **A loop alone isn't agentic — what matters is *who decides the next step*.**

| Tier | Loop? | Who drives the next step | Example |
|---|---|---|---|
| Single LLM call | none | — | S6 core extraction |
| **Workflow** | a loop **in your code** | **your code** (if/else, retry) | S6 validate→retry |
| **Agent** | the **agentic** loop | **the model** (it picks the next tool) | S5 review, S4 dev tools |
| Multi-agent | agentic + coordination | coordinator + subagents | S3 research |

> Agent = a loop the **model** drives. Workflow = a loop **your code** drives. The model filling one form then your code re-sending it on failure is a *workflow*, even though it loops.

**The test:** *"who decides what happens in the next iteration — the model, or my code?"* Model → agent. Your code → workflow. Nothing iterates → single call.

**Exam reflex:** pick the **simplest tier that works**. Reaching for an agent/multi-agent when a single call + workflow suffices is the over-engineering trap. If an extraction question offers "spawn a coordinator / subagents," it's almost always a distractor.

---

## CI/CD: where does Claude Code actually run? (S5)

The confusion: "where does the Claude that does CI/CD live?"

- **A "runner" is just a borrowed computer.** When a PR fires the pipeline, GitHub spins up a throwaway machine (usually a **container** — a walled-off slice of a server) in its own data centre, runs your steps, then deletes it. You never see it.
- **Two machines, two roles.** The **Claude Code CLI** runs *on that runner* (ephemeral, your pipeline). The **model** runs *on Anthropic's servers*, reached over HTTPS. The CLI is the hands; the API is the brain.

> The runner is a borrowed computer in GitHub's warehouse that types your commands for you, then disappears. The CLI lives there for 2 minutes; the model it phones lives elsewhere, permanently.

**Headless = `-p` / `--print`.** Normally Claude Code runs on *your* laptop, interactively. In CI there's no human to answer prompts, so you run it headless with `-p` or the job hangs waiting for input. (`CLAUDE_HEADLESS`, `--batch` = fake distractors.)

**The trigger isn't Claude.** A pipeline file you commit (`.github/workflows/*.yml`, `on: pull_request`) is what runs `claude -p` on every PR. *Claude doesn't watch for PRs; the CI system does.* Same pattern in S6: *Claude doesn't watch for documents; your backend's trigger (upload/cron/queue) does.*

**Not browser "client-side."** None of CI/CD is front-end. Everything runs on servers. The only "client/server" that applies is the API sense: **client = whoever makes the call** (Claude Code), **server = whoever answers** (the Claude API). "Client" ≠ browser here.

---

## What a "tool" really is — and tool_choice

The confusion: "does the backend use a tool to read the docs?" and "Claude decides what tools to call, right?"

**"Tool" = something declared to the model in the request (the `tools` array). Nothing else.**

| Thing | Declared to the model? | Is it a "tool"? |
|---|---|---|
| `extract_invoice` schema | yes (in `tools`) | **Yes** — even though no code runs behind it |
| your `readFile()`, validation, DB write | no | **No** — just your backend's functions |

> The test is **visibility to the model**, not whether code executes. Your backend reading the docs is *just code*, never a "tool."

**Two flavours of tool:**
- **Output/extraction tool** (`extract_invoice`) — a *form/schema*; no function runs; you read the model's filled-in arguments. Used purely to **force JSON**.
- **Action tool** (`process_refund`) — a schema *plus* a real function the SDK runs when the model calls it.

**`tool_choice` is a freedom dial** — resolves "but Claude decides which tool":

| `tool_choice` | Who decides | Use |
|---|---|---|
| `auto` (default) | **Claude decides** whether/which | agentic / conversational |
| `any` | Claude picks, but must call *some* tool | several schemas, unknown which |
| `{type:"tool",name}` | **You force** one specific tool | extraction — guarantee structure |
| `none` | no tools | force plain text |

> "Claude decides what tools to call" = the **default (`auto`)**. For extraction you *take the wheel* and force one tool — which is also *why extraction isn't agentic* (you removed its choice).

---

## What the Claude API actually does in extraction (the single call)

The confusion: "what is the API doing?" It does **one** thing: **messy text in → structured JSON out, one stateless call.**

1. You put the **document inside the request** (text, a PDF block, or a Files-API `file_id`) — the model doesn't fetch it.
2. The model **reads what's in the request**, is **forced** by `tool_choice` to emit a `tool_use` block matching your schema, **fills the values** (honest `null` where allowed), and **returns** (`stop_reason: "tool_use"`).
3. Then it **forgets** — stateless; the next doc is a blank slate.

**What it is NOT doing:** not reading the file, not checking values are correct, not looping, not remembering, not running any function. All of that is your backend.

> The API is a single "understand this and shape it" step. Reading, validating, retrying, routing, storing = your backend (the green boxes around the one model box).

---

## Confidence / escalation: a field you ask for, your code routes (S6 + S1/S5)

The confusion: "when does Claude communicate its certainty, and what makes the backend escalate?"

- **There's no automatic confidence score.** It exists **only if you add a `confidence` field to the schema.** The model then self-reports it **in the same `tool_use` response, alongside the data** — same moment, not a separate step.
- **The model emits signals; your backend decides.** It outputs a low score / `ambiguous` / `conflict_detected` / `extraction_status:"partial"`; *your code's if-statement* turns that into "route to a human."

> Don't let the model output `should_escalate:true` and trust it — that's the "trust the model's self-assessment" trap. It reports **evidence**; your **calibrated** rule does the escalating.

- **Raw confidence is poorly calibrated.** A `0.95` might mean 88% real accuracy in one context, 99% in another. So **calibrate against a labelled validation set**, then route. Use it to **route** review attention, **never as a hard gate**.
- **Stratified sampling** (include *high*-confidence items too) catches novel errors that low-confidence-only review misses.

> Same lesson in three scenarios: **self-reported confidence is unreliable until calibrated, and it's a routing aid, not a gate.** (S1 escalation, S5 review, S6 routing.) Any answer that's "use the model's raw confidence with a fixed cutoff" is the distractor; the one that adds "calibrated against labelled data" is right.

---

## MCP: resources vs tools (and is MCP heavyweight?)

The confusion: "the agent burns calls just discovering what schemas/issues exist — fix?" and "isn't MCP heavyweight?"

**An MCP server provides three things, not just tools:**

| Primitive | What | Analogy |
|---|---|---|
| **Tools** | actions the model *calls* (a round-trip each) | placing an order |
| **Resources** | **read-only catalogs** the agent can *see* without a call | glancing at the menu |
| Prompts | reusable instruction templates | a recipe card |

> **Discovery = reading a menu (Resource), not asking the waiter to describe every dish (Tools).** When the agent wastes calls *finding out what exists*, expose it as a **Resource**. (Not a `list_everything` mega-tool = still a call + anti-pattern; not CLAUDE.md = stale always-on bloat; not a cache = first-run cost + staleness.)

**Is MCP heavyweight?** Depends what you compare to:
- **Overkill** for a one-off, single-agent, static data you control → just use a prompt / function / CLI.
- **The *lighter* path** when it's an **external system** (GitHub/Jira/DB), **reused** across agents, and a **community server already exists** (use it — don't build). Connect once → all tools auto-discovered. Secrets via `${ENV_VAR}`; team config in **project `.mcp.json`** (user scope `~/.claude.json` is private — the "teammate missing the server" trap).

> Built-in tools touch the *code*; MCP servers reach the *outside world*. Both are "tools" to the model — keep ~4–5 per agent, describe them clearly. A polymorphic `execute_action` enum kills tool-selection signal → prefer **dedicated tools**.

---

## The built-in toolbox: Grep vs Glob, Edit anchors, atomic Write (S4)

**Grep vs Glob:** *Grep finds what's INSIDE files; Glob finds files by their NAMES.* (Find callers → Grep. Find `*.test.ts` → Glob.) Don't read everything upfront — go **Grep → Read → Grep**, narrowing.

**Edit "anchor":** Edit doesn't use line numbers — it finds an **exact chunk of text you give it (the anchor)** and replaces it. The anchor must be **unique**, or you get a non-unique-match error. *Recovery ladder:*
1. **Extend the anchor** (add surrounding lines) → if content can be made unique.
2. If content recurs and can't be unique → **target by line number** (`sed`), since only *position* disambiguates.
3. **replace-all** → only if you genuinely want *every* occurrence changed.
4. Read+Write the whole file → last resort (heavy; exam penalises it for small edits).

**The atomic-Write exception:** normally prefer surgical **Edit** over **Write**. BUT when a **malformed intermediate state is dangerous** (a service **hot-reloads** the file; a watcher reads on every change), build the **whole correct file in memory and Write it once** — one atomic valid→valid swap. Multiple Edits/seds = multiple writes = multiple reloads of half-updated, possibly-inconsistent states.

> Default: small change → surgical Edit. But "a partial state crashes it / hot-reload" → single atomic Write. **Atomicity beats minimalism when intermediate states are seen.**

---

## False positives (S5)

A **false positive** = the reviewer flags something as a problem **when it isn't** — a false alarm (e.g. "rename this variable," a formatting nit). Opposite of a **false negative** = a real bug it *missed*.

> Why the CI scenario obsesses over them: a flood of harmless false alarms makes developers **mute the bot entirely** — so the one real null-deref gets ignored too. "Minimise false positives" is really *protect developer trust*. Fix with **explicit categorical criteria** (report bugs/security, skip style), not a vague "be conservative" or a confidence filter.



<!-- ======================================================= -->
# ===== FILE: practical-test-questions.md =====
<!-- ======================================================= -->

# Practical Test Questions

52 questions with answers and explanations. Source: paullarionov/claude-certified-architect (practical_test_en.html).

---

## Scenario: Multi-Agent Research System

### Q1 — Conflicting statistics from credible sources

Document analysis agent finds contradictory statistics (40% vs 12% growth) from credible sources. How should the agent handle this?

A) Select the more recent statistic and discard the older value
B) Flag the conflict and halt analysis until the coordinator resolves it
C) Average the two values and note the discrepancy
**D) Complete analysis with both numbers, explicitly annotate the conflict with source attribution, and let the coordinator decide how to reconcile the data before passing to synthesis.**

**Answer: D** — Preserves separation of responsibilities. The analysis agent completes work without blocking, preserves both values with clear attribution, and lets the coordinator reconcile with broader context.

---

### Q2 — Next step after web-search and document-analysis agents return results

A) The web-search agent sends results directly to the document analysis agent for cross-referencing
B) The coordinator combines both result sets and sends a summary to the synthesis agent
**C) The coordinator passes both sets of results to the synthesis agent for a unified integration.**
D) Both agents independently send their results to the synthesis agent simultaneously

**Answer: C** — In a coordinator–subagent architecture, the coordinator forwards both result sets to the synthesis agent for centralised integration, preserving control and ensuring high-quality merging.

---

### Q3 — Document analysis subagent fails on corrupted PDFs, password-protected files, and parsing hangs

A) Terminate the entire workflow when any document fails to process
B) Implement unlimited retries until the document is successfully parsed
C) Skip all failed documents silently and continue with successfully processed ones
**D) Implement local recovery in the subagent for transient failures and escalate to the coordinator only errors it cannot resolve, including attempted steps and partial results.**

**Answer: D** — Handle errors at the lowest level capable of resolving them. Local recovery reduces coordinator workload while escalating truly unrecoverable issues with full context.

---

### Q4 — System covers only visual art, missing music, literature, and film

A) The synthesis agent is not combining results from all subagents correctly
B) The web-search agent's queries are too narrow and not returning diverse results
**C) The coordinator's task decomposition is too narrow, assigning subagents work that does not cover all relevant areas.**
D) The document analysis agent is filtering out non-visual creative industry sources

**Answer: C** — The coordinator decomposed a broad topic into only visual-art subtasks, missing other sectors. Since subagents executed correctly within their assignments, the narrow decomposition is the root cause.

---

### Q5 — Web-search agent returns results for only 3 of 5 requested source categories

A) Retry all source categories with different search queries
B) Halt synthesis until all 5 source categories return results
C) Use only the 3 available source categories and discard the synthesis requirement
**D) Structure the synthesis output with coverage annotations that indicate which conclusions are well-supported and where gaps exist due to unavailable sources.**

**Answer: D** — Coverage annotations implement graceful degradation with transparency, preserving value from completed work while propagating uncertainty to enable informed decisions about confidence.

---

### Q6 — Document analysis subagent encounters a corrupted PDF

**A) Return an error with context to the coordinator agent, allowing it to decide how to proceed.**
B) Attempt to parse the document multiple times before reporting failure
C) Skip the document and continue processing other documents
D) Terminate the entire research workflow to maintain data integrity

**Answer: A** — Returning an error with context lets the coordinator make informed decisions — skip the file, try alternative parsing, or notify the user — while maintaining visibility into the failure.

---

### Q7 — "Analyse the uploaded quarterly report" misrouted to web-search agent 45% of the time

A) Add few-shot examples showing which agent to route document analysis requests to
**B) Rename the web-search tool to `extract_web_results` and update its description to "processes and returns information retrieved from web search and URLs."**
C) Create a new routing classifier that detects whether a request involves a document or web search
D) Merge both tools into a single unified tool that handles both document analysis and web search

**Answer: B** — Renaming removes semantic overlap between tool names and descriptions, making each tool's purpose unambiguous and enabling the coordinator to reliably distinguish document analysis from web search.

---

### Q8 — Colleague proposes document analysis agent send results directly to synthesis agent, bypassing the coordinator

**A) The coordinator can observe all interactions, handle errors uniformly, and decide what information each subagent should receive.**
B) The synthesis agent would receive conflicting information without a coordinator to resolve conflicts
C) Direct communication between subagents would increase latency due to additional handoffs
D) The document analysis agent might send incomplete results without coordinator validation

**Answer: A** — The coordinator pattern provides centralised visibility, uniform error handling, and fine-grained control over information distribution — the primary advantages of a star-shaped communication topology.

---

### Q9 — Web-search subagent times out while researching a complex topic

**A) Return structured error context to the coordinator including the failure type, the query executed, any partial results, and potential alternative approaches.**
B) Implement automatic retry with exponential backoff within the subagent until the search succeeds
C) Return an empty result set marked as successful to avoid disrupting the research workflow
D) Propagate the timeout exception to a top-level error handler that terminates the entire workflow

**Answer: A** — Structured error context gives the coordinator everything needed to make intelligent recovery decisions (retry with modified query or continue with partial results), preserving maximum context for informed decision-making.

---

### Q10 — Document analysis agent with `fetch_url` tool downloads search engine results pages (behaviour meant for web-search agent)

**A) Replace `fetch_url` with a `load_document` tool that validates that URLs point to document formats.**
B) Add system prompt instructions specifying that `fetch_url` should only be used for document URLs
C) Implement a post-processing filter to detect and discard search engine results pages
D) Add few-shot examples showing the correct usage of `fetch_url` for document retrieval only

**Answer: A** — Replacing a general-purpose tool with a document-specific tool fixes the root cause by constraining capability at the interface level, making undesired search behaviour impossible rather than merely discouraged.

---

### Q11 — Web-search and document analysis agents investigate the same subtopics, causing substantial duplication

A) Add instructions telling agents to check with each other before investigating a subtopic
**B) The coordinator explicitly partitions the research space before delegating, assigning each agent distinct subtopics or source types.**
C) Implement a shared state mechanism that allows agents to mark subtopics as "in progress"
D) Run the agents sequentially rather than in parallel to prevent duplicate investigation

**Answer: B** — Explicit partitioning before delegating addresses the root cause — unclear task boundaries — before any work begins, preserving parallelism while preventing duplicated effort and wasted tokens.

---

### Q12 — Three source categories with different outcomes: papers returned, "0 results" for industry reports, patent databases time out

A) Treat all three outcomes as failures and retry all three with different queries
B) Mark all three as successful since the queries were executed without system errors
C) Terminate the research workflow since the required sources are unavailable
**D) Distinguish access failures (timeout) that require a retry decision from valid empty results ("0 results") that represent successful queries.**

**Answer: D** — A timeout (access failure) and "0 results" (valid empty result) are semantically different outcomes requiring different responses. Distinguishing them allows the coordinator to retry timeouts while accepting "0 results" as valid.

---

### Q13 — Synthesis agent with ~75K token input reliably cites first 15K tokens but often misses critical findings in middle 50K tokens

A) Increase the model's context window to ensure all input is processed equally
B) Truncate the input to the first 50K tokens to stay within the model's reliable processing range
**C) Place a key-findings summary at the start of the aggregated input and organise detailed results with explicit section headings for easier navigation.**
D) Split the input into multiple smaller requests and combine the synthesis results afterwards

**Answer: C** — Key-findings summary at the start leverages primacy effects so critical information sits in the most reliably processed position. Explicit section headings help the model navigate and attend to mid-input content.

---

### Q14 — Combined output totals 155K tokens, but synthesis agent performs best with inputs under 50K tokens

**A) Modify upstream agents to return structured data (key facts, quotes, relevance scores) instead of verbose content and reasoning.**
B) Implement chunking to split the input into multiple synthesis requests and combine the outputs
C) Summarise each agent's output to reduce token count before passing to synthesis
D) Switch to a model with a larger context window to accommodate the full input

**Answer: A** — Modifying upstream agents to return structured data fixes the root cause by reducing token volume at the source while preserving essential information, avoiding bulky page content and reasoning traces.

---

### Q15 — Synthesis agent needs verification; currently returns to coordinator for web-search, adding 2–3 loops and 40% latency. 85% are simple fact checks, 15% require deeper research

A) Move all verification to the coordinator to reduce synthesis agent complexity
B) Give the synthesis agent full access to all web-search tools for direct verification
C) Implement a caching layer to store verification results for reuse across research sessions
**D) Give the synthesis agent a limited-scope `verify_fact` tool for simple checks, while routing complex verifications through the coordinator to the web-search agent.**

**Answer: D** — Limited-scope tool lets the synthesis agent handle 85% of simple checks directly, eliminating most loops, while preserving the coordinator delegation path for 15% of complex verifications.

---

## Scenario: Claude Code for Continuous Integration

### Q16 — Claude outputs narrative paragraphs; team wants structured data (file path, line number, severity, fix) for automated PR comments

A) Add detailed instructions in the system prompt specifying the exact output format required
**B) Use the CLI flags `--output-format json` and `--json-schema` to enforce structured findings, then parse the output to post inline comments via the GitHub API.**
C) Post-process Claude's narrative output using regex to extract structured information
D) Use few-shot examples in the prompt to demonstrate the desired output format

**Answer: B** — CLI flags enforce structured output at the CLI level, guaranteeing well-formed JSON with required fields that can be reliably parsed and posted as inline PR comments via GitHub API.

---

### Q17 — Non-obvious issues only caught when another team member reviews (independent of the generating session)

**A) Run a second independent instance of Claude Code to review the changes without access to the generator's reasoning.**
B) Extend the review prompt to explicitly ask Claude to identify non-obvious issues and hidden edge cases
C) Implement a multi-pass review where Claude reviews its own output multiple times
D) Add more detailed review criteria to CLAUDE.md to guide Claude towards catching non-obvious issues

**Answer: A** — A second independent instance without access to the generator's reasoning directly addresses the root cause by avoiding confirmation bias. This "fresh eyes" perspective mirrors human peer review.

---

### Q18 — Code review component is iterative (Claude analyses code then requests related files via tool calls). Evaluating batch processing to reduce cost

A) Batch processing would work but requires implementing a custom polling mechanism
**B) The asynchronous model cannot execute tools mid-request and return results for Claude to continue analysis.**
C) Batch processing introduces unacceptable latency for code review workflows
D) Batch processing cannot handle the variable number of tool calls in iterative reviews

**Answer: B** — The asynchronous Batch API model has no mechanism to intercept a tool call during a request, execute the tool, and return results for Claude to continue analysis. This is fundamentally incompatible with iterative tool-calling workflows.

---

### Q19 — Three analyses: (1) fast PR style checks blocking merge, (2) weekly security audits, (3) nightly test-case generation. Batch API offers 50% savings but up to 24 hours

A) Use the Message Batches API for all three to maximise cost savings
**B) Use synchronous calls for PR style checks; use the Message Batches API for weekly security audits and nightly test generation.**
C) Use the Message Batches API for weekly security audits only; keep synchronous calls for the other two
D) Use synchronous calls for all three to maintain consistent response quality

**Answer: B** — PR style checks block developers and require immediate responses via synchronous calls, while weekly and nightly tasks have flexible deadlines tolerating up to 24-hour batch windows.

---

### Q20 — Feedback is not actionable; findings lack specific suggestions. Detailed instructions produce variable output

A) Implement a two-stage process: first identify issues, then generate specific fix suggestions
B) Add explicit criteria defining what constitutes actionable feedback in CLAUDE.md
C) Use structured output format to enforce consistent finding structure
**D) Add 3–4 few-shot examples showing the exact required format: identified issue, location in code, concrete fix suggestion.**

**Answer: D** — Few-shot examples are most effective for achieving consistent output format when instructions alone produce variable results, giving the model a concrete pattern to follow.

---

### Q21 — Two review modes: pre-merge commit hook (blocking) and deep analysis (overnight, polling, posts to PR). Want to use Batch API (50% savings, up to 24 hours)

A) Both the commit hook and deep analysis
**B) Only the deep analysis.**
C) Only the commit hook
D) Neither; iterative tool-calling is incompatible with batch processing

**Answer: B** — Deep analysis is ideal for batch processing because it already runs overnight, tolerates delay, and uses a polling model before publishing results — matching the asynchronous, polling-based architecture of the Batch API.

---

### Q22 — Review analyses comments and docstrings. Instruction: "check that comments are accurate and up to date." Flags TODO markers while missing comments describing behaviour code no longer implements

A) Add examples showing which comment patterns should and should not be flagged
B) Instruct Claude to focus only on comments in areas of recent code changes
C) Add instructions to ignore TODO markers and other known false-positive patterns
**D) Specify explicit criteria: flag comments only when the behaviour they claim contradicts the code's actual behaviour.**

**Answer: D** — Explicit criteria directly address the root cause by replacing a vague instruction with a precise definition of what constitutes a problem, reducing false positives on acceptable patterns.

---

### Q23 — Inconsistent severity ratings — similar issues rated differently across PRs. Developers dismiss findings without reading

**A) Temporarily disable high-false-positive categories (style, naming, documentation) and keep only high-precision categories while improving prompts.**
B) Add calibration examples showing correct severity ratings for different issue types
C) Implement a confidence score system where Claude rates its own certainty for each finding
D) Switch to a deterministic severity calculation based on predefined rules in CLAUDE.md

**Answer: A** — Temporarily disabling noisy categories immediately stops trust erosion by removing findings that cause developers to dismiss everything, while preserving high-precision categories.

---

### Q24 — Automated review generates test-case suggestions; 6 of 10 duplicate scenarios already covered

**A) Include the existing test file in context so Claude can determine what scenarios are already covered.**
B) Add instructions to avoid common test patterns that are likely already covered
C) Implement a post-processing step to deduplicate suggestions against existing tests
D) Generate more suggestions and rely on developers to identify which ones are duplicates

**Answer: A** — Including the existing test file fixes the root cause: Claude can only avoid suggesting already-covered scenarios if it knows what tests already exist.

---

### Q25 — After initial review identifies 12 findings, developer pushes commits to address issues. Re-running produces 8 findings with 5 duplicates on already-fixed code

A) Run the review only on changed files to avoid re-analysing previously reviewed code
B) Implement a finding ID system to track which issues have been addressed across review runs
C) Use git diff to provide Claude only with code changes since the last review
**D) Include previous review findings in context and instruct Claude to report only new or still-unresolved issues.**

**Answer: D** — Including prior review findings lets Claude distinguish new problems from those already addressed in recent commits, preserving thoroughness while avoiding redundant feedback on fixed code.

---

### Q26 — Pipeline runs `claude "Analyse this pull request for security issues"` but job hangs waiting for interactive input

A) Set environment variable `CLAUDE_HEADLESS=true` before running
**B) Add the `-p` flag: `claude -p "Analyse this pull request for security issues"`**
C) Redirect stdin from /dev/null: `claude "Analyse..." < /dev/null`
D) Add the `--batch` flag: `claude --batch "Analyse..."`

**Answer: B** — The `-p` (or `--print`) flag is the documented way to run Claude Code non-interactively, processing the prompt, printing results to stdout, and exiting without waiting for user input.

---

### Q27 — Single-pass review of 14-file PR produces inconsistent results: shallow on some files, missed bugs, contradictory feedback across files

A) Switch to a higher-tier model with a larger context window to process all 14 files simultaneously
**B) Split into focused passes: review each file individually for local issues, then run a separate integration-oriented pass to examine cross-file data flows.**
C) Require developers to split large PRs into smaller submissions before automated review runs
D) Run three independent review passes on the full PR and only flag issues appearing in at least two of three runs

**Answer: B** — Focused per-file passes address attention dilution by ensuring consistent depth and reliable local issue detection. A separate integration pass then covers cross-file concerns.

---

### Q28 — 15 findings per PR with 40% false-positive rate. Bottleneck is investigation time. Stakeholders rejected filtering findings before developers see them

**A) Require Claude to include its rationale and confidence estimate directly in each finding.**
B) Implement a two-tier system where only high-confidence findings are shown by default
C) Add more detailed review criteria to CLAUDE.md to reduce false positives at the source
D) Create a feedback mechanism where developers can mark findings as false positives to improve future reviews

**Answer: A** — Including rationale and confidence directly in each finding reduces investigation time by letting developers quickly triage without opening each finding, while maintaining visibility of all findings.

---

### Q29 — False-positive rates: security/correctness 8%, performance 18%, style/naming 52%, documentation 48%. Developers dismiss findings due to perceived inaccuracy

**A) Temporarily disable high-false-positive categories (style, naming, documentation) and keep only high-precision categories while improving prompts.**
B) Add a confidence threshold so only high-confidence findings are shown to developers
C) Implement a voting system where multiple Claude instances must agree before a finding is shown
D) Reduce the review scope to only security and correctness issues permanently

**Answer: A** — Temporarily disabling noisy categories immediately stops trust erosion while preserving high-precision categories. It's a targeted intervention, not a permanent reduction in scope.

---

### Q30 — Two workflows: blocking pre-merge check and overnight technical debt report. Manager proposes moving both to Batch API (50% savings)

A) Use batch processing for the pre-merge check only; keep synchronous for technical debt reports
B) Switch both to batch processing with status polling to check for completion
**C) Use batch processing only for technical debt reports; keep synchronous calls for pre-merge checks.**
D) Keep synchronous calls for both to ensure consistent response quality

**Answer: C** — Message Batches API can take up to 24 hours with no latency SLA, acceptable for overnight reports but unacceptable for blocking pre-merge checks where developers wait.

---

## Scenario: Code Generation with Claude Code

### Q31 — Implementing function to transform API responses. After two iterations, output structure doesn't match — fields nested differently, timestamps formatted incorrectly. Prose descriptions interpreted differently each time

A) Switch to planning mode to get Claude to ask clarifying questions about the expected output
**B) Provide 2–3 concrete input-output examples showing the expected transformation for representative API responses.**
C) Add more detailed natural language descriptions specifying the exact field names and nesting structure
D) Use structured output with a JSON schema defining the exact output format

**Answer: B** — Concrete input-output examples remove ambiguity inherent in prose descriptions by showing Claude the exact expected transformation results, directly addressing the root cause of misinterpretation.

---

### Q32 — Adding Slack as new notification channel. Existing patterns for email, SMS, push. Slack offers fundamentally different approaches (incoming webhooks, bot tokens, Slack Apps). Task says "add Slack support" without specifying

A) Implement the simplest approach (incoming webhooks) and document the decision in code comments
**B) Switch to planning mode to explore integration options and architectural implications, then present a recommendation before implementation.**
C) Ask Claude to implement all three approaches and choose the best one after seeing the results
D) Proceed with direct execution using the most common Slack integration pattern

**Answer: B** — Slack integration has multiple valid approaches with significantly different architectural implications, and requirements are ambiguous. Planning mode lets you evaluate trade-offs before committing to implementation.

---

### Q33 — CLAUDE.md grown to 400+ lines mixing TypeScript conventions, testing guidance, API patterns, deployment, and migration procedures. Want Claude to always follow coding standards and testing conventions, but apply other guidance only when doing those tasks

A) Split CLAUDE.md into separate files using `@import` statements for each topic area
B) Create separate CLAUDE.md files in each relevant subdirectory for domain-specific guidance
C) Use `.claude/rules/` files with glob patterns to apply guidance based on file type
**D) Keep universal standards in CLAUDE.md and create Skills for workflow-specific guidance (PR review, deploy, migrations) with trigger keywords.**

**Answer: D** — CLAUDE.md content loads in every session, ensuring coding standards always apply, while Skills are invoked on demand when Claude detects trigger keywords — ideal for workflow-specific guidance that shouldn't always be in context.

---

### Q34 — Task: restructure monolithic application into microservices. Impacts dozens of files. Requires decisions about service boundaries and module dependencies

**A) Switch to planning mode to explore the codebase, understand dependencies, and design the implementation approach before making changes.**
B) Start with direct execution and make changes incrementally, letting implementation reveal natural service boundaries
C) Use direct execution with comprehensive upfront instructions detailing exactly how each service should be structured
D) Begin in direct execution mode and only switch to planning mode if you encounter unexpected complexity

**Answer: A** — Planning mode allows safe exploration and informed decisions about boundaries before committing to potentially expensive changes across many files.

---

### Q35 — Team created `/analyse-codebase` skill. After running, Claude becomes less responsive and loses context of the original task

**A) Add `context: fork` in the skill frontmatter to run the analysis in an isolated subagent context.**
B) Add instructions at the end of the skill to summarise findings concisely
C) Break the skill into smaller, more focused analysis tasks
D) Increase the context window to accommodate the large analysis output

**Answer: A** — `context: fork` runs analysis in an isolated subagent context so large output doesn't pollute the main session's context window and Claude doesn't lose track of the original task.

---

### Q36 — Team uses `/commit` skill in `.claude/skills/commit/SKILL.md`. Developer wants to customise for personal workflow without affecting teammates

A) Create a fork of the project skill with a different name like `/my-commit`
B) Modify the project skill and document the personal customisations in comments
**C) Create a personal version at `~/.claude/skills/commit/SKILL.md` with the same name.**
D) Add conditional logic to the project skill based on environment variables

**Answer: C** — Personal skills take precedence over project skills with the same name, allowing the developer to customise their workflow while maintaining the familiar command name.

---

### Q37 — Three developers follow "always include comprehensive error handling" guidance; fourth developer (new) does not. All work in same repo

**A) The guidance lives in the original developers' user-level `~/.claude/CLAUDE.md` files, not in the project `.claude/CLAUDE.md`. Move the instruction to the project-level file so all team members receive it.**
B) The new developer's Claude Code installation may be outdated — update to the latest version
C) The new developer needs to run `/memory` to reload the project conventions
D) The guidance may conflict with the new developer's personal CLAUDE.md settings

**Answer: A** — If guidance was added only to user-level configs, new team members won't receive it. Moving it to project-level ensures all current and future team members automatically get the guidance.

---

### Q38 — Including 2–3 full endpoint implementation examples significantly improves consistency when generating new API endpoints, but context is only useful for endpoint creation, not debugging or other API work

A) Add the examples to CLAUDE.md under an "API Endpoint Patterns" section
B) Create a `.claude/rules/` file with glob patterns matching API endpoint files
C) Include the examples in the system prompt for all API-related Claude interactions
**D) Create a skill that references the endpoint examples and contains pattern-following instructions, invoked on demand via a slash command.**

**Answer: D** — A skill invoked on demand loads example context only when generating new endpoints, not during unrelated tasks, keeping the main context clean while preserving high-quality generation when needed.

---

### Q39 — `/migration` skill takes migration name via `$ARGUMENTS`. Three issues: (1) developers run without arguments causing poorly named files, (2) skill uses schema details from unrelated prior conversations, (3) developer accidentally ran destructive test cleanup

A) Add validation logic at the start of the skill to check if arguments are provided
**B) Add `argument-hint` in frontmatter to request required parameters, use `context: fork` to isolate execution, and restrict `allowed-tools` to file-write operations.**
C) Add documentation comments to the skill explaining the required arguments and safe usage
D) Implement a confirmation prompt before the skill performs any destructive operations

**Answer: B** — `argument-hint` improves argument entry, `context: fork` prevents context leakage from prior conversations, and `allowed-tools` constrains the skill to safe file-writing operations, preventing destructive actions.

---

### Q40 — Codebase has different coding conventions by area: React (functional/hooks), API handlers (async/await, specific error handling), database models (repository pattern). Tests distributed next to code

A) Create a separate CLAUDE.md file in each major directory (components/, api/, models/) containing area-specific conventions
B) Add all conventions to the root CLAUDE.md with clear section headers for each area
C) Create separate skills for each code area that include the relevant conventions
**D) Create rule files under `.claude/rules/` with YAML frontmatter specifying glob patterns to conditionally apply conventions based on file paths.**

**Answer: D** — `.claude/rules/` files with YAML frontmatter and glob patterns enable deterministic, path-based convention application regardless of directory structure. This is the most supported approach for cross-cutting patterns.

---

### Q41 — Want to create custom slash command `/review` running team's standard code review checklist, available to every developer when they clone/update the repository

A) Add the command definition to the root CLAUDE.md file
**B) In the project repository under `.claude/commands/`.**
C) In each developer's personal `~/.claude/commands/` directory
D) In a `.claude/config.json` file with a `commands` array

**Answer: B** — Putting custom slash commands under `.claude/commands/` inside the project repository ensures they are version-controlled and automatically available to every developer who clones or updates the repo.

---

### Q42 — Team's CLAUDE.md grew beyond 500 lines mixing TypeScript conventions, testing guidance, API patterns, and deployment procedures. Developers find it hard to locate and update the right sections

A) Split CLAUDE.md into multiple files linked with `@import` statements
**B) Create separate Markdown files in `.claude/rules/`, each covering one topic (e.g., `testing.md`, `api-conventions.md`).**
C) Move non-essential guidance to a separate `CLAUDE-reference.md` file
D) Use collapsible sections in CLAUDE.md to reduce visual complexity

**Answer: B** — Claude Code supports `.claude/rules/` directory where you can create separate Markdown files for topical guidance, allowing teams to organise large instruction sets into focused, maintainable modules.

---

### Q43 — `/explore-alternatives` skill for brainstorming. After running, subsequent responses reference rejected approaches or retain exploration context

A) Add instructions at the end of the skill to explicitly discard all alternatives that were not chosen
**B) Add `context: fork` in the skill frontmatter.**
C) Summarise the chosen approach at the end of the skill to anchor Claude's context
D) Clear conversation history after running the skill

**Answer: B** — `context: fork` runs the skill in an isolated subagent context so exploration discussions don't pollute the main conversation history, preventing rejected approaches from influencing subsequent implementation work.

---

### Q44 — Team wants to add GitHub MCP server for PR search and CI status. Six developers have personal GitHub tokens. Want consistent tooling without committing credentials

A) Add the server to each developer's `~/.claude.json` with their personal GitHub token
B) Store GitHub tokens in a `.env` file that each developer creates locally
**C) Add the server to the project `.mcp.json` using environment variable substitution (`${GITHUB_TOKEN}`) for auth and document the required environment variable in the project README.**
D) Create a shared service account with a single GitHub token stored in the project `.mcp.json`

**Answer: C** — A project `.mcp.json` with environment variable substitution provides a single version-controlled source of truth for MCP configuration while letting each developer supply credentials via environment variables.

---

### Q45 — Adding error-handling wrappers across 120-file codebase. Phase 1: discover all call sites (generates large output). Phase 2: collaboratively design approach. Phase 3: implement consistently

**A) Use an Explore subagent for Phase 1 to isolate verbose discovery output and return a summary, then continue Phases 2–3 in the main conversation.**
B) Run all three phases sequentially in the same conversation to maintain context continuity
C) Use planning mode for all three phases to prevent premature implementation
D) Start with a fresh conversation for each phase to ensure clean context

**Answer: A** — An Explore subagent isolates verbose discovery output in a separate context and returns only a concise summary to the main conversation, preserving the main context window for collaborative design and consistent implementation phases.

---

## Scenario: Customer Support Resolution Agent

### Q46 — Agent often calls `get_customer` when users ask about order status, even though `lookup_order` would be appropriate

A) Add few-shot examples showing the correct tool to use for order status questions
B) Modify the system prompt to explicitly list when each tool should be used
C) Implement a routing classifier that pre-selects the appropriate tool based on request keywords
**D) Check the tool descriptions to ensure they clearly differentiate each tool's purpose.**

**Answer: D** — Tool descriptions are the primary input the model uses to decide which tool to call. When an agent consistently picks the wrong tool, the first diagnostic step is verifying that tool descriptions clearly separate each tool's purpose and usage boundaries.

---

### Q47 — Single-issue requests have 94% accuracy; multi-issue requests drop to 58%. Agent usually solves only one issue or mixes parameters across requests

A) Implement a pre-processing step to split multi-issue requests into separate single-issue requests
B) Add explicit instructions to the system prompt for handling multiple issues in a single request
**C) Add few-shot examples to the prompt demonstrating correct reasoning and tool sequencing for multi-issue requests.**
D) Deploy a separate specialised agent for handling multi-issue requests

**Answer: C** — Few-shot examples demonstrating correct reasoning and tool sequencing for multi-issue requests are most effective because the agent already performs well on single issues — what it needs is guidance on the decomposition pattern.

---

### Q48 — Simple requests resolve in 3–4 tool calls with 91% success; complex requests average 12+ calls with 54% success — agent investigates sequentially, fetching redundant customer data

A) Add caching for customer data lookups to eliminate redundant fetch operations
B) Implement a pre-processing step that fetches all potentially relevant data before starting investigation
**C) Decompose the request into separate issues, then investigate each in parallel using shared customer context before synthesising a final resolution.**
D) Increase the maximum number of tool calls allowed for complex requests

**Answer: C** — Decomposing into separate issues and investigating in parallel with shared customer context eliminates redundant data retrieval by reusing shared context across issues and reduces total tool-call loops.

---

### Q49 — 55% first-contact resolution (target: 80%). Agent escalates simple cases (standard replacements with photo proof) while handling complex situations requiring policy exceptions autonomously

A) Implement a confidence scoring system where the agent escalates when confidence falls below 70%
B) Deploy a separate classifier model trained on historical tickets to predict escalation need
**C) Add explicit escalation criteria to the system prompt with few-shot examples showing when to escalate versus resolve autonomously.**
D) Implement sentiment analysis to detect customer frustration levels and auto-escalate on high negative sentiment

**Answer: C** — Explicit escalation criteria with few-shot examples directly address the root cause — unclear decision boundaries between simple and complex cases — without extra infrastructure.

---

### Q50 — After calling `get_customer` and `lookup_order`, agent has all system data but still faces uncertainty. When is calling `escalate_to_human` most justified?

A) A customer requests a replacement for a damaged item, and the agent has successfully verified the damage via the photo upload tool
B) A customer asks about their order status, but the tracking information shows the package as "in transit" for 12 days
**C) A customer requests competitor price matching. Your policies allow price adjustments for price drops on your own site within 14 days, but say nothing about competitor prices. Agent should escalate for policy interpretation.**
D) A customer requests a refund for an order placed 25 days ago, and the refund policy states refunds are only available within 30 days

**Answer: C** — This is a genuine policy gap. The agent must not invent policy and should escalate for human judgment on how to interpret or extend existing rules.

---

### Q51 — In 12% of cases, agent skips `get_customer` and calls `lookup_order` directly using customer-provided name, leading to misidentified accounts and incorrect refunds

A) Add few-shot examples showing the agent always calling `get_customer` first
B) Enhance the system prompt to state that customer verification via `get_customer` is mandatory before any order operations
**C) Add a programmatic precondition that blocks `lookup_order` and `process_refund` until `get_customer` returns a verified customer identifier.**
D) Implement a routing classifier that enables only the subset of tools appropriate for each request type

**Answer: C** — A programmatic precondition provides a deterministic guarantee that required sequencing is followed, eliminating the possibility of skipping verification regardless of LLM behaviour.

---

### Q52 — Complex billing disputes or multi-order returns show 15% lower satisfaction than simple cases — even when technically correct. Agent provides accurate solutions but inconsistently explains rationale

**A) Add a self-critique stage where the agent evaluates a draft response for completeness — ensuring it resolves the customer's issue, includes relevant context, and anticipates follow-up questions.**
B) Add few-shot examples showing complete responses for complex billing disputes and multi-order returns
C) Implement a structured response template that the agent must follow for complex cases
D) Add explicit instructions to always explain the reasoning behind decisions in the system prompt

**Answer: A** — A self-critique stage addresses inconsistent explanations by ensuring draft responses include all necessary context and next steps before final delivery.



<!-- ======================================================= -->
# ===== FILE: practice-exam-questions.md =====
<!-- ======================================================= -->

# Official Practice Exam Questions (captured)

Questions from the Anthropic CCA-F **Practice Exam** on Skilljar, captured during a study session on 2026-06-17. Grouped by scenario, verbatim.

**Note on answers:** the practice exam did not expose an answer key at capture time. The "Assessed answer" lines below are *Claude's assessment*, not the official key — confirm against the platform's post-submission feedback. They follow the exam's consistent logic (programmatic enforcement > prompts; proportionate fix before added infrastructure; match mechanism to constraint).

These are the reference level for difficulty calibration: [mock-exam.html](mock-exam.html) is being tuned to sit a notch harder than these.

---

## Scenario: Code Generation with Claude Code

### CG1 — Skill leaking exploration context
You're creating a custom `/explore-alternatives` skill that your team uses to brainstorm and evaluate different implementation approaches before committing to one. However, developers report that after running this skill, Claude's subsequent responses are influenced by the exploration discussion—sometimes referencing abandoned approaches or maintaining exploratory context that confuses actual implementation work. What's the most effective way to configure this skill?

- A) Split the skill into two separate skills—`/explore-start` and `/explore-end`—to demarcate when exploration context should be discarded.
- B) Create the skill in `~/.claude/skills/` instead of `.claude/skills/`.
- C) Add `context: fork` to the skill's frontmatter.
- D) Use the `!` prefix in the skill to execute the exploration logic as a bash subprocess.

**Assessed answer: C** — `context: fork` runs the skill in an isolated sub-agent so its exploratory discussion never pollutes the main session. A is a workaround that still runs in-context; B changes scope, not isolation; D misuses bash execution.

### CG2 — Three-phase error-handling task, verbose discovery
You're adding error handling wrappers to external API calls across a 120-file codebase. Three phases: (1) discovering all API call locations/patterns, (2) designing the approach collaboratively, (3) implementing wrappers consistently. During Phase 1, Claude generates verbose output listing hundreds of call sites; context fills rapidly before discovery finishes. Most effective approach to complete this while maintaining implementation consistency?

- A) Continue all phases in the main conversation, using `/compact` periodically.
- B) Define the pattern in CLAUDE.md, then process files in batches across multiple sessions, relying on the shared memory file.
- C) Switch to headless mode with `--continue`, passing explicit context summaries between batch invocations.
- D) Use the Explore subagent for Phase 1 to isolate verbose output and return a summary, then continue Phases 2–3 in the main conversation.

**Assessed answer: D** — Explore subagent isolates the verbose discovery and returns a summary, preserving main-context for the collaborative design + consistent implementation. A is reactive; B/C fragment the collaborative phase across sessions.

### CG3 — Analysis skill makes session unresponsive
Your team created an `/analyze-codebase` skill performing comprehensive analysis—dependency scanning, test coverage, code quality metrics. After running it, members report Claude becomes less responsive and loses track of their original task. Most effective fix while preserving full analysis capability?

- A) Add `context: fork` to run the analysis in an isolated sub-agent context.
- B) Add `model: haiku` to use a faster model for the analysis.
- C) Split the skill into three smaller skills that each generate less output.
- D) Add instructions to compress all outputs into a brief summary before displaying.

**Assessed answer: A** — `context: fork` keeps the full analysis but isolates its output from the main session, preserving capability and responsiveness. B trades quality; C fragments without fixing context pollution; D loses analysis detail.

---

## Scenario: Multi-Agent Research System

### MA1 — Combined inputs exceed synthesis budget
Combined outputs from the web search agent (85K tokens incl. page content) and document analysis agent (70K tokens incl. reasoning chains) total 155K, but synthesis performs optimally under 50K. Most effective solution?

- A) Modify upstream agents to return structured data (key facts, citations, relevance scores) instead of verbose content and reasoning.
- B) Have synthesis process findings in sequential batches, maintaining running state between calls.
- C) Store findings in a vector database and give synthesis retrieval tools to query during its work.
- D) Add an intermediate summarization agent that condenses findings before passing to synthesis.

**Assessed answer: A** — Fix it at the source: upstream agents return structured key facts + citations, cutting tokens while preserving provenance. D adds a lossy step and another agent; B adds blocking state; C over-engineers with retrieval infrastructure.

### MA2 — Synthesis verification round-trips
Synthesis frequently needs to verify claims; today each verification returns control to the coordinator → web search agent → re-invoke synthesis (+40% latency). 85% are simple fact-checks (dates, names, statistics); 15% need deeper investigation. Most effective approach to reduce overhead while keeping reliability?

- A) Have the web search agent proactively cache extra context around each source during initial research.
- B) Give the synthesis agent a scoped `verify_fact` tool for simple lookups, while complex verifications continue delegating through the coordinator.
- C) Have synthesis accumulate all verification needs and batch them to the coordinator at the end of its pass.
- D) Give the synthesis agent access to all web search tools so it can verify anything directly.

**Assessed answer: B** — Least privilege: a scoped `verify_fact` tool covers the 85% simple case while the coordinator path remains for the 15%. A is speculative; C breaks because later steps depend on earlier facts; D over-provisions.

### MA3 — Lost-in-the-middle in aggregated input
With ~75K aggregated tokens, synthesis reliably cites the first 15K and final 10K but omits critical findings in the middle 50K—even when they directly address the question. How to restructure the aggregated input?

- A) Rotate which subagent's results appear first across tasks so both get primacy over time.
- B) Summarize all outputs to under 20K total before aggregation.
- C) Stream results incrementally, web search to completion before document analysis.
- D) Place a key-findings summary at the beginning and organize detailed results with explicit section headers.

**Assessed answer: D** — Counter the position effect: surface key findings at the start and use section headers for navigation. A only moves the problem; B is lossy; C doesn't address attention to the middle.

### MA4 — PDF parsing failures over-involve the coordinator
The document analysis subagent hits PDF failures (corrupted sections, password-protected, parser timeouts on large files). Any exception terminates the subagent and returns an error to the coordinator, which must decide retry/skip/fail—causing excessive coordinator involvement in routine errors. Most effective architectural improvement?

- A) Always return partial results with success status, embedding error details in metadata; coordinator treats all as successful and filters during synthesis.
- B) Create a dedicated error-handling agent monitoring failures via a shared queue, dispatching retries directly.
- C) Have the subagent implement local recovery for transient failures and only propagate errors it cannot resolve, including what was attempted and any partial results.
- D) Have the coordinator validate all documents before dispatch, rejecting likely-failures.

**Assessed answer: C** — Local recovery for transient failures, propagating only the unresolvable with attempt details + partials. A masks failures as success; B adds a whole agent + shared-queue complexity; D pushes work upstream and can't predict all failures.

---

## Scenario: Claude Code for CI/CD

### CI1 — Batch both workflows?
Real-time Claude calls power (1) a blocking pre-merge check and (2) an overnight technical-debt report. Manager proposes switching both to the Message Batches API for 50% savings. How to evaluate?

- A) Switch both to batch with a timeout fallback to real-time if batches take too long.
- B) Use batch for the technical-debt reports only; keep real-time for pre-merge checks.
- C) Keep real-time for both to avoid batch result-ordering issues.
- D) Switch both to batch with status polling for completion.

**Assessed answer: B** — Batch has no latency SLA (up to 24h): unfit for a blocking pre-merge check, ideal for an overnight report. A/D ignore the blocking constraint; C forgoes easy savings and misreads ordering (`custom_id`).

### CI2 — False-positive rates by category
False-positive rates: security/correctness 8%, performance 18%, style/naming 52%, documentation 48%. Developers increasingly dismiss findings ("half are wrong"); high-FP categories undermine the accurate ones. Best approach to restore trust while improving the system?

- A) Temporarily disable high-FP categories (style, naming, documentation) and run only high-precision categories while improving prompts.
- B) Keep all categories but display a confidence score, letting developers decide.
- C) Keep all enabled while adding few-shot examples to improve accuracy over coming weeks.
- D) Apply a uniform strictness reduction across all categories.

**Assessed answer: A** — Disable the trust-poisoning categories now while you fix them; the accurate categories regain credibility. B leans on miscalibrated confidence; C leaves the noise live for weeks; D blunts the accurate categories too.

### CI3 — Match three tasks to API approach
Tasks: (1) quick style checks per PR that block merging, (2) weekly comprehensive security audits, (3) nightly test generation for recently-modified modules. Batches API = 50% savings but up to 24h. Which mapping is correct?

- A) Synchronous for all three; rely on prompt caching for cost.
- B) Synchronous for PR style checks; Message Batches API for weekly security audits and nightly test generation.
- C) Message Batches API for all three; poll for completion.
- D) Synchronous for PR style checks and nightly test generation; Batches API only for weekly security audits.

**Assessed answer: B** — Only the PR style check is blocking → synchronous. Weekly audits and nightly test generation are latency-tolerant → batch. D needlessly keeps nightly generation synchronous; A forgoes savings; C batches a blocking check.

### CI4 — 14-file PR, inconsistent single-pass review
A PR modifies 14 files; single-pass review gives uneven depth, missed bugs, and contradictory feedback (flagging a pattern in one file, approving identical code in another). How to restructure?

- A) Run three independent passes and flag only issues appearing in ≥2 runs.
- B) Split into focused passes: per-file analysis for local issues, then a separate integration pass for cross-file data flow.
- C) Require developers to split large PRs into 3–4 file submissions.
- D) Switch to a larger-context model to fit all 14 files in one pass.

**Assessed answer: B** — Per-file passes fix attention dilution; a separate integration pass catches cross-file issues. A suppresses intermittently-caught real bugs; C shifts burden to devs; D misreads larger context as better attention.

---

## Scenario: Customer Support Resolution Agent

### CS1 — Multi-concern tool accuracy drop
Single-concern accuracy is 94%; multi-concern messages (e.g. "refund order #1234 and update shipping for #5678") drop tool-selection accuracy to 58%—the agent addresses one concern or mixes up parameters. Most effective approach to improve reliability?

- A) Implement a preprocessing layer using a separate model call to decompose multi-concern messages, process each independently, then combine results.
- B) Implement response validation that detects incomplete responses and re-prompts for missed concerns.
- C) Consolidate related tools into fewer, more general-purpose tools.
- D) Add few-shot examples demonstrating the correct reasoning and tool sequence for multi-concern requests.

**Assessed answer: D** *(lower confidence — confirm against platform)* — Few-shot examples teach the decompose-then-sequence reasoning and are the proportionate fix before adding infrastructure. A (separate preprocessing model) is the tempting over-engineered distractor; B is reactive patching; C reduces tools but doesn't teach multi-concern handling. If the platform marks A, the intended lesson is deterministic decomposition for parameter isolation.

### CS2 — Progressive summarization loses amounts
Progressive summarization condenses older turns; customers reference specifics ("the 15% discount I mentioned") but the agent gives wrong values—the detail was stated 20+ turns ago and got condensed to "discussed promotional pricing." Most effective fix?

- A) Store full history externally and retrieve when the agent detects phrases like "as I mentioned."
- B) Extract transactional facts (amounts, dates, order numbers) into a persistent "case facts" block included in each prompt, outside the summarized history.
- C) Revise the summarization prompt to preserve all numerical values, percentages, dates verbatim.
- D) Increase the summarization threshold from 70% to 85%.

**Assessed answer: B** — A durable, un-summarized case-facts block keeps the exact values in every prompt. C still relies on the summarizer not dropping them; D only delays the loss; A adds retrieval infrastructure and a fragile trigger.

### CS3 — get_customer multiple matches
`get_customer` returns all name matches; Claude picks the most recent order, but 15% of multi-match cases proceed with the wrong account. How to address?

- A) Instruct Claude to ask for an additional identifier (email, phone, order number) when multiple matches return, before any customer-specific action.
- B) Confidence scoring: proceed above 85%, prompt for clarification below.
- C) Few-shot examples showing Claude to infer the correct customer from conversational context.
- D) Modify `get_customer` to return only the single most likely match via a ranking algorithm.

**Assessed answer: A** — Ask for a disambiguating identifier before acting; never guess on identity. B uses miscalibrated confidence; C still infers (risking the wrong account); D hides the ambiguity and bakes in the wrong-match risk.



<!-- ======================================================= -->
# ===== FILE: sample-questions.md =====
<!-- ======================================================= -->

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



<!-- ======================================================= -->
# ===== FILE: spec.md =====
<!-- ======================================================= -->

# Anthropic Certification Exam Prep

## Goal

Pass the Claude Certified Architect – Foundations (CCA-F) exam.

## Exam logistics

| Item | Detail |
|---|---|
| Questions | 60 multiple-choice |
| Time | 120 minutes |
| Passing score | 72% |
| Attempts | One only — failure means 6-month wait before retake |
| Scenarios | 4 chosen for you from 6 possible |
| Resources | No Claude, docs, or internet access during exam |
| Proctoring | ProctorFree — camera and microphone recorded |
| Cost | $99 |
| Badge | LinkedIn-shareable CCA-F badge on pass |

## Exam domains

- Agentic Architecture & Orchestration
- Tool Design & MCP Integration
- Claude Code Configuration & Workflows
- Prompt Engineering & Structured Output
- Context Management & Reliability

Study the "Knowledge of" and "Skills in" entries for each domain in the Exam Guide (pages 4–25).

## Exam scenarios (4 of 6 chosen for you)

- Customer Support Resolution Agent
- Code Generation with Claude Code
- Multi-Agent Research System
- Developer Productivity Tools
- Claude Code in CI/CD
- Structured Data Extraction

Know how agents can be used in each (Exam Guide pages 3–4).

## Study path

1. **Register on Skilljar** — use your Scott Logic account email
2. **Complete 4 prerequisite courses** (unlocks exam access):
   - Building with the Claude API
   - Claude Code in Action
   - Introduction to Agent Skills
   - Introduction to Model Context Protocol
   - Note: videos are optional — the text on each page covers the same content
   - Note: coding exercises need an API key; dry-run/read-only if you don't have one
3. **Read the Exam Guide** — focus on domains and scenarios (pages 3–25)
4. **Complete the exam guide quiz** (`cca-f exam guide quiz.html`) — retry until >72%
5. **Submit the access request** on Skilljar (Claude Certified Architect – Foundations Access Request)
6. **Take the Practice Exam** — aim comfortably above 85%
7. **Install ProctorFree** and take the Certification Exam

## Study materials

| Material | Location / status |
|---|---|
| CCA-F FAQ | this project |
| Exam Guide | retrieve from Skilljar after completing prerequisite courses |
| Exam Guide Quiz | `cca-f exam guide quiz.html` (shared by Scott Logic) |
| Unofficial guides + extra practice questions | Learning Material / Notes doc (Scott Logic shared) |
| Practice Exam | Skilljar — visible after completing prerequisite courses |
| Certification Exam | Skilljar — visible after submitting access request |

## Topic notes

| Domain | Weight | File |
|---|---|---|
| Agentic Architecture & Orchestration | 27% | [domain-1-agentic-architecture.md](domain-1-agentic-architecture.md) |
| Tool Design & MCP Integration | 18% | [domain-2-tool-design-mcp.md](domain-2-tool-design-mcp.md) |
| Claude Code Configuration & Workflows | 20% | [domain-3-claude-code.md](domain-3-claude-code.md) |
| Prompt Engineering & Structured Output | 20% | [domain-4-prompt-engineering.md](domain-4-prompt-engineering.md) |
| Context Management & Reliability | 15% | [domain-5-context-management.md](domain-5-context-management.md) |

Sample questions (official, from exam guide): [sample-questions.md](sample-questions.md)

API course supplementary notes (prerequisite course): [api-course-notes.md](api-course-notes.md)

Interactive quizzes: [API course (12 Qs)](quiz-api-course.html)

Extended practice questions (52 Qs, all scenarios): [practical-test-questions.md](practical-test-questions.md)
