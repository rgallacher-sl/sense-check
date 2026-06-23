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
