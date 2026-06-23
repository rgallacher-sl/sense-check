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
