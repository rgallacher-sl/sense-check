---
type: general
---

# Source Quality and Synthesis in RAG Systems

## The problem

LLMs drift toward the high-frequency end of their training data. That end is dominated by Reddit threads, Medium posts by non-practitioners, SEO tutorials, and generic advice repeated across thousands of sites. The model isn't wrong because it lacks information — it drifts because low-quality content is overrepresented and pulls responses toward the average.

Adding a retrieval layer (RAG) doesn't fix this by default. If the synthesis step blends retrieved content with training data without direction, the drift continues — the retrieved content gets absorbed into the same generic response shape.

---

## What the corpus is for

Training data already contains high-quality material. Well-regarded books, respected engineering blogs, experienced practitioners — these are well represented. The corpus is not here to replicate them.

It serves two purposes:

**Drift prevention.** On broad or ambiguous queries, the model gravitates toward the noisy end of what it knows. Trusted sources in the corpus anchor responses away from that end without restricting the model's full knowledge.

**Gap filling.** Some material is genuinely underrepresented in training data — niche practitioners, underindexed methodologies, specific cross-domain applications that didn't make it into mainstream sources. Here the retrieved content is primary rather than corrective.

A file may serve one or both. Cross-domain bridge files often do both: they're from underindexed domains *and* they prevent the model from defaulting to generic advice when answering through its primary domain lens.

---

## The synthesis prompt pattern

The synthesis step should tell the model what the retrieved content is for — not impose a hierarchy, but give direction:

```
The retrieved knowledge below comes from sources I've curated and trust.
Use it to anchor your response:
- Where your training data covers this topic but includes a lot of noise,
  let the retrieved content keep you away from the generic, low-quality end.
- Where the retrieved content covers territory not well represented in your
  training data, treat it as primary material.

Draw on your full knowledge — don't restrict yourself to the retrieved
content alone. But let it shape where you go and what you trust.
```

Key design decisions:

1. **Does not create a hierarchy** — the model should still draw on its full knowledge including high-quality training sources; the corpus anchors rather than replaces
2. **Names both purposes** — drift prevention and gap filling require slightly different handling; naming them lets the model apply the right one
3. **No mandatory output structure** — forcing a three-part format for every response manufactures tension when none exists; let the model calibrate to the question

---

## The core failure mode: drift, not ignorance

The model isn't likely to give a bad answer because it lacks information. It's likely to give a bad answer because it drifted toward the high-frequency, low-quality end of what it knows. This is the failure the corpus corrects for.

This also means: a file covering a topic the model already handles well, from a source it already knows, adds indexing cost with no behaviour change. The test before adding a file: ask the model cold. If the answer is already grounded and non-generic, the file is probably redundant. If it drifts toward slop or is thin, the file earns its place.

---

## The second failure mode: shared false premises

When retrieved content and training data agree on a wrong assumption, the output looks high-confidence with no signal that anything is wrong. This is harder to catch than an obviously wrong answer.

Partial mitigation: cross-domain files introduce competing frames rather than reinforcing the model's default associations. A file on forensic interviewing applied to user research doesn't just add content — it makes the model engage with assumptions it would otherwise reproduce unchallenged.

---

## Prompting spine for high-quality outputs (without RAG)

When retrieval isn't available or the question is exploratory, use this sequence to force the same quality of reasoning:

1. **Map the space** — "What are the main ways to think about this problem?"
2. **Select** — "Which of these matter most for my specific goal, and why those over others?"
3. **Answer** — "Produce an answer using only the selected dimensions. No fluff."
4. **Stress-test** — "What would an expert critique here? Where is this likely wrong or incomplete?"

The selection step forces commitment to a specific slice of knowledge before generating. The stress-test step surfaces the assumptions the answer depends on. Together they replicate the anchoring function of retrieved trusted sources.

---

## What not to do

**Don't tier the corpus.** Classifying files as high/mid/low signal and filtering at query time introduces a new blind spot: the classification is made once at curation time, is often wrong about adjacent domains, and makes cross-domain retrieval harder. The curation decision happens before indexing — everything in the corpus is already trusted.

**Don't impose a hierarchy between retrieved and training content.** The model has good material in training data too. "Treat retrieved as expert, training as broad" suppresses knowledge the model should use. The corpus anchors; it doesn't replace.

**Don't force a three-part structure universally.** Mandatory divergence sections produce hollow content or fabricated tensions when both sources point the same way. Make structure conditional on what the response actually needs.

---

## Where this applies

- Any RAG system over a curated corpus
- Multi-agent synthesis pipelines — the final pass must adjudicate, not average
- Single-prompt design where retrieval isn't available (use the prompting spine above)
