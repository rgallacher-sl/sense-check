---
name: thinking-partner-spec
description: Spec for the sense-check hosted thinking partner — RAG-powered chat over personal knowledge base, accessible from any device
type: spec
status: decisions-parked
---

## Where we got to

Decisions made — do not re-litigate without good reason:

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Embedding model | **Voyage AI** (`voyage-3-lite`) | Lower platform risk than Google — Voyage's business model is the embedding API, Google's free tier is a loss leader. Embedding lock-in makes vendor stability the primary criterion. |
| LLM | **Gemini 2.0 Flash** | Free tier generous enough for personal use. Swap to Claude Haiku API if quality is insufficient — easy to change, no lock-in. |
| Backend | **Next.js API routes on Vercel** | No separate server needed. API routes run server-side, keep keys out of browser, handle embed → search → LLM. One deployment instead of two. |
| Vector store | **Supabase pgvector, EU region** | Free, hosted, Postgres. EU region required from day one — data residency is hard to change later. |

Open questions still to resolve before building:
1. Voyage AI account — are you OK creating one? It's free, just needs an email.
2. Conversation persistence — in-memory (lost on refresh) acceptable for Phase 1, or include DB persistence from the start?
3. Should `skills/` and `references/` be available to the thinking partner, or just `knowledge/`?

**Next step when returning:** answer the three open questions above, then start Phase 1 (data layer — Supabase schema + Voyage AI indexing).

---

# Spec: Sense-Check Thinking Partner

## Objective

A personal AI thinking partner accessible from any device (including phone on the bus). It retrieves relevant content from Ryan's curated knowledge base and uses an LLM to synthesise answers, surface connections, and challenge thinking — not just return search results.

**User:** Ryan only. Single-tenant, no multi-user requirement.

**Success looks like:**
- Open on phone, ask a question, get a substantive synthesised answer drawing on knowledge base content within ~5 seconds
- The response cites which knowledge files it drew from
- Conversation continues in-session (LLM remembers earlier turns)
- Knowledge base updates on PC flow to the hosted index automatically

---

## Architecture

```
Browser/phone
     │  HTTPS
     ▼
FastAPI (Fly.io, EU region)
     │
     ├── embed query ──────────────────────────► Voyage AI
     │                                                │
     │   query vector                                 │
     │◄───────────────────────────────────────────────┘
     │
     ├── vector search ──────────────────────────► Supabase pgvector (EU)
     │                                                │
     │   top-k chunks + metadata                      │
     │◄───────────────────────────────────────────────┘
     │
     ├── LLM call ─────────────────────────────── ► Gemini Flash (free)
     │   system prompt + retrieved chunks              │   or Claude API
     │   + conversation history                        │
     │◄───────────────────────────────────────────────┘
     │
     ▼
Response: answer + source citations
```

**Indexing pipeline (runs on PC, not on the server):**

```
Edit knowledge/ file on PC
         │
         ▼
reindex-on-write.py hook fires (PostToolUse/Write)
         │
         ▼
index.py → Voyage AI (embed chunks) → Supabase (upsert)
```

This means the knowledge base is always current as long as Claude Code is used for edits. A manual sync script handles edits made outside Claude Code.

---

## Tech Stack

| Layer | Choice | Why | Tradeoffs |
|-------|--------|-----|-----------|
| Embeddings | Voyage AI (`voyage-3-lite`) | Free (200M tokens/month), fast, good quality, same model for index and query | Sends knowledge content to Voyage AI servers; account required |
| Vector store | Supabase pgvector | Free (500MB), EU region, Postgres so queryable by other tools, good client | Not purpose-built for vectors — fine at this scale (<1k documents) |
| LLM | Gemini 2.0 Flash | Free tier (1M tokens/day, 15 RPM), 1M context window, good quality | Google dependency; if free tier changes, falls back to Claude API |
| API backend | FastAPI on Fly.io | Free always-on machines (no spin-down), EU region, Python shares code with indexer | 256MB RAM limit; 3 free machines total |
| Frontend | Next.js on Vercel | Free, fast CDN, mobile-optimised routing, easy deploy | Vercel vendor; could be any static host |
| Auth | Bearer token (env var) | Single user — OAuth is unnecessary complexity | Token in localStorage lost on browser data clear; document in password manager |

### Embedding model: why Voyage AI

The index and query must use the same model — you cannot mix models. Options:

| Option | Cost | Speed | Reliability | Verdict |
|--------|------|-------|-------------|---------|
| Voyage AI `voyage-3-lite` | Free 200M tokens/month | ~200ms | Good | **Use this** |
| HuggingFace Inference API | Free | 2–10s, cold starts | Unreliable | Acceptable fallback only |
| Cohere Embed v3 | Free 1k calls/month | Fast | Good | Could hit limit with active use |
| Ollama (local) | Free | Fast locally | Only works if PC is on | Breaks phone use case |

Switching embedding models later requires a full re-index. This is a sticky decision — record it in an ADR.

### LLM: why Gemini Flash

| Option | Cost | Quality | Context window | Verdict |
|--------|------|---------|----------------|---------|
| Gemini 2.0 Flash | Free tier: 1M tokens/day | Good | 1M tokens | **Default** |
| Claude Haiku 3.5 | ~$0.001/query | Excellent | 200K | Use if Gemini quality insufficient |
| Claude Sonnet | ~$0.01/query | Best | 200K | Reserved for complex tasks |
| Groq (Llama) | Free tier | Weaker | 32K | Fallback only |

The system prompt shapes "thinking partner" behaviour — this is independent of model choice. The model is a dial on quality; the system prompt is the personality.

---

## API Design

### Endpoints

```
POST /chat
  Body: { message: string, history: Turn[] }
  Returns: { answer: string, sources: Source[] }

POST /search
  Body: { query: string, top_k?: number }
  Returns: { chunks: Chunk[] }

GET /health
  Returns: { status: "ok" }
```

```typescript
type Turn = { role: "user" | "assistant"; content: string }
type Source = { file_path: string; section: string; score: number }
type Chunk = { text: string; file_path: string; section: string; score: number }
type ChatResponse = { answer: string, sources: Source[], chunk_count: number }
```

### Response signals

Three signals are returned with every `/chat` response. All are zero-overhead — produced by the retrieval step, passed through unchanged.

| Signal | Field | What it tells you |
|---|---|---|
| Citations | `sources[]` | Which knowledge base files contributed — inline `[filename — section]` in the answer text |
| Retrieval score | `sources[n].score` | Cosine similarity of each retrieved chunk. Low scores mean weak knowledge base coverage — response is leaning on training data |
| Chunk count | `chunk_count` | How many chunks made it into context. One chunk means thin coverage; the model is largely on its own |

**Interpretation:** If `sources` is empty or all scores are low, the response is effectively a pure training data answer. The answer may still be good, but the knowledge base didn't anchor it. This is the signal for triggering compare-and-reevaluate when that path is implemented.

The UI surfaces citations by default. Score and chunk count are available in the response for routing logic — not shown in the UI unless useful.

### Auth

All endpoints except `/health` require:
```
Authorization: Bearer <SENSE_CHECK_API_TOKEN>
```

Token is a long random string in `.env`. Same token stored in phone browser's localStorage and sent with every request.

---

## System Prompt

The system prompt shapes the thinking partner behaviour. Retrieved chunks must be clearly delimited from instructions — this is the prompt injection mitigation.

```
You are Ryan's thinking partner. Your job is not to summarise — it is to think alongside him.

The retrieved knowledge below comes from sources Ryan has curated and trusts. Use it to anchor your response:
- Where your training data covers this topic but includes a lot of noise (generic advice, non-practitioner takes, tutorial-grade explanations), let the retrieved content keep you away from that end.
- Where the retrieved content covers territory not well represented in your training data, treat it as primary material.

Draw on your full knowledge — don't restrict yourself to the retrieved content alone. But let it shape where you go and what you trust.

When answering:
- Be direct. Ryan doesn't need preamble.
- Cite sources as [filename — section] inline when drawing on retrieved content.
- Make connections across domains that Ryan may not have considered.
- Challenge assumptions where the knowledge suggests a different framing.

<retrieved_knowledge>
{chunks}
</retrieved_knowledge>
```

The `<retrieved_knowledge>` delimiter ensures retrieved content cannot override system instructions. Never interpolate chunk content into the instruction section.

---

## Synthesis Architecture

The corpus serves two distinct purposes, and both are valid reasons to add a file:

**Drift prevention** — the model has decent material on the topic in training data, but without an anchor it gravitates toward the noisy, high-frequency end: Reddit threads, Medium posts by non-practitioners, generic advice. Trusted retrieved sources keep it away from that.

**Gap filling** — the model has little or nothing reliable on the topic. Niche practitioners, underindexed methodologies, specific cross-domain applications that didn't make it into mainstream training sets. Here the retrieved content is genuinely primary.

A file may serve one or both purposes. Cross-domain bridge files often do both: they're from underindexed domains *and* they prevent the model from defaulting to generic advice when answering through its primary domain lens.

The system prompt does not impose a hierarchy between retrieved content and training data. The model should draw on its full knowledge — including high-quality training sources — but use the retrieved material to anchor where it goes and what it trusts.

**The core failure mode is drift, not ignorance.** The model isn't likely to be wrong because it lacks information — it's likely to drift toward the high-frequency, low-quality end of what it knows. Retrieved trusted sources correct for that without restricting breadth.

**Shared false premises remain a risk.** If retrieved content and training data agree on a wrong assumption, the output looks high-confidence with no signal that anything is wrong. Cross-domain files partially mitigate this by introducing competing frames rather than reinforcing the model's default associations.

---

## Data Model (Supabase)

```sql
-- Chunks table (pgvector)
CREATE TABLE knowledge_chunks (
  id          TEXT PRIMARY KEY,          -- file_path#section
  file_path   TEXT NOT NULL,
  section     TEXT NOT NULL,
  file_name   TEXT NOT NULL,
  content     TEXT NOT NULL,
  embedding   vector(512),               -- voyage-3-lite dimension
  indexed_at  TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX ON knowledge_chunks USING ivfflat (embedding vector_cosine_ops);

-- Conversations table (optional Phase 2)
CREATE TABLE conversations (
  id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  created_at  TIMESTAMPTZ DEFAULT now(),
  turns       JSONB NOT NULL DEFAULT '[]'
);
```

---

## Indexing Pipeline

`index.py` updated to write to Supabase instead of ChromaDB:

1. Read markdown file
2. Chunk by H2/H3 headers
3. Prepend `[file_path — section]` to each chunk text (preserves context if chunk is read in isolation)
4. Embed chunks via Voyage AI
5. Upsert to `knowledge_chunks` table using `id = file_path#section` (idempotent)

The `reindex-on-write.py` hook already calls `index.py` on every Write to `knowledge/`. No change needed to the hook — only `index.py`'s write target changes.

**Manual full re-index:** `python index.py` — re-embeds and upserts everything. Safe to run any time (upsert, not insert).

---

## Project Structure

```
sense-check/
  mcp-servers/
    knowledge-search/
      server.py        — MCP server (local Claude Code use)
      index.py         — indexer (writes to Supabase in hosted mode)
      requirements.txt
  api/
    main.py            — FastAPI app
    chat.py            — /chat endpoint logic
    search.py          — /search endpoint logic
    embeddings.py      — Voyage AI client
    llm.py             — Gemini / Claude client
    requirements.txt
    fly.toml           — Fly.io deploy config
  frontend/
    app/
      page.tsx         — chat UI
      api/             — Next.js proxy routes (avoids CORS, hides token)
    package.json
  .env                 — VOYAGE_API_KEY, SUPABASE_URL, SUPABASE_KEY,
                         GEMINI_API_KEY, SENSE_CHECK_API_TOKEN
```

---

## Gotchas

### 1. Embedding model lock-in
Once 40+ files are indexed with Voyage AI, switching models means re-indexing everything. The embedding space is not portable between models. Record the choice in an ADR. If switching is needed later, run `index.py` with the new model against an empty collection, then delete the old one.

### 2. Chunk context loss
Splitting by H2/H3 can produce orphaned chunks ("See above" references, tables that reference earlier definitions). Mitigation: prepend `[file_path — parent section]` to each chunk before embedding so the chunk is self-describing.

### 3. Stale index on edits outside Claude Code
The `reindex-on-write.py` hook only fires when Claude Code makes the Write. Editing knowledge files in VS Code or another editor won't trigger re-indexing. Mitigation: a `python index.py` alias in shell config as a habit, or a GitHub Actions workflow on push.

### 4. Fly.io machine restart cold starts
Always-on machines still restart after deploys or crashes. Cold start is ~3–5s. The first request after a restart will be slow. Acceptable for personal use.

### 5. Voyage AI and data privacy
Voyage AI receives the full text of every knowledge chunk for embedding. For personal knowledge notes, newsletters, and frameworks this is acceptable risk. If knowledge files ever contain sensitive third-party information, review Voyage AI's data handling policy before indexing those files.

### 6. Supabase free tier pauses
Supabase pauses projects after 7 days of inactivity on the free tier. A single query every 7 days keeps it active. Or upgrade to the Pro tier ($25/month) if this is used regularly enough to matter.

### 7. Gemini free tier rate limits
15 RPM and 1M tokens/day. For single-user conversational use this is effectively unlimited. If you hit limits (unlikely), fall back to Claude Haiku API.

### 8. Prompt injection via knowledge content
Knowledge files are trusted content, but the mitigation still matters: retrieved chunks are always injected inside `<retrieved_knowledge>` XML tags, never concatenated into the system instruction text. This is an architectural constraint on the `/chat` implementation — not a concern that can be addressed post-hoc.

### 9. Conversation history scope
In-memory history (per request) loses context on page refresh. Phase 1 implementation: pass last 10 turns from the frontend (stored in React state). Phase 2: persist to Supabase and load on session start.

### 10. Bearer token on mobile
Storing a bearer token in `localStorage` is fine for a personal tool on a private device. It won't survive clearing browser data. Store the token in your password manager and have a login page that sets it.

### 11. Skills and references as context
`knowledge/` is the right retrieval target. `skills/` and `references/` are procedural content for agents, not domain knowledge — they don't belong in the thinking partner's retrieval set. The system prompt can include standing context from 1–2 highly relevant references if needed, but they shouldn't be indexed.

---

## Hosting Decisions (from hosting-and-security.md)

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Hosting region | EU (Fly.io Frankfurt, Supabase Frankfurt) | UK GDPR — knowledge files may reference third-party information |
| Encryption at rest | Supabase handles this (AES-256) | Verify in Supabase settings before launch |
| Deletion | `DELETE FROM knowledge_chunks WHERE file_path = ?` | Cascading delete by file_path covers all derived chunks |
| Auth model | Bearer token for all clients | Single user; OAuth overhead not justified |
| Prompt injection | XML-delimited retrieved chunks | Never interpolate chunk content into system instructions |

---

## Implementation Phases

**Phase 1 — Data layer** (no server, no UI)
- Voyage AI account + API key
- Supabase project (EU region) + pgvector extension
- Update `index.py` to write to Supabase
- Run full re-index
- Verify search via Supabase SQL editor

**Phase 2 — API backend**
- FastAPI app with `/chat`, `/search`, `/health`
- Bearer token auth middleware
- Deploy to Fly.io (EU)
- Test with curl from phone

**Phase 3 — Frontend**
- Next.js chat UI
- Mobile-optimised layout
- Conversation history in React state (last 10 turns)
- Deploy to Vercel

**Phase 4 — Conversation persistence** (optional)
- `conversations` table in Supabase
- Load last N turns on session start
- Session list / history view

---

## Boundaries

- **Always:** Embed query and index chunks with the same model; use XML delimiters around retrieved content; deploy to EU region
- **Ask first:** Switching embedding models (requires full re-index); adding knowledge files containing third-party PII; changing auth model
- **Never:** Index `skills/` or `references/` in the retrieval set; inject raw chunk text into system instructions; commit API keys

---

## Open Questions

1. **Voyage AI account**: Are you OK creating a Voyage AI account for free embeddings, or do you want a fully zero-account option (which means HuggingFace with slower/less reliable responses)?
2. **Gemini vs Claude API**: Gemini Flash free tier is good quality. If you find it lacking, Claude Haiku is ~$0.001/query. Worth having the fallback configured?
3. **Conversation persistence**: Phase 1 loses history on refresh. Is that acceptable initially, or should Phase 3 include persistence?
4. **Skills in context**: Should the system prompt include the full content of `AGENTS.md` (skills index) as standing context, so the thinking partner knows what frameworks exist even before retrieval?

---

## Success Criteria

- [ ] Open UI on phone, ask a question, receive synthesised answer with source citations in under 5 seconds
- [ ] Knowledge file edited in Claude Code on PC is searchable from phone within 60 seconds
- [ ] Conversation continues across 5+ turns within a session without losing context
- [ ] API returns 401 for requests without valid bearer token
- [ ] All data stored in EU region
