---
name: agent-memory-and-context
description: What are the four types of agent memory, how do context management strategies compare, and which storage option should I use for different retrieval needs?
type: reference
---

# Agent Memory and Context

## The four memory types

| Memory type | Duration | Location | Updated how | Example |
|------------|----------|----------|-------------|---------|
| Short-term (in-context) | One session | Context window | Automatically as conversation grows | Current chat messages, tool results |
| Long-term (external) | Across sessions | External storage (DB, vector store) | Explicitly by the agent or system | User preferences, past interaction facts |
| Procedural (in-weights) | Permanent | System prompt / model config | By developers | Workflow instructions, role definitions |
| Declarative (in-cache / RAG) | Varies | Knowledge bases, document stores | By data pipelines | Product documentation, policy documents |

**Short-term memory** is lost when the session ends unless explicitly persisted.

**Long-term memory** must be retrieved and loaded into context — it is not automatically available.

**Procedural memory** is encoded in the system prompt or the model's training. It changes rarely.

**Declarative memory** is accessed dynamically via retrieval (RAG). It can grow without limit.

## Context window discipline

The context window is the agent's working surface. Everything the agent considers — system instructions, tool definitions, conversation history, retrieved documents, tool results — must fit within it.

**Bigger is not always better:**

| Factor | Small context | Large context |
|--------|--------------|---------------|
| Cost | Less expensive per request | More expensive per request |
| Latency | Faster responses | Slower responses |
| Accuracy | Focused, less noise | "Lost in the middle" risk — relevant info buried |
| Discipline | Forces selectivity | Tempts over-loading |

Context engineering — dynamically assembling the right content into the context at the right time — is more important than a large window.

## Context management strategies

| Strategy | How it works | Context savings | Information loss risk | Complexity | Latency impact |
|----------|-------------|----------------|----------------------|------------|----------------|
| Sliding window | Keep only the most recent N messages; drop older ones | High | High — early context lost | Low | None |
| Summarization | Periodically replace older turns with a summary | High | Medium — nuance may be lost | Medium | Some (summarization step) |
| Token-based truncation | Set a token budget per section; truncate when exceeded | Medium | Medium | Medium | None |
| Importance-based selection | Score each context piece by relevance; keep only highest-scoring | High | Medium — hard to predict what matters later | High | Some (scoring step) |
| Externalise + retrieve | Store information outside context; retrieve only what is needed | Very high | Low (if retrieval is good) | High | Higher (retrieval step) |

**Context rot** occurs when important information gets buried as context fills up. Signs: agent contradicts earlier statements, asks for information already provided, ignores early tool results.

Active management through summarization, pruning, and external storage prevents context rot.

## Storage option selector

| Need | Best storage option |
|------|-------------------|
| Semantic search over unstructured text (conversations, documents) | Vector database |
| User preferences and settings (quick exact lookups) | Key-value store |
| Entity relationships ("which services does this team own?") | Knowledge graph |
| Recent session history | In-memory or session store |
| Document retrieval with metadata filtering | Vector database + metadata filters |
| Complex multi-hop queries across linked entities | Knowledge graph |

### Vector databases
- Store text as mathematical vectors (embeddings)
- Retrieve by semantic similarity — handles vocabulary mismatch
- Less effective for exact matching or structured queries

### Key-value stores
- Fast exact-match retrieval
- No semantic understanding
- Best for structured facts: preferences, settings, session state

### Knowledge graphs
- Store entities and relationships as nodes and edges
- Strong for relationship queries ("who manages X?", "what depends on Y?")
- Requires schema design and maintenance

### Hybrid approach (most production systems)
- Vector database for unstructured memory
- Knowledge graph for structured relationships
- Key-value store for session state and fast lookups

## Memory vs RAG

**Memory** is personal and interaction-specific. It is about this user, this agent, this session.

**RAG** is shared general knowledge. It applies equally to any user query.

Most agents need both: memory tells the agent what context to apply, RAG provides the detailed information to use in that context.
