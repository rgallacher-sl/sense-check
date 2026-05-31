---
name: quantitative-ux-analysis
description: Statistical heuristics for quantitative UX research — sample sizes, confidence intervals for completion rates, test selection by data type, and problem discovery probability. Load when planning a usability study, analysing completion rates or task times, choosing a statistical test, or answering "how many participants do I need?"
tags: [ux-research, statistics, usability-testing, sample-size, completion-rates, confidence-intervals, sauro-lewis]
last_verified: 2026-05-31
source: Jeff Sauro & James Lewis, Quantifying the User Experience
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
