---
name: agentic-rag
description: When should I use basic RAG vs agentic RAG, and what are the implementation patterns for query decomposition, retrieval verification, iterative deepening, and source triangulation?
type: reference
last_verified: 2026-05-31
---

# Agentic RAG

## Basic RAG vs agentic RAG

Basic RAG: fixed pipeline — retrieve once, read, answer. The agent has no control over retrieval.

Agentic RAG: the agent controls retrieval — decides when to search, what to search for, whether results are sufficient, and whether to try again.

| Aspect | Basic RAG | Agentic RAG |
|--------|-----------|-------------|
| LLM calls per query | 1 | 3–10+ |
| Retrieval calls per query | 1 | 2–5+ |
| Typical latency | 1–3 seconds | 5–30 seconds |
| Token cost | Low | 3–10× higher |
| Answer quality — simple questions | Good | Similar (overkill) |
| Answer quality — complex questions | Poor to fair | Good to excellent |
| Self-correction | None | Re-queries when results are insufficient |
| Multi-source synthesis | Limited | Supported |

**Use basic RAG when:**
- Questions are simple and direct
- The answer typically exists in a single document
- Latency is critical
- Cost is a major constraint
- Knowledge base is small and well-organized
- Moderate accuracy is acceptable

**Use agentic RAG when:**
- Questions are complex or open-ended
- Answers require synthesizing multiple documents
- The user expects research-quality depth
- Knowledge base is large, diverse, or disorganized
- Accuracy is critical and wrong answers are costly
- Questions often require decomposition or clarification

## The agentic RAG loop

1. **Query planning** — analyze the question, identify information needs, plan single or multiple searches
2. **Retrieve** — execute planned searches against knowledge source(s)
3. **Evaluate results** — assess relevance, completeness, freshness, consistency
4. **Refine** — if results are insufficient, reformulate query, try different source, decompose further
5. **Generate answer** — produce a grounded answer with citations once evidence is sufficient
6. **Verify answer** — check that each claim is supported by retrieved documents; loop back if not

## Implementation patterns

### Query decomposition

Break complex queries into simpler sub-queries before retrieval. Each sub-query retrieves independently; the agent synthesizes a combined answer.

**When to apply:** Multi-part questions, comparative questions, questions requiring data from different time periods or domains.

Example: "How did satisfaction scores change after the chatbot launch?" decomposes into: (1) pre-launch scores, (2) launch date, (3) post-launch scores, (4) any analysis connecting the two.

### Retrieval with verification

After generating an answer, verify each claim against source documents. If a claim is not supported, trigger re-retrieval for that specific claim.

**When to apply:** High-accuracy requirements, factual assertions that must be grounded, outputs that will be cited or acted upon.

Verification checks: Is this claim stated in the retrieved documents? Does any document contradict this claim? Is there a gap in coverage?

### Iterative deepening

Start with a broad search. Use what is found to formulate narrower, more specific follow-up searches. Build from symptoms to root cause, or from topic to specific detail.

**When to apply:** Diagnostic questions, root cause analysis, any question where the right search terms are not obvious upfront.

Round 1: broad search ("customer complaints Q3") → identifies themes
Round 2: focused search on top theme ("shipping delays root cause Q3") → identifies driver
Round 3: specific search ("warehouse staffing September impact") → confirms mechanism

### Source triangulation

Query multiple independent sources for the same question. Report consensus; flag disagreement.

**When to apply:** Questions where source credibility matters, decisions where conflicting information would change the recommendation, fact-checking workflows.

If two of three sources agree on a fact, report with confidence. If sources disagree, surface the disagreement rather than picking one.

## Common pitfalls

| Pitfall | Countermeasure |
|---------|---------------|
| Infinite retrieval loops — never satisfied with results | Set a maximum retrieval iteration count (typically 3–5); provide best available answer with a confidence caveat when limit is reached |
| Over-retrieval — too many documents overflow context | Limit documents per retrieval step; prioritize relevance over quantity |
| Ignoring retrieved context — model answers from training data instead | Use grounding instructions requiring citation; structure prompt so retrieved documents are explicitly referenced |
| No fallback for missing information | Train agent to state "I could not find information about X" rather than generating an unsupported answer |
