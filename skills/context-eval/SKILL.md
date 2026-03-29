---
name: context-eval
description: Evaluate whether a proposed context document (knowledge file, skill, or reference) is worth writing — or whether the model handles it well enough already. Run before creating any new context document.
type: skill
---

# Knowledge Value Evaluation

Run this before writing any new knowledge file, skill, or reference. Prevents adding content that costs context with no behaviour change, or actively degrades model performance.

---

## Step 0: Simulate the default

Before any evaluation, simulate what the model would output for a representative question in this domain with no knowledge files loaded.

> *"If a user asked about this topic right now, what would I produce without the file?"*

Run that simulation mentally. Then: **is that output sufficient for the intended use case?**

- If yes → **SKIP**. The file adds token cost with no behaviour change.
- If no → proceed through the steps below.

---

## Evaluation steps

### 1. Default adequacy

Score the simulated default output:

| Result | Action |
|--------|--------|
| Sufficient — correct format, depth, and lens | Skip |
| Wrong lens (e.g. consumer product framing when public sector is needed) | Lens correction in AGENTS.md — not a knowledge file |
| Correct direction but missing operational specifics (timings, counts, named gotchas) | Write |
| Wrong answer — model would actively mislead in this context | Write |

---

### 2. Cross-domain bridge test

Ask: *Would a question framed in domain A vocabulary naturally surface this domain B material?*

Examples:
- "How do I interview users?" → would the model draw on interrogation or forensic interviewing technique?
- "How do I structure a pitch?" → would the model draw on trial advocacy or rhetorical analysis?
- "How do I plan a service?" → would the model draw on military campaign planning or logistics?

If no, the domain A framing suppresses domain B material → **strong signal to write**.

This is the highest-value case in this knowledge base: the model knows the content but won't retrieve it from the expected question. A file that creates this bridge earns its place. The model defaults to answering domain A with domain A material — files that borrow from other disciplines are what make the knowledge base worth having.

---

### 3. Operational specificity check

Does the proposed content contain specifics the model wouldn't reliably include?

- Named participant counts, timings, sequencing
- Specific gotchas or failure modes from practice
- A curated shortlist from a large field ("these six, not all twenty")
- Private decisions or constraints not in any public source

If yes → **Write**. Specificity justifies documenting things the model knows in general terms.

---

### 4. Prior conflict risk

How close is this content to the model's existing strong priors?

| Relationship to model priors | Risk | Action |
|------------------------------|------|--------|
| Clearly divergent — different domain or conclusion | Low | Write |
| Near-consensus with slight modifications | High | Skip or harmful — model cannot resolve which is authoritative; produces persistent hedging |
| Thin version of something model knows deeply | Harmful | Skip — anchors to your shallow version, replacing richer trained understanding |

The near-consensus case is the most dangerous. A document that says something almost-but-not-quite matching strong priors creates unresolvable conflict — the model hedges, applies inconsistently, and the failure is subtle and hard to diagnose.

---

### 5. Skills-specific check

If the proposed document is a skill (procedural steps):

- Does it proceduralize something the model handles well through contextual judgment?
- If yes → **Skip or harmful**. Procedural rigidity replaces adaptive quality. A vague skill that partially overrides a domain the model handles well by judgment produces consistently worse outcomes than no skill.
- If the workflow is genuinely non-obvious, project-specific, or requires routing logic → Write.

---

### 6. Staleness check

- Is the content current and verifiable now?
- Stale content written with authority overrides correct priors confidently — the model cannot detect staleness.
- If you cannot verify it → **Skip until verified**.

---

### 7. Corpus impact

- Does adding this file increase or decrease signal-to-noise ratio in the corpus?
- A high-signal corpus of 20 files outperforms a large mediocre corpus of 60. The lost-in-the-middle effect is real — long irrelevant material buries the files that matter.
- If the file would dilute the existing corpus → **Skip**.

---

## Decision output

State one of:

**WRITE** — the file moves the model toward the specific correct answer for this context. State which step(s) justify it.

**SKIP** — the model handles this adequately. The file adds token cost with no behaviour change.

**HARMFUL** — the file would actively degrade performance. Name the mechanism: prior conflict, thin coverage, procedural rigidity, or stale content.

---

## Quick reference

| Signal | Decision |
|--------|----------|
| Default output is sufficient for the use case | Skip |
| Wrong default lens for this domain | Lens correction in AGENTS.md, not a knowledge file |
| Domain B methodology that improves domain A answers | Write — cross-domain bridge |
| Operational specifics not reliably in default output | Write |
| Near-consensus with slight modifications | Harmful — prior conflict |
| Thin version of something model knows deeply | Harmful — anchors to shallower version |
| Skill proceduralizating adaptive judgment | Harmful — rigidity replaces quality |
| Stale or unverified content | Skip until verified |
| Would dilute existing corpus | Skip |
