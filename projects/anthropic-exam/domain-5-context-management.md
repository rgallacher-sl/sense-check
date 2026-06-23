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
