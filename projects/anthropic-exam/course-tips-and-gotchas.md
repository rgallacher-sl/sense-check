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
