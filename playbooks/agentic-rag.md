---
type: general
---

Agentic RAG puts an agent in control of retrieval — deciding when to search, what to search for, and whether results are sufficient — replacing the fixed retrieve-then-read pipeline with iterative refinement.

---

## Basic RAG vs Agentic RAG

| Decision factor | Use basic RAG | Use agentic RAG |
|----------------|--------------|----------------|
| **Query complexity** | Simple, direct lookups ("What is our return policy?") | Complex, open-ended questions ("Analyse our customer churn trends") |
| **Source count** | Answer exists in a single document | Answer requires synthesising multiple documents |
| **Accuracy requirements** | Moderate — some errors are acceptable | High — wrong answers are costly |
| **Latency tolerance** | Low — response must be fast (1–3 seconds) | High — research-quality depth justifies 5–30 seconds |
| **Knowledge base state** | Small, well-organised corpus | Large, diverse, or poorly organised corpus |
| **Query type** | Predictable, templated questions | Requires decomposition or clarification |

**Cost and latency comparison:**

| Aspect | Basic RAG | Agentic RAG |
|--------|-----------|------------|
| LLM calls per query | 1 | 3–10+ |
| Retrieval calls per query | 1 | 2–5+ |
| Typical latency | 1–3 seconds | 5–30 seconds |
| Token cost | Low | 3–10x higher |
| Answer quality — simple questions | Good | Similar (overkill) |
| Answer quality — complex questions | Poor to fair | Good to excellent |

---

## The Agentic RAG Loop

The agent iterates through six steps until results are sufficient or the iteration limit is reached.

1. **Query planning** — Decompose the question into sub-queries; identify which sources to target.
2. **Retrieve** — Execute planned searches against the relevant knowledge sources.
3. **Evaluate results** — Score results for relevance, completeness, freshness, and consistency.
4. **Refine** — If results are insufficient: reformulate the query, switch sources, or decompose further. Return to step 2.
5. **Generate answer** — Produce a grounded answer with citations once sufficient evidence is gathered.
6. **Verify** — Check that every claim in the answer is supported by retrieved documents. If not, return to step 1.

**Iteration limit:** Cap retrieval at 3–5 rounds. When the limit is reached, return the best available answer with a confidence caveat rather than continuing to loop.

---

## Implementation Patterns

### Query Decomposition

Break a complex question into independent sub-queries before retrieval. Each sub-query retrieves separately; the agent synthesises results after.

**When to apply:** The question requires information from multiple distinct topics or time periods that cannot be satisfied by a single search.

**Trade-offs:** Adds latency proportional to the number of sub-queries. Decomposition quality depends on the agent's understanding of the question — poorly decomposed queries can miss the actual information need.

---

### Retrieval with Verification

After generating an answer, check each factual claim against the source documents. Flag unsupported claims and re-retrieve for those specifically.

**When to apply:** Accuracy is critical. The knowledge base contains information that is dense, ambiguous, or potentially outdated.

**Trade-offs:** Adds a full LLM pass after generation. Verification is only as good as the source documents — if the corpus is stale, verification will not catch factual errors introduced at the source.

---

### Iterative Deepening

Start with a broad search; use what you find to formulate progressively narrower queries in subsequent rounds.

**When to apply:** The question is exploratory and the right search terms are not known upfront. The first round reveals terminology or entity names that improve subsequent queries.

**Trade-offs:** Multiple retrieval rounds add latency. The agent must recognise when to stop deepening — a convergence signal (consistent results across rounds) or an explicit iteration cap is required.

---

### Source Triangulation

Query multiple independent sources for the same fact. Return a synthesised answer only where sources agree; flag disagreements explicitly.

**When to apply:** The knowledge base contains sources of varying authority or freshness. High-stakes decisions where a single-source error would be costly.

**Trade-offs:** Multiplies retrieval calls. Requires the agent to handle conflicting information rather than silently picking one source — this must be handled in the prompt or evaluation step, not assumed.

---

## Failure Modes and Anti-Patterns

| Failure mode | Symptom | Fix |
|-------------|---------|-----|
| **Infinite retrieval loop** | Agent keeps searching and never commits to an answer | Set a hard iteration cap (3–5 rounds); return best-available answer with caveat when limit is reached |
| **Over-retrieval** | Context window fills with loosely relevant documents | Cap documents per retrieval step; rank by relevance score and truncate the tail |
| **Ignoring retrieved context** | Agent generates from training data instead of retrieved documents | Grounding instructions must be explicit: answer from retrieved documents only; cite sources |
| **No fallback for missing information** | Agent hallucates rather than admitting a gap | Train the agent to say "I could not find information about X in the available sources" — this must be an explicit behaviour, not an assumed default |
| **Source triangulation without conflict handling** | Agent silently picks one source when sources disagree | Disagreements must surface in the output — flag them, do not resolve by silent priority |
| **Decomposition that misses the actual need** | Sub-queries are syntactically correct but semantically incomplete | Evaluate sub-query coverage against the original question before retrieval begins |
