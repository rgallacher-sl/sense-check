---
name: knowledge-formatting
description: Use when writing content that an AI agent will retrieve and reason over — knowledge base entries, memory files, context documents, RAG chunks, skill bodies, or any structured knowledge intended for agent consumption. Triggers on "knowledge base", "agent-readable", "how to write for AI", "format for retrieval", "context document".
---

# Knowledge Formatting for Agent Consumption

How to write content that agents can retrieve accurately and reason over without ambiguity. Applies to memory files, knowledge bases, RAG documents, skill bodies, and any structured context.

---

## Core Principle

**Agents process text literally.** Every word costs tokens. Vague phrasing produces vague answers. Dense narrative buries signal. Write for precision, not for a human reader.

---

## Format Rules

### 1. Declarative statements, not narrative

Lead with the fact. Context goes after.

```markdown
# Good
Auth uses JWT. Access tokens expire in 15 minutes. Refresh tokens are stored in httpOnly cookies.

# Bad
We've been thinking about how to handle auth and after some discussion we landed on JWT,
which seemed like the right fit for our use case because of the stateless nature...
```

### 2. One topic per file

Each file answers one class of questions. Agents load files whole — a mixed-topic file loads irrelevant content every time any part of it is needed.

```
# Good
auth_strategy.md       ← auth only
api_conventions.md     ← API patterns only
deployment_config.md   ← deploy config only

# Bad
backend_notes.md       ← auth + API + deployment + misc thoughts
```

### 3. Frontmatter on every file

```markdown
---
name: auth_strategy
description: JWT setup, token lifetimes, cookie config, refresh flow — load when auth questions arise
type: project
---
```

The `description` is how the agent decides whether to load the file. Make it specific and query-like — write it as the question this file answers, not as a title.

### 4. Lead with the rule, trail with why

```markdown
# Good
Refresh tokens rotate on each use. **Why:** compromised tokens self-invalidate after one use.

# Bad
Because we were concerned about token theft and replay attacks, we decided to implement
rotation so that each time a refresh token is used it gets replaced with a new one.
```

### 5. Avoid hedging language

Hedging forces the agent to qualify every answer it derives from the content.

```markdown
# Good
The API is REST. GraphQL is not used.

# Bad
We're probably going to stick with REST for now, though GraphQL might make sense later.
```

---

## Format Selection by Content Type

Choose the format that matches the shape of the content — not personal preference.

| Format | Best for | Avoid when |
|--------|----------|------------|
| **Markdown** | Rules, decisions, conventions, mixed prose+structure | Content is purely tabular or structured data |
| **YAML** | Config values, field definitions, enums, key-value facts | Content has prose explanations that need context |
| **JSON** | API schemas, structured data consumed programmatically | Human-authored knowledge — too noisy to write by hand |
| **Tables (in Markdown)** | Comparisons, mappings, lookup data | Cells need more than ~10 words — use a list instead |
| **Code blocks (in Markdown)** | Examples, schemas, commands | Explanatory content — don't hide facts inside code blocks |
| **CSV** | Bulk structured data (hundreds of rows) | Anything with nested structure |
| **Plain text** | Last resort only | Almost always — use Markdown instead |
| **PDF / DOCX** | Source/upload format only | Never store in the knowledge base directly — extract first |
| **Images / diagrams** | Supplementary to text | Primary knowledge carrier — agents need text to reason |

**Default:** Markdown with YAML frontmatter covers ~90% of cases.

---

## On Receiving Uploaded Knowledge

This section applies only when the user is **adding or updating knowledge base content** — not when querying or asking questions against existing knowledge. Do not assess or comment on format during normal queries.

When a user uploads or pastes content to add to the knowledge base, assess the format before processing. If a different format would meaningfully improve retrieval or reasoning accuracy, say so before proceeding.

**Assess for:**

| Signal | What to say |
|--------|-------------|
| Dense narrative prose | "This would be easier to reason over as bullet points or a structured summary — want me to convert it first, or work with it as-is?" |
| Scanned PDF / image with text | "I can extract the text but may miss structure — do you have a text or Markdown version?" |
| Spreadsheet / CSV pasted as text | "A structured format (YAML or a Markdown table) would let me retrieve specific values more accurately — want me to reformat this?" |
| Slide deck content without hierarchy | "If you can share the slide titles alongside the body text, I can chunk this more accurately." |
| Mixed topics in a single document | "This covers several topics — I'll get better results if I split it by topic before storing. Want me to do that?" |

**Don't flag if** the format is already clean and well-structured — only interrupt when the format is genuinely limiting accuracy. Default to processing and noting the suggestion briefly, not blocking.

---

## Ingesting Formats You Don't Control

When users upload content (PDFs, notes, images, slides), the upload format is less important than what you normalize it to after ingestion. Quality comes from the extraction pipeline, not the source.

### PDF
- Extract text with a layout-aware parser (e.g. `pdfplumber`, `pymupdf`) — not a basic text stripper
- Preserve heading hierarchy where possible; use it as chunk boundaries
- Tables in PDFs lose structure on extraction — detect and reformat as Markdown tables
- Discard headers, footers, page numbers — they add noise, not signal
- If the PDF is scanned (image-based), run OCR first; flag low-confidence extractions

### Images and diagrams
- Run vision model extraction to produce a text description + any embedded text
- Store extracted text as a Markdown file linked to the original image
- Describe spatial relationships explicitly: "Left column shows X, right column shows Y"
- Don't rely on the image alone — agents need the text form to retrieve and reason

### Handwritten notes / photos of whiteboards
- OCR + vision extraction, same as images
- Flag uncertain words explicitly: `[unclear: possibly "threshold"]`
- Structure the output — don't dump raw OCR text; identify headings, bullets, lists

### Slide decks (PPTX / Google Slides)
- Extract slide title + body text per slide
- Each slide becomes one chunk — titles become headings
- Speaker notes are often the most information-dense part; include them
- Discard decorative text, logo text, slide numbers

### Audio / voice notes
- Transcribe first (Whisper or equivalent)
- Post-process: remove filler words, split at topic shifts, add punctuation
- Label speakers if multi-person

### Structured exports (CSV, JSON, API responses)
- Don't embed raw CSV/JSON into the knowledge base as-is
- Summarize the schema and key facts as Markdown
- Store raw data separately; let the agent query it rather than retrieving it whole

---

## Chunking Strategy (for RAG / retrieval systems)

Chunk at **semantic boundaries**, not fixed character counts.

| Boundary type | Split here |
|---------------|-----------|
| Heading (`##`, `###`) | Yes — new topic |
| Blank line between unrelated paragraphs | Yes |
| Mid-sentence | Never |
| Mid-list | Avoid — keep list items together |

**Target chunk size:** 200–500 tokens. Too small loses context; too large dilutes relevance score.

**Overlap:** 10–15% overlap between adjacent chunks prevents answers being split across chunk boundaries.

---

## What Kills Retrieval Accuracy

| Problem | Effect | Fix |
|---------|--------|-----|
| Narrative prose | Signal buried in connective tissue | Rewrite as declarative statements |
| Mixed topics in one file | Irrelevant content retrieved with relevant | Split by topic |
| Vague description/metadata | File not retrieved when needed | Rewrite description as the question it answers |
| Duplicate content across files | Conflicting answers | Consolidate or add explicit "supersedes X" note |
| Hedging language | Agent inherits uncertainty | State facts directly |
| Long paragraphs | High token cost, low signal density | Use bullet points and short sentences |

---

## Structure Templates

### Fact file
```markdown
---
name: [topic]
description: [the question this file answers]
type: project | user | feedback | reference
---

[One-line summary of the key fact]

**Detail:** [supporting detail]
**Why:** [reason or constraint]
**When to apply:** [when this matters]
```

### Decision record (lightweight)
```markdown
---
name: decision_[topic]
description: Why [X] was chosen over [Y] — load when [topic] decisions come up
type: project
---

**Decision:** [what was decided]
**Alternatives considered:** [what was ruled out]
**Why:** [the reason]
**Revisit if:** [conditions that would change this]
```

### Convention file
```markdown
---
name: conventions_[area]
description: [area] naming, structure, and pattern conventions — load when writing or reviewing [area] code
type: project
---

- [Convention stated as a rule]
- [Convention stated as a rule]
- [Exception, if any]
```

---

## Checklist

**Authoring**
- [ ] Each file covers exactly one topic
- [ ] Frontmatter present with a query-like description
- [ ] Statements are declarative — no narrative, no hedging
- [ ] Facts lead; reasoning trails
- [ ] No content duplicated across files
- [ ] Chunks split at semantic boundaries (headings, topic shifts)
- [ ] File is under 200 lines — split if longer

**Ingestion (user-uploaded content)**
- [ ] Raw format extracted and normalized to Markdown before storage
- [ ] PDFs parsed with layout-aware extractor, not basic text stripper
- [ ] Images and diagrams have a text description stored alongside them
- [ ] Tables reformatted as Markdown tables after extraction
- [ ] Headers, footers, page numbers, and decorative text stripped
- [ ] Uncertain OCR output flagged inline
