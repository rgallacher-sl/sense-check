---
name: quantitative-ux-analysis
description: Statistical heuristics for quantitative UX research — sample sizes, confidence intervals for completion rates, test selection by data type, problem discovery probability, SUS/NPS interpretation, problem prioritisation methods, experimental design validity, and sampling strategy. Load when planning a usability study, analysing completion rates or task times, choosing a statistical test, interpreting a SUS or NPS score, prioritising UI problems, or answering "how many participants do I need?"
tags: [ux-research, statistics, usability-testing, sample-size, completion-rates, confidence-intervals, sus, nps, sauro-lewis]
last_verified: 2026-06-09
source: Jeff Sauro & James Lewis, Quantifying the User Experience; ISO 9241-11
---

# Quantitative UX Analysis

---

## Problem Discovery: The 5-User Heuristic

If a usability problem affects 31% of users, a sample of 5 participants has an 85% probability of observing it at least once.

**Formula basis:** Probability of discovery = 1 − (1 − p)^n, where p = problem prevalence and n = sample size.

| Prevalence | 5 users | 8 users | 12 users |
|-----------|---------|---------|---------|
| 10% | 41% | 57% | 72% |
| 20% | 67% | 83% | 93% |
| 31% | 85% | 95% | 99% |

**Implication:** 5 users is adequate for finding common problems in formative (iterative) testing. For rare problems (<10%) or summative (benchmark) testing, larger samples are required.

---

## Confidence Intervals for Completion Rates

Completion rates are binary (1 = success, 0 = failure). Standard Wald CIs are unreliable for small samples or extreme proportions (near 0% or 100%).

**Recommended method: Adjusted-Wald**

For a 95% CI: add 2 successes and 2 failures to the observed data, then apply the Wald formula.
- Specifically: add 1.92 to successes, 3.84 to sample size.
- Reason: The standard Wald interval produces systematically poor coverage below n=100. Adjusted-Wald performs well at all sample sizes.

**Do not use:** Standard Wald for n<100. Clopper-Pearson (exact) is overly conservative and widens intervals unnecessarily.

---

## Task Time Analysis: Log-Transform Required

Task completion times are right-skewed — a few slow users pull the mean up. Confidence intervals computed on raw times are misleading.

**Rule:** Log-transform task times before computing mean and CI, then back-transform to the original scale. This produces a geometric mean rather than an arithmetic mean, which is more representative for skewed distributions.

Failure to log-transform inflates the margin of error and produces intervals that don't reflect typical user performance.

---

## Point Estimate Corrections for Extreme Completion Rates

Raw proportions from small samples are unreliable at extremes (0% or 100%).

| Condition | Method | Adjustment |
|-----------|--------|-----------|
| Rate 0–50% (or 91–100%) | Laplace | Add 1 success, 1 failure |
| Rate 51–90% | None | Use observed proportion |
| Any small sample, unknown prior | Wilson/Adjusted | Add 2 successes, 2 failures |

**When reporting a 0% or 100% result from n≤10:** always correct. A raw 0/5 failure rate is not "0% completion" — the Laplace estimate for 5 failures is 1/7 = 14%.

---

## Statistical Test Selection

**Discrete/binary data (completion rates, conversion):**

| Goal | Small sample | Large sample |
|------|-------------|-------------|
| Compare to benchmark | One-sample binomial | One-sample z-test |
| Compare two groups (different users) | Fisher exact or N-1 two-proportion | N-1 two-proportion |
| Compare two groups (same users) | McNemar exact | McNemar |

**Continuous data (times, rating scales):**

| Goal | Test |
|------|------|
| Compare to benchmark | One-sample t (log-transform for time) |
| Compare two groups, same users | Paired t |
| Compare two groups, different users | Two-sample t |
| Compare 3+ groups | ANOVA |
| Estimate a parameter | t CI (log-transform for time) |
| Investigate relationship | Correlation / regression |

**Sample size rule of thumb:** Quadrupling the sample size halves the margin of error. Doubling n reduces margin of error by ~30%.

---

## UI Problem Severity Framework

Severity = impact × frequency. Both dimensions required for prioritisation.

**Impact levels:**
1. Task-preventing (blocker)
2. Task-delaying (significant friction)
3. Minor effect (irritant)
4. Cosmetic / suggestion only

**Frequency:** Proportion of participants who encountered the problem.

**Prioritisation:** High-impact + high-frequency problems are addressed first. Low-frequency blockers still require fixing but can be scheduled separately from low-impact, high-frequency issues.

---

## Sample Size for Precision (Completion Rates)

To estimate a completion rate within ±10% at 95% confidence: approximately 96 participants.
To estimate within ±5%: approximately 385 participants.

**In practice:** Most formative UX studies use 5–10 participants for problem discovery, not for precise parameter estimation. Summative benchmarking studies require 20–50+ participants to produce reliable metrics.

---

## SUS Scoring: Normative Benchmarking

A SUS score is not a percentage grade. The population mean is 68. A score of 70 is just above average.

**Why this matters:** Reporting a SUS score of 70 as "70%" implies the product is near-failing. It is actually slightly above average. Without the normative anchor, scores are uninterpretable.

**Normative benchmarks (Sauro & Lewis):**

| SUS score | Percentile | Grade |
| --------- | ---------- | ----- |
| 85+ | ~90th | A |
| 72–84 | ~70th | B |
| 68–71 | ~50th | C (average) |
| 51–67 | ~25th | D |
| <51 | <10th | F |

**Home-grown scales do not have this baseline.** A 4/5 on a custom "difficulty" scale is impossible to benchmark — "4/5" on a usefulness scale means something entirely different. Use SUS when cross-product or time-series comparison is needed.

**Cross-domain bridge:** SUS normative scoring is structurally identical to standardised psychometric instruments in clinical psychology — the score only gains meaning against a population distribution.

---

## NPS: Segmentation Score, Not a Mean

NPS is computed by subtracting % Detractors from % Promoters. It is a segmentation score, not an average.

**Segments:**

- Promoters (9–10): growth drivers — recommend the product
- Passives (7–8): satisfied but vulnerable to competitor switching
- Detractors (0–6): create negative word-of-mouth

**Do not use:** standard mean statistics on NPS. The distribution is trimodal and bounded — applying a mean treats a 7 (Passive) and a 3 (Detractor) as equivalent distances from 10, which they are not behaviourally.

**NPS is more volatile than satisfaction means.** Small sample fluctuations produce large swings. Confidence intervals are required before reporting a change as significant.

---

## Problem Prioritisation: Arithmetic vs Multiplication

Two scoring methods produce fundamentally different priority lists.

**Arithmetic (Rubin):** Impact (1–4) + Frequency (1–4). Max = 8.

**Multiplication (Lewis):** % Frequency × Impact Score.

**Why multiplication is better:** Arithmetic produces Middle-Weighted Gridlock. When most problems are "Moderate Impact / Occasional Frequency," they all score 5–6, creating a flat list that paralyses stakeholders.

**Multiplication creates spread:**

- Problem A: 100% frequency × Minor impact (1) = Score 100
- Problem B: 1% frequency × Critical impact (4) = Score 4

Problem A is clearly prioritised, despite lower per-instance severity. This forces explicit, data-driven trade-offs rather than gut-feel sequencing.

**When to use arithmetic:** Only if frequency data is unavailable and you need a rough severity rank from expert estimates alone.

---

## Experimental Design: Internal vs External Validity

Three study architectures, each with a different validity trade-off.

**Experimental (A/B test):** Random assignment to conditions. Highest internal validity — the design change caused the observed difference. Use when you need to prove causation to sceptical stakeholders.

**Quasi-experimental:** Naturally segmented groups (e.g. users in different regions, early adopters vs late majority). High external validity — you are observing users in real conditions. Weak internal validity — group differences may cause the outcome, not the design. Use for generalisability; do not claim causation.

**Correlational:** Identifies relationships without manipulation (e.g. higher SUS correlates with higher NPS). Does not establish causation — a brand halo effect could drive both. Use to identify variables worth testing experimentally, not to claim design fixes.

**Cross-domain bridge:** This validity trade-off triangle maps directly to clinical trial design — RCT (experimental), observational cohort (quasi-experimental), epidemiological survey (correlational).

---

## Sampling: Representativeness Over Size

A large unrepresentative sample is less valuable than a small representative one.

**Case study — Literary Digest 1936 poll:** 2.4 million responses predicted Landon over Roosevelt. Roosevelt won 46 of 48 states. The sample came from telephone directories and car registrations — biased toward wealthy voters in a Depression-era population. Sample size did not compensate for sampling bias.

**Rule:** 5 Arctic explorers outperform a random sample of 1,000 surfers for snowshoe design. Representativeness is the primary lever; size is secondary.

**Sampling plan — four questions (Gordon & Langmaid):**

1. Variable audit: what are the key variables (experience, domain, role, geography)?
2. Prioritisation: which variable most likely affects results? Experience level typically dominates over age.
3. Ideal cross-section: what does a representative sample look like?
4. Consolidation: where can groups be combined without losing signal? Intermediate and experienced users often can be merged to focus study effort on novice friction.

**Stratified sampling beats random sampling** when a known variable (e.g. experience level) strongly influences the outcome — random selection risks underrepresenting critical subgroups.
