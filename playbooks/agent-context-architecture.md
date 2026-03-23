---
name: agent-context-architecture
description: How to structure agent knowledge so it scales beyond a single context window — load when designing agent systems, adding large knowledge bases, or hitting context limits
type: reference
---

# Agent Context Architecture

## The core constraint

Every file an agent loads occupies context window space for the rest of the session. The bottleneck is not file count — it is total tokens in-flight. An agent cannot "always access what it needs" automatically unless the system is designed to retrieve rather than pre-load.

---

## Tiered context model

Structure all agent knowledge in tiers. Higher volume = lower tier = needs retrieval infrastructure.

| Tier | What lives here | Always loaded? | Infrastructure needed |
|------|----------------|----------------|----------------------|
| Always-in | AGENTS.md, CLAUDE.md, MEMORY.md index | Yes | None |
| Load-on-demand | Skills, references | Agent reads on trigger | Good AGENTS.md index |
| Retrieve-on-demand | `knowledge/` knowledge base | Query at runtime | RAG / vector store |
| External | Databases, APIs, live data | Tool call | MCP server or custom tool |

**Rule:** Push content to the lowest tier that still makes it reliably accessible.

---

## Practical limits

| Element | Safe scale | Risk beyond this |
|---------|-----------|-----------------|
| Skills table in AGENTS.md | ~30–50 rows | Agent picks wrong skill |
| Files loaded per session | 3–5 skill/reference files | Context crowding, earlier content de-weighted |
| Individual SKILL.md file | <500 lines | Skill body dilutes signal |
| MEMORY.md index | <200 lines | Truncated, entries missed |
| Hooks (shell) | Unlimited | No context cost — run as processes |
| `knowledge/` files with RAG | Unlimited | None if retrieval is semantic |
| `knowledge/` files without RAG | Same ceiling as skills | Reverts to manual loading problem |

---

## Architectures that overcome the ceiling

### RAG (Retrieval-Augmented Generation)
Store knowledge in a vector database. The agent queries semantically — only relevant chunks land in context.

**Use when:** Large, growing knowledge bases (>20 files, or files that grow continuously).
**Trade-off:** Requires an embedding pipeline and vector store. Retrieval quality depends on chunk quality — apply `knowledge-formatting` skill strictly.
**Best fit for:** `knowledge/` directory content.

### Tool-based on-demand loading
Expose files as callable tools. Agent calls `get_skill("security-checklist")` and receives only what it requested. MCP servers use this pattern natively.

**Use when:** The retrieval key is predictable (skill names, topic tags, entity IDs).
**Trade-off:** Agent must know what to ask for. Breaks down when the agent doesn't know what it doesn't know.
**Best fit for:** Skills, references, and structured reference data.

### Hierarchical / specialist agents
Route tasks to subagents with narrow, focused context windows. Orchestrator holds minimal context and delegates. Security subagent loads only security skills; UI subagent loads only UI skills.

**Use when:** Tasks are well-scoped and parallelisable. Cross-domain tasks don't fit this model well.
**Trade-off:** Subagents return one message — no iteration. Adds coordination overhead.
**Best fit for:** Parallelisable research tasks, large audits, multi-domain pipelines.

### Persistent external memory
Knowledge lives in a queryable store (graph DB, key-value store, structured DB). Agent retrieves by entity or relationship rather than by file. Most useful for interconnected knowledge.

**Use when:** Project knowledge is mature and has meaningful relationships between entities.
**Trade-off:** High setup cost. Overkill for early-stage projects.
**Best fit for:** Long-running projects with complex, interrelated knowledge.

---

## Retrieval strategy variants

Once RAG is in place, the retrieval method determines how well the agent finds what it needs. Three options:

| Strategy | How it works | Best for |
|----------|-------------|----------|
| Pure semantic | Vector similarity only — finds conceptually related content | Exploratory / conceptual queries ("what frameworks apply here") |
| Hybrid | Semantic + keyword search combined | Mixed query types — most knowledge bases |
| Re-ranking | Retrieve a broad candidate set, then re-score by relevance | High-precision needs; adds latency and cost |

**Default:** Hybrid outperforms pure semantic for most real-world knowledge bases because queries are rarely purely conceptual. Start here unless the query pattern is clearly one-dimensional.

**Practical signal:** If users are asking both conceptual questions ("how should I think about X") and specific recall questions ("what did I decide about Y"), hybrid is the right choice. Pure semantic degrades on the specific recall cases.

---

## Chunking strategy

Chunk boundaries and size directly affect retrieval quality. This is an architecture decision, not just a formatting one.

**Chunk at semantic boundaries — never at fixed character counts.** Split at headings, topic shifts, and paragraph breaks. Mid-sentence or mid-list splits cause the relevant content to land in two chunks, neither of which scores highly enough to retrieve.

**Target size: 200–500 tokens.** Below 200: chunks lack enough context to score well against a query. Above 500: relevance gets diluted by off-topic content in the same chunk.

**Overlap: 10–15% between adjacent chunks.** Prevents answers that straddle a boundary from being missed entirely.

**Metadata matters as much as content.** Each chunk should carry: source file, section heading, topic tags, and creation/updated date. Retrieval can filter on metadata before scoring — this is faster and more precise than relying on semantic score alone.

**Implication for authoring:** File structure and chunk strategy are coupled. One topic per file, headings at every logical break, short paragraphs — these aren't just readability conventions, they're what makes chunking work. Apply `knowledge-formatting` skill before writing anything that will be chunked.

---

## RAG at organisational scale

RAG scales storage indefinitely. Retrieval quality does not scale automatically — it is a function of corpus curation, not infrastructure. At org scale these are different problems.

### Why quality degrades

**Volume is uncontrolled.** Every decision doc, wiki page, and meeting note becomes a candidate chunk. Retrieval returns the most similar content — not the most correct or current.

**Quality is uneven.** Org-wide content cannot be written to a consistent standard. Most of it is prose-heavy, poorly structured, and full of hedging — exactly the conditions that produce noisy retrieval.

**Contradiction is endemic.** The same topic gets documented multiple times. Superseded decisions stay in the index alongside current ones. Retrieval returns conflicting answers with equal confidence.

**Relevance decays.** A two-year-old decision document may still score highly for a query even though it has been overridden.

### Patterns that work at org scale

| Pattern | What it does | When to use |
|---------|-------------|-------------|
| **Tiered corpora** | Authoritative sources (ADRs, RFCs, approved policies) indexed separately and ranked above general content | Any org deployment — implement from the start |
| **Source-aware retrieval** | Agent weights results by provenance — a formal decision record beats a Slack message | When content comes from mixed-quality sources |
| **Freshness scoring** | Older content scores lower unless explicitly marked evergreen | When the corpus spans years or decision states change frequently |
| **Knowledge graph** | Models relationships between entities rather than similarity between chunks — "what decisions affect the auth module" becomes a traversal | When knowledge is deeply interconnected and queries are relational |
| **Deduplication pipeline** | Detects near-duplicate content at ingestion and consolidates or flags it | When multiple teams document the same topics independently |
| **Curation as a role** | A person or team owns corpus quality — removes stale content, marks authoritative sources, resolves contradictions | At any scale where retrieval quality matters to the organisation |

### The real constraint

At personal or project scale, the engineering problem dominates — get the infrastructure right and retrieval works. At org scale, the organisational problem dominates: who owns knowledge quality, how does stale content get removed, and what counts as authoritative. These are not engineering questions. Retrieval quality is a lagging indicator of knowledge governance, not a property of the vector store.

**Practical implication:** Before recommending RAG for an org, establish who owns curation and what the authoritative source of truth is for each knowledge domain. Without this, retrieval quality will degrade over time regardless of the technical implementation.

---

## Failure modes to avoid

| Problem | Symptom | Fix |
|---------|---------|-----|
| Bloated skills | Agent loads a skill but misses key rules buried in prose | Split skill by concern; keep each file <500 lines |
| Mixed-topic files | Irrelevant content loads every time any part is needed | One topic per file |
| Loading everything upfront | Context fills before the main task starts | Load on trigger only; use AGENTS.md index |
| Prose in knowledge base | Agent retrieves the file but can't extract the answer | Apply `knowledge-formatting` skill — declarative statements only |
| No retrieval layer for large knowledge | Manual loading doesn't scale | Implement RAG before `knowledge/` exceeds ~20 files |

---

## Decision guide

**< 20 reference/knowledge files, tasks are well-scoped**
→ Load-on-demand via AGENTS.md index. No retrieval infrastructure needed.

**20–50 files, or knowledge base growing continuously**
→ Add RAG over `knowledge/`. Keep skills and references as load-on-demand.

**Cross-domain tasks, or context filling before task completes**
→ Introduce specialist subagents. Orchestrator delegates; subagents hold narrow context.

**Live data, external systems, or knowledge that changes frequently**
→ MCP server. Agent queries live data directly rather than loading stale snapshots.

---

## Applying this to new projects

1. Start with load-on-demand (tiered context model above). Most projects never outgrow this.
2. Add RAG when `knowledge/` exceeds ~20 files or agents start missing relevant content.
3. Add specialist subagents when tasks consistently overflow context before completion.
4. Add MCP servers when knowledge is live, relational, or too large to snapshot in files.

**Before adding infrastructure:** Audit file quality first. Bloated or prose-heavy files waste context on noise. Clean files push the ceiling significantly higher.

---

## Context Management Strategies

Five strategies for managing what stays in the context window as conversations grow. Choose based on information loss tolerance and implementation cost.

| Strategy | What it is | When to use | Trade-offs |
|----------|-----------|-------------|------------|
| **Sliding window** | Keep only the most recent N messages; older messages are dropped | Casual conversational agents where recent context matters most | Simple to implement; loses important early context entirely |
| **Summarisation** | Periodically compress older turns into a compact summary; replace the originals | Long-running sessions where historical context matters but full detail is not required | Preserves key facts; summarisation can lose nuance; adds a processing step |
| **Token truncation** | Allocate a fixed token budget per context section (system, history, tools, current turn); truncate when any section exceeds its budget | Production agents where predictable cost and latency are required | Fine-grained control; hard boundaries can cut messages mid-content if budgets are not tuned carefully |
| **Importance-based selection** | Score each context item by relevance to the current task; retain only high-scoring items | Complex agents with many competing context types | Maximises signal-to-noise; relevance scoring is imperfect and can silently drop content that later becomes relevant |
| **Externalise and retrieve** | Store information in an external store (vector DB, KV store, graph DB); retrieve only what the current step requires | Agents that need access to large information sets but use only a small fraction per turn | Near-unlimited storage; only relevant content enters context; adds retrieval latency and depends on retrieval quality |

**Comparison across operational properties:**

| Strategy | Context savings | Information loss risk | Implementation complexity | Latency impact |
|----------|----------------|----------------------|--------------------------|----------------|
| Sliding window | High | High | Low | None |
| Summarisation | High | Medium | Medium | Some (summarisation step) |
| Token truncation | Medium | Medium | Medium | None |
| Importance selection | High | Medium | High | Some (scoring step) |
| Externalise + retrieve | Very high | Low | High | Higher (retrieval step) |

**Default progression:** Start with sliding window or token truncation. Add summarisation when sessions regularly exceed the window. Move to externalise-and-retrieve when the information set grows beyond what any windowing strategy can handle.

---

## Storage Backend Selection

When externalising memory, the backend choice determines what kinds of queries are efficient. Match the backend to the access pattern — not to familiarity.

| Backend | What it does | When to use |
|---------|-------------|-------------|
| **Vector database** | Stores text as embeddings; retrieves by semantic similarity | Semantic search over conversations, documents, or unstructured notes — "what did we discuss about deployments?" |
| **Key-value store** | Stores structured values by key; retrieves by exact match | User preferences, session state, settings, and quick lookups — fast, no similarity scoring needed |
| **Knowledge graph** | Stores entities and relationships; retrieves by traversal | Structured relationship queries — "what services does this team own?", "what decisions affect this module?" |
| **In-memory / session store** | Holds live session state in-process | Recent session history only; evicted at session end |
| **Relational / data warehouse** | Structured tables with SQL queries | Historical data, aggregations, and reporting queries |

**Hybrid is the common case.** Most agents need more than one backend:

- Vector DB for unstructured recall (conversation history, documents)
- KV store for structured preferences and session state
- Knowledge graph for relationship queries across entities

**Decision rule:** Start with a KV store and vector DB. Add a knowledge graph only when queries are explicitly relational and cannot be answered by similarity search alone — graph schemas require maintenance and add operational complexity.
