# AI Calibration Techniques

Use these when you need the model to surface genuine uncertainty, pressure-test an answer, or move beyond confident-sounding text into accurate reasoning. Ranked by impact on actual accuracy — not tone or expression.

## S tier — shifts reasoning quality

**Chain-of-thought before answer**
Ask the model to reason through the problem before giving the answer. Empirically validated accuracy improvement (Wei et al. 2022). The reasoning itself becomes context that constrains the final answer.
> "Think through this step by step before answering."

**Inconsistency test**
Ask the same question with opposite framing. Disagreement between answers reveals genuine uncertainty — the model doesn't actually know. Agreement under opposing frames is a reliable confidence signal. [practitioner consensus]
> Ask "is X the right approach?" then separately ask "what's wrong with X?"

## A tier — surfaces real uncertainty

**"What would change your answer?"**
Forces the model to map what it's actually uncertain about. More reliable than asking for a confidence score. [practitioner consensus]

**"What's the strongest counterargument?"**
Activates genuinely different reasoning paths rather than hedging around the original answer. [practitioner consensus]

**Multiple sampling**
Ask the same question several times or across separate conversations. Variance in answers is a reliable uncertainty signal. Consistency is a better confidence indicator than any explicit confidence claim. Formalised as self-consistency by Wang et al. 2022.

## B tier — useful, unreliable alone

**"What's the probability this is wrong?"**
Useful for surfacing uncertainty but model calibration is imperfect — treat as a signal, not a measurement. [practitioner consensus]

**Audience framing**
"A senior practitioner with 20 years experience will act on this answer." Mild documented effect — shifts register and reduces overconfident shortcuts. Not a substitute for A-tier techniques. [practitioner consensus]

## C/D tier — shifts tone only, avoid

**"Be honest" / "don't hallucinate"** — the model is always predicting the most likely next token. This instruction changes nothing mechanistically.

---

## The key distinction

Confidence expression and correctness are independent in language models. S and A tier techniques shift actual reasoning. C/D tier techniques shift surface expression only — they make wrong answers sound more certain.

---

## Citations

| Claim | Source |
|-------|--------|
| Chain-of-thought improves reasoning tasks | Wei et al. (2022), "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models" |
| Self-consistency outperforms greedy decoding | Wang et al. (2022), "Self-Consistency Improves Chain of Thought Reasoning in Language Models" |

Entries marked [practitioner consensus] reflect field experience rather than named studies. Treat them as directionally reliable but not empirically verified.
