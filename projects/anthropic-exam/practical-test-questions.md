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
