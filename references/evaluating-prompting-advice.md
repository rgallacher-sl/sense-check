---
name: evaluating-prompting-advice
description: Checklist for evaluating whether a prompting guide or tier list is well-grounded — signals to look for and common gaps
type: reference
---

# Evaluating Prompting Advice

Use when assessing a prompting guide, tier list, or set of "best practices" for LLM interaction. Default model behaviour is to engage with the content; this file routes to critique mode instead.

---

## Required presence checks

If any of these are absent, the guide has a significant gap regardless of what else it covers.

| Technique | Why absence is a red flag |
|-----------|--------------------------|
| Chain-of-thought prompting | Strongest empirically backed technique (Wei et al. 2022) — if missing from S/A tier, the guide is not grounded in research |
| Few-shot examples | Established in Brown et al. (2020) — absence or low ranking relative to vague techniques signals poor calibration |
| System-level controls (temperature, max tokens, stop sequences) | These are deterministic and more reliable than text-based equivalents — guides that omit them are scoped only to text prompting without saying so |
| Self-consistency | Sampling multiple reasoning paths (Wang et al. 2022) — absence is acceptable if the guide is beginner-focused, but should be present in any comprehensive list |

---

## Reliability signals

| Signal | What to look for |
|--------|-----------------|
| Evidence labelling | Does it distinguish empirical (named research) from practitioner consensus from anecdotal? Unlabelled rankings treat all techniques as equally grounded |
| Numerical scores | Scores like 94/100 imply measurement — ask what the methodology is. If unstated, the numbers are opinion formatted as data |
| Technique cost | Reasoning techniques (chain-of-thought, tree-of-thoughts, self-consistency) have meaningfully different token costs (1× vs 3–5×) — guides that rank these without noting cost are incomplete |
| Ownership attribution | Does it say who should own each technique (user, system prompt, automated wrapper)? Guides without this are harder to operationalise |

---

## Common inflation patterns to remove

Entries that regularly appear in guides but are not techniques:

| Entry | Why it's not a technique |
|-------|--------------------------|
| "Effort signal" / clean vs messy prompt | A quality prerequisite, not a distinct intervention |
| "Passive drift awareness" | A failure mode description — only useful if acted on |
| Politeness ("please", "thanks") | Negligible measurable effect |
| Fancy wording ("elucidate the mechanisms") | Stylistic — no output quality impact |

---

## Role prompting calibration

"Act as an expert" is routinely ranked too low (near zero) or too high (S-tier). Calibrated view: role prompting is C-tier — it measurably shifts register and domain vocabulary, particularly for zero-shot tasks, but has negligible effect without accompanying constraints. The combination of role + explicit constraints outperforms either alone.

---

## Verified citations

| Claim | Source |
|-------|--------|
| Few-shot examples improve performance | Brown et al. (2020), "Language Models are Few-Shot Learners" |
| Chain-of-thought improves reasoning tasks | Wei et al. (2022), "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models" |
| Self-consistency outperforms greedy decoding | Wang et al. (2022), "Self-Consistency Improves Chain of Thought Reasoning in Language Models" |

Flag any guide that cites research without naming the paper — or names papers that cannot be verified.
