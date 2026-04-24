---
name: prompt-quality-mechanics
description: Two tier lists — techniques that shift AI reasoning quality, and physical prompt mechanics that govern what the model attends to
type: playbook
---

# Prompt Quality and Mechanics

Two complementary tier lists. The first covers *what you ask for* — techniques ranked by impact on reasoning quality. The second covers *where and how content sits in context* — physical mechanics that determine what the model actually attends to.

---

## Tier 1: Steering techniques

Ranked by impact on actual reasoning quality, not how commonly they're recommended.

### S — Shifts reasoning quality fundamentally

| # | Technique | Score |
|---|-----------|-------|
| 1 | **Chain-of-thought before answer** — ask the model to reason through the problem before stating the conclusion. The reasoning acts as context that constrains the final answer. | 94 |
| 2 | **Task-type detection** — distinguish eval tasks (consensus-first) from generation tasks (niche-first). Getting this wrong anchors the entire response before a word is written. | 89 |
| 3 | **Inconsistency test** — ask the same question with opposite framing. Disagreement between answers reveals genuine uncertainty; agreement under opposing frames is a real confidence signal. | 83 |

### A — Significant, measurable uplift

| # | Technique | Score |
|---|-----------|-------|
| 4 | **Anti-signal framing** — rule out high-probability outputs rather than asking for low-probability ones. "Not listicle advice, not portfolio aesthetics" outperforms "give me something non-obvious." | 79 |
| 5 | **System prompt primacy/recency placement** — restate critical instructions at the start AND end of the system prompt. Models attend more strongly to both ends; middle placement is systematically under-attended. | 74 |
| 6 | **"What would change your answer?"** — forces the model to map what it's actually uncertain about. More reliable than requesting a confidence score. | 70 |
| 7 | **Temperature calibration per task type** — 0–0.3 for tool use and code; 0.8–1.0 for brainstorming. Getting this wrong shifts the output distribution before any prompt takes effect. | 68 |
| 8 | **"What's the strongest counterargument?"** — activates genuinely different reasoning paths rather than hedging around the original conclusion. | 64 |

### B — Useful, not transformative alone

| # | Technique | Score |
|---|-----------|-------|
| 9 | **Multiple sampling** — run the same prompt several times or across separate conversations. Variance is a reliable uncertainty signal; consistency is a better confidence indicator than any explicit claim. | 55 |
| 10 | **Negative few-shot examples** — show the model what NOT to produce alongside what to produce. More effective than positive examples alone for avoiding default patterns. | 50 |
| 11 | **Audience/stakes framing** — "a senior practitioner will act on this answer." Mild documented effect on register; shifts tone more than correctness. | 42 |
| 12 | **Role framing** ("you are a senior X") — popular, but the accuracy uplift is modest. Shifts style and register, not reasoning quality. Overrepresented in prompt guides relative to actual effect. | 38 |
| 13 | **Positive few-shot examples** — reliable for format and style; minimal effect on reasoning depth. Most useful when output structure matters more than output quality. | 35 |

### C — Surface expression only

| # | Technique | Score |
|---|-----------|-------|
| 14 | **"Be thorough / be detailed"** — produces length over depth. Doesn't change what the model attends to. | 18 |
| 15 | **"Be honest / don't hallucinate"** — the model is always predicting the most likely next token. This instruction changes nothing mechanistically. | 8 |

**The non-obvious read:** The consensus list (role framing, few-shot, "be detailed") lands in B/C. The practitioner gap is S-tier — particularly anti-signal framing and inconsistency testing, which are rarely in mainstream prompt guides but have the most reliable effect on actual output quality.

---

## Tier 2: Physical prompt mechanics

Ranked by impact on what the model actually attends to, based on how the architecture physically processes context.

### S — Direct architectural effects

| # | Mechanism | Score |
|---|-----------|-------|
| 1 | **Position: start of context** — primacy effect. Models attend most strongly to the beginning. Critical instructions placed here are most reliably followed. | 95 |
| 2 | **Position: end of context** — recency effect. The final tokens before generation begins have disproportionate influence on output direction. Restating key constraints here works. | 90 |
| 3 | **System prompt vs user turn** — system prompt content carries higher trust weighting and is processed before user input. Structural rules belong here, not in the user message. | 85 |

### A — Significant attention effects

| # | Mechanism | Score |
|---|-----------|-------|
| 4 | **"Lost in the middle" effect** — well-documented: information buried in the middle of long contexts is systematically underweighted by attention. Critical content should not sit there. | 78 |
| 5 | **Structural delimiters (XML tags, headers, fenced blocks)** — help attention heads segment content. `<instructions>`, `<example>`, `<constraints>` sections are parsed more reliably than undifferentiated prose. | 72 |
| 6 | **Prompt caching** — cached prefixes are pre-computed; the model treats them as settled context rather than live generation. Stable system prompts should be cached; dynamic content goes after the cache boundary. | 67 |
| 7 | **Context length** — longer context dilutes attention across more tokens. The same instruction at position 500 is more reliably followed than at position 50,000. Trim ruthlessly. | 63 |

### B — Moderate, task-dependent effects

| # | Mechanism | Score |
|---|-----------|-------|
| 8 | **Repetition across positions** — restating a rule at start AND end exploits both primacy and recency simultaneously. | 55 |
| 9 | **Tool result vs conversation turn** — content arriving as a tool result is treated as external data, not dialogue. Affects how it's weighed for reasoning. | 48 |
| 10 | **Token density** — verbose phrasing of a constraint uses more tokens without stronger signal. Compressed instructions attend better per token than padded prose. | 42 |

### C — Commonly assumed to matter, minimal actual effect

| # | Mechanism | Score |
|---|-----------|-------|
| 11 | **Markdown formatting alone (bold, bullets)** — improves human readability but doesn't change what the model attends to mechanistically. Content position and channel matter; markdown cosmetics don't. | 20 |
| 12 | **Order within the middle section** — if content is already in the "lost in the middle" zone, shuffling its internal order has minimal effect. Fix placement first. | 12 |

**The actionable read:** Start and end matter most. Middle is a graveyard. System prompt outranks user turn. Cache your stable prefix. Everything else is secondary.

---

## How bad is "lost in the middle" — in human terms

The effect is context-length dependent. It applies to the **whole conversation**, not individual messages — the model sees the entire chat history as one token sequence every time you send something.

| Context size | Real-world equivalent | Risk level |
|---|---|---|
| Under 2K tokens | One-page brief, short email thread (3–4 replies), Wikipedia intro | Negligible |
| 4–8K tokens | Long article or report (5–10 pages), multi-day email thread, 10–15 AI chat exchanges | Starts to matter |
| 32K+ tokens | Short book chapter, a full day of Slack messages, an hour-long AI session with files loaded | Design around it |

**Key clarification:** a single long message is almost never a problem — it's short enough that position effects within it are negligible. The risk is things said early in a long conversation, now buried under everything that came after.

**In a working session:** loading AGENTS.md + a couple of skills + reading files + 20+ exchanges puts you in the 20–40K range. Instructions from early in the session are the ones most at risk. This is also why conversation compaction matters — it's not just efficiency, it's keeping the active window short enough that the recency anchor lands near real content.

---

## Applied to AGENTS.md / system prompt design

| Rule | Rationale |
|------|-----------|
| Critical behavioral triggers at start AND end of AGENTS.md | Exploits primacy + recency; avoids middle burial |
| XML delimiters around high-priority sections | Helps attention heads treat them as discrete segments |
| Just-in-time skill loading (not preloaded) | Prevents burying all skill content in the middle of a long context |
| Boundaries section at end of AGENTS.md | Correct — restates hard limits where recency is strongest |
| Keep AGENTS.md as short as possible | Every line added pushes critical mid-file content deeper into the attention dead zone |
