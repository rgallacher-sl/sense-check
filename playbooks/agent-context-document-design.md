---
name: agent-context-document-design
description: When to write agent context documents (knowledge files, skills, references, AGENTS.md) — what adds value, what's redundant, what actively degrades performance
type: playbook
---

# Agent Context Document Design

## The mechanism

When you query an LLM, you're sampling from the weighted average of how that topic was discussed across its training data. The output is the **consensus** — the mainstream answer from the most frequent, highest-authority sources. This is the model's default, and it fires before any context document is loaded.

Context documents — knowledge files, skills, references, AGENTS.md — add value only where your correct answer **diverges from that default**. Where your answer matches the consensus, a document adds token cost with no behaviour change. Where it poorly overrides a well-established default, it degrades performance. The design question is not "should I document this?" but "does documenting this change what the model does?"

---

## Default bias profiles

Understanding what the model defaults to tells you exactly where documents earn their place.

### UX and product problems

| Source | Weight |
|--------|--------|
| Nielsen Norman Group | Dominant — defines "good UX reasoning" in training data more than anything else |
| UX Collective / UX Planet (Medium) | High volume — practitioner-written, variable quality, shapes the "here are 5 principles of..." default |
| Interaction Design Foundation | Structured, educational — contributes definition-and-framework type answers |
| Design system docs (Material, Apple HIG, GOV.UK, Atlassian) | Well-indexed — shapes pattern and component answers |
| Books via secondary literature | Norman, Krug, Sprint, Hooked — the ideas as repeated across thousands of blog posts, not the source text |
| Design-led company blogs | Airbnb, Google, Spotify — high credibility signal, shapes process and methodology answers |

**Default lens:** consumer digital product, Silicon Valley metrics (engagement, conversion, retention), screen-first, design thinking vocabulary. **Underweights:** public sector, enterprise complexity, service design as distinct from UX, accessibility-first, non-English and non-Western contexts.

### Code problems

| Source | Weight |
|--------|--------|
| GitHub popular repos | Dominant — the model writes code that looks like the top-starred repos in the relevant framework |
| Stack Overflow accepted answers | Shapes *how* it solves problems — strong on common questions, unreliable on novel ones |
| Official docs (MDN, React, Python, etc.) | Authoritative signal — shapes the "recommended way" default |
| Tutorial content (dev.to, CSS-Tricks, Medium) | High volume — contributes vocabulary and explanation structure |
| Company engineering blogs (Stripe, Netflix, Airbnb) | High credibility — contributes architectural and at-scale patterns |

**Default lens:** tutorial-quality happy-path code, JavaScript and Python dominant, popular-repo patterns, npm-first instinct, open source conventions not enterprise ones, 2–3 year lag on newer framework patterns. **Underweights:** production hardening, enterprise complexity, legacy system integration, non-JS/Python languages.

---

## What to write

Documents worth writing share one property: they move the model away from its default toward the specific correct answer for your context.

**Divergences from consensus.** Where your correct answer differs from what NN/g, Stack Overflow, or popular GitHub repos say. The model will confidently give the wrong answer here without guidance.

**Lens corrections.** Cheap framing statements that activate the right part of the model's training before it defaults to the wrong one. "This is a public sector service, not a consumer app" changes which priors fire throughout a session. One sentence in AGENTS.md, outsized effect.

**Your codebase's specific patterns.** Not "how to write React" — how *this codebase* writes React. Which components to reach for, file conventions, utilities that exist. The model cannot derive this from training; it doesn't exist there.

**Private decisions and constraints.** Architecture choices, project context, things decided in your project that aren't derivable from the code or any public source.

**Curation decisions.** "Of all the facilitation frameworks, we use these six" resolves the model's ambiguity cheaply. Without this, it picks based on training frequency, which may not match what you want.

**Thin training coverage.** Enterprise complexity, public sector patterns, niche specialist domains. The model's signal here is weak enough that your documents add meaningful new information rather than competing with deep priors.

**Cross-domain borrowing.** Specialist methodology from domain B that should inform answers about domain A, where the model's training association between the two is weak. The model knows the source material — the file creates the retrieval bridge. A user asks "how do I interview research participants?" and gets UX defaults; a knowledge file that places interrogation methodology, CIA reliability filters, or forensic interviewing technique inside `knowledge/communication/` surfaces that material in context. The model wouldn't connect those domains from the question framing alone. This is the primary value of the knowledge base in this project: not restating what the model retrieves reliably, but activating the right material from a different domain when the question is framed in domain A's vocabulary.

---

## What to skip

**Mainstream frameworks and methods.** The model knows what double diamond, Jobs to Be Done, React hooks, and usability heuristics are. Explaining them adds no signal.

**Consensus best practices you agree with.** If your approach matches the mainstream — the document changes nothing. The model gets there without it.

**Popular library or framework docs.** Already deeply embedded. Use context7 to fetch live versions when currency matters.

**Patterns derivable from reading the codebase.** If the pattern exists in the code, the model can read it directly. A document describing what's already there adds cost, not information.

**Human-readable process docs.** Onboarding guides, meeting formats, HR-style documentation. Written for human context, poor signal-to-noise for agent retrieval.

---

## What to avoid

**Thin versions of things the model knows deeply.** If the model has NN/g's full heuristics embedded, a 3-sentence summary of usability principles may anchor to your shallow version over its richer trained understanding. You have replaced depth with a worse version of the same thing.

**Near-consensus content with slight modifications.** The model has strong priors. A document that says something almost-but-not-quite matching its training creates unresolvable conflict. It cannot tell which is authoritative. This produces subtle, consistent friction — hedging, inconsistent application — that is harder to diagnose than no document at all.

**Volume without signal.** The lost-in-the-middle problem is real: a large, mediocre corpus buries the few documents that actually matter. The model attends more strongly to the beginning and end of its context; long irrelevant material dilutes the valuable content. A smaller, high-divergence corpus consistently outperforms a large, comprehensive one.

**Framing that reinforces the wrong default lens.** Calling your complex enterprise tool an "app", or describing case workers as "customers" — the model loads its consumer product priors and applies them throughout. Documents that repeat this framing amplify the bias rather than correcting it.

**Stale content written with authority.** The model cannot detect staleness. It applies outdated conventions with the same confidence as current ones — overriding correct priors with wrong ones. Unverified documents are worse than no documents.

---

## Applies to all context layers

The same test applies regardless of where the document lives. What differs is the type of content worth encoding per layer.

| Layer | Worth encoding |
|-------|----------------|
| `knowledge/` | Domain facts, private context, niche coverage, curated selections from large domains |
| `skills/` | Workflow routing, when-to-use logic, divergences from default behaviour, codebase-specific patterns |
| `references/` | Decision logic, checklists with project-specific choices, architectural constraints |
| `AGENTS.md` / `CLAUDE.md` | Structural behaviour, always-loaded rules, lens corrections |

**Skills carry an additional risk.** A vague skill that partially overrides a domain the model handles well by judgment can make behaviour more mechanical and less adaptive than no skill at all. Procedural steps for tasks the model does well through contextual reasoning are actively harmful — they trade adaptive quality for rigid compliance with a script that may not fit the situation.

---

## The decision test

> *Does this document move the model away from its default toward the specific, correct answer for this context? If not, it costs context window. If it contradicts the default poorly, it degrades it.*

| Situation | Write a document? |
|-----------|-------------------|
| Your approach matches mainstream practice | No |
| Your approach diverges from mainstream | Yes |
| Widely published framework or method | No |
| Your specific application of that method | Yes |
| Popular library or framework docs | No — use context7 |
| Your codebase's specific conventions | Yes — as a skill |
| Generic best practices | No |
| Lens correction for domain or context | Yes — one line in AGENTS.md |
| Niche or underrepresented domain | Yes — knowledge file |
| Workflow routing / when-to-use logic | Yes — skill or reference |
| Consensus content you agree with | No |
| Stale information you haven't verified | No |
