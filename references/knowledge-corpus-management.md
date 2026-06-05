---
description: Corpus architecture principles for the sense-check knowledge base — load when adding, editing, or reviewing knowledge/ sources
---

# Knowledge Corpus Management

## Target scale

- **Quantity first, synthesis second.** Add sources liberally in the growth phase. Periodic synthesis and cutting passes are how the corpus matures — not pre-emptive limits.
- Corpus audits (`/lint-knowledge`) are the pruning mechanism. Run one when retrieval quality degrades, not on a file-count threshold.
- Source-aware ranking and freshness scoring are useful at scale but should not block ingestion. Add them when precision measurably drops.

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

## Knowledge freshness

Knowledge files do not age visibly — stale content scores as highly as current content and silently degrades responses. To mitigate this:

**Convention:** Every knowledge file must include `last_verified: YYYY-MM-DD` in its frontmatter. Set this when the file is created and update it when the content is reviewed and confirmed still accurate.

**When to update:** After any deliberate content review. If a file is edited substantively, `last_verified` should reflect the date of that edit.

**When to flag:** If you retrieve a file and notice it has no `last_verified` date, or the date is more than 12 months old relative to the current date, treat the content as potentially stale. Note this caveat to the user when citing it.

**Existing files without the field** should have it added when they are next edited — do not add it retroactively to files you are not otherwise changing.

## Corpus density rule

Every chunk in the index must be a plausible answer to some query this tool will receive. Any chunk that would never be the right answer is noise that degrades all retrievals, not just its own.

**Before adding a source, ask:** Is there a realistic query that would retrieve this and benefit from it? If no — do not add it.

## Curation discipline

- The corpus is curated, not accumulated. Raw material is not added directly — it is formatted first.
- Apply the `knowledge-formatting` skill before writing any file that will be chunked.
- Identify gaps from real failed queries, not by anticipating them upfront.
- When a source becomes outdated, remove it. Stale chunks score as highly as current ones — they silently degrade responses.
- **Personal notes and working theories are valid sources.** There is no meaningful distinction between Ryan's own thinking and trusted external material — both go through the same pipeline and retrieval treats them identically. The curation gate is trust, not provenance.

## Just-in-time retrieval over preloading

Not all context should be treated the same way:

| Context type | Load strategy | Rationale |
|---|---|---|
| Structural / procedural (AGENTS.md, CLAUDE.md, skills) | Preload at session start | Governs session-wide behaviour — must be present before any action |
| Domain knowledge (knowledge/) | Retrieve just-in-time | Irrelevant to most steps; loading upfront floods context |
| Tool results, file contents | Retrieve just-in-time | Needed only at the step that requires them |

For domain knowledge and file contents: store lightweight identifiers (file paths, chunk IDs, search queries) as working references. Retrieve specific documents at runtime, only when the current step requires them. This is **progressive disclosure** — the agent incrementally discovers context through exploration rather than receiving it all upfront.

**Why this matters for domain knowledge:** Preloading floods the context with material irrelevant to most steps, diluting attention and increasing cost. Just-in-time retrieval keeps the active context lean and signal-dense.

**File naming and folder hierarchy are behavioral signals.** Folder names, file names, and timestamps convey purpose and recency to the agent. A well-named file in a well-named directory is partially self-describing — the agent can infer relevance before reading the content. Design corpus structure with this in mind: names that are vague or generic (`output.md`, `notes.md`) degrade agent navigation; specific names (`bets-risk-checklist.md`, `decision-audit-protocol.md`) give the agent a retrieval signal before it opens the file.

## When to add vs. when to stop

**Add a source when:** A real query failed to surface relevant reasoning and the gap is clearly a missing knowledge domain.

**Do not add a source when:** The domain is already covered and the new source overlaps significantly with existing chunks. Consolidate instead.

**Stop and reassess when:** Retrieval quality measurably degrades — wrong files surfacing, relevant files missed, or contradictory answers from duplicate coverage. Run `/lint-knowledge` to diagnose before adding more.

## Why this corpus exists and what belongs in it

Training data already contains high-quality material — well-regarded books, engineering blogs, expert practitioners are well represented. This corpus is not here to replicate them. It serves two purposes:

**Drift prevention.** The model's training data also contains a long tail of low-quality, high-frequency content: Reddit threads, Medium posts by non-practitioners, SEO tutorials, generic advice. On broad or ambiguous queries, the model gravitates toward that end. Trusted sources in the corpus anchor responses away from slop without restricting the model's full knowledge.

**Gap filling.** Some material is genuinely underrepresented in training data — niche practitioners, underindexed methodologies, specific cross-domain applications that didn't make it into mainstream sources. Here the retrieved content is primary rather than corrective.

A file may serve one or both purposes. Cross-domain bridge files often do both: they're from underindexed domains *and* they prevent the model from defaulting to generic advice when answering through its primary domain lens.

**Curation implications:**
- A file covering a topic the model already handles well, from a source it already knows, adds indexing cost with no behaviour change. Don't add it.
- A file from a trusted source on a noisy topic is worth adding even if the model has some relevant training data — it prevents drift.
- A file from a genuinely underindexed domain is worth adding even without a specific failed query — it fills a real gap.
- Test before adding: ask the model the question cold. If the answer is already grounded and non-generic, the file is probably redundant. If it drifts toward slop or is thin, the file is worth adding.
