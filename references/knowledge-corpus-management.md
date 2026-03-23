---
description: Corpus architecture principles for the sense-check knowledge base — load when adding, editing, or reviewing knowledge/ sources
---

# Knowledge Corpus Management

## Target scale

- **~100 sources** is the operating target for this corpus.
- Below this: retrieval has enough signal to be precise. Curation is manageable for a single-person tool.
- Above this: introduce source-aware ranking (authoritative sources ranked above supplementary ones) before adding more. Do not exceed ~150 sources without freshness scoring in place.

## Retrieval architecture

- **Hybrid retrieval is required** (semantic vector search + BM25 keyword). Pure semantic degrades on specific recall queries ("what did I decide about X"). This tool receives both conceptual and specific queries — hybrid handles both.
- Re-ranking is optional. Add it only if precision is measurably low after hybrid is in place. It adds latency and cost.

## Chunk quality is the primary performance lever

Retrieval quality is a function of chunk quality, not file count. A well-chunked 100-source corpus outperforms a poorly-chunked 200-source corpus.

**Chunk boundaries must be semantic.** Split at headings and topic shifts — never at fixed character counts. Mid-topic splits cause the relevant content to land in two chunks, neither of which scores highly enough to retrieve.

**Target chunk size: 200–500 tokens.** Below 200: insufficient context to score well. Above 500: relevance diluted by off-topic content in the same chunk.

**Overlap: 10–15% between adjacent chunks.** Prevents answers that straddle a boundary from being missed entirely.

## Metadata is mandatory

Every chunk must carry:
- Source file path
- Section heading
- Domain tag (e.g. `strategy`, `service-design`, `ux`, `software`)
- Source type (framework / heuristic / checklist / decision-record)
- Created / updated date

Metadata enables pre-filtering before semantic scoring — faster and more precise than relying on score alone.

## Corpus density rule

Every chunk in the index must be a plausible answer to some query this tool will receive. Any chunk that would never be the right answer is noise that degrades all retrievals, not just its own.

**Before adding a source, ask:** Is there a realistic query that would retrieve this and benefit from it? If no — do not add it.

## Curation discipline

- The corpus is curated, not accumulated. Raw material is not added directly — it is formatted first.
- Apply the `knowledge-formatting` skill before writing any file that will be chunked.
- Identify gaps from real failed queries, not by anticipating them upfront.
- When a source becomes outdated, remove it. Stale chunks score as highly as current ones — they silently degrade responses.

## When to add vs. when to stop

**Add a source when:** A real query failed to surface relevant reasoning and the gap is clearly a missing knowledge domain.

**Do not add a source when:** The domain is already covered and the new source overlaps significantly with existing chunks. Consolidate instead.

**Stop and reassess when:** You are approaching ~100 sources. Audit precision before continuing. If retrieval quality is high, proceed cautiously. If quality has drifted, clean before adding.
