---
name: measurement-under-uncertainty
description: Hubbard methodology for measuring intangibles — calibrated estimation, Rule of Five, Fermi decomposition, Monte Carlo simulation, and the information value filter. Load when a business factor is labelled "intangible", when quantifying uncertainty in a business case, or when deciding what to measure.
tags: [strategy, measurement, uncertainty, decision-making, quantification, business-case, risk, intangibles]
---

# Measurement Under Uncertainty (Hubbard Methodology)

## Core Principle

Measurement = a quantitatively expressed reduction of uncertainty based on one or more observations. Exact values are not required — a reduced range is sufficient.

Three reasons business factors are labelled "intangible":
- Belief that measurement requires certainty (it does not — reduction is sufficient)
- The thing being measured is poorly defined
- Ignorance of empirical methods (small-sample statistics, controlled experiments)

**Clarification Chain:** If it matters → it is detectable. If detectable → it can be detected as a range. If detectable as a range → it can be measured.

---

## Definitions

| Term | Definition | Format |
|------|------------|--------|
| Uncertainty | Multiple possibilities exist; lack of complete certainty | Probabilities assigned to a set of possibilities — "60% chance of X" |
| Risk | Uncertainty where some possibilities involve a loss | Possibilities × probabilities × quantified losses |

---

## Applied Information Economics (AIE) — 5-Step Framework

1. **Define the decision** — identify what the measurement supports. No decision affected = no measurement value.
2. **Quantify current uncertainty** — express existing knowledge as 90% Confidence Intervals.
3. **Compute information value** — calculate the economic value of reducing uncertainty. If cost exceeds value, skip to step 5.
4. **Apply measurement instruments** — sample or experiment on high-value variables only.
5. **Decide** — use reduced uncertainty to choose, accounting for risk tolerance.

---

## Calibration Techniques

Calibrated estimates produce accurate 90% Confidence Intervals (CI). Most people are overconfident — ranges are too narrow. These techniques correct for it:

| Technique | How to apply |
|-----------|-------------|
| **Equivalent Bet** | Compare your range to a 90% probability dial. If you'd prefer the dial over your own range, your range is too narrow. |
| **Absurdity Test** | Start with $0 to $10 billion. Narrow only by eliminating demonstrably ridiculous values. |
| **Pros and Cons** | List 2 reasons the true value falls outside your range; 2 reasons it falls within. |
| **Anti-Anchoring** | Treat upper and lower bounds as separate True/False questions: "Am I 95% certain the value is above the lower bound?" |

---

## Rule of Five

A random sample of 5 items yields a 93.75% probability that the population median falls between the sample's minimum and maximum values.

**Derivation:** Probability of all 5 values landing above or below the median = (0.5)⁵ × 2 = 6.25%. Complement = 93.75%.

**Application:** Use when a rough median estimate is needed quickly. Large samples are not required for meaningful uncertainty reduction.

---

## Fermi Decomposition

Break an unmeasurable quantity into component sub-questions, each estimable independently.

**Example:** "How many piano tuners are in Chicago?" → population → households → % with pianos → tuning frequency → time per tuning → tuners required.

**Effect:** Reveals that you know more about the "impossible" quantity than initial framing suggested. Errors in components tend to cancel out.

---

## Monte Carlo Simulation

Use when multiple uncertain variables compound into an output:

1. Specify a probability range (distribution) for each uncertain variable.
2. Generate thousands of scenarios; sample randomly from each variable's range per scenario.
3. Calculate the outcome for each scenario.
4. Output a probability distribution — including probability of loss.

**Use instead of** single point-value estimates in business cases with multiple interdependent uncertain inputs.

---

## Information Value Filter

In a typical business case, only 1–4 variables justify the cost of measurement. Apply this before measuring anything.

**High measurement value requires both:**
1. High uncertainty — wide range of possible values
2. High cost of being wrong — significant consequences if actual value diverges from expected; a breakeven threshold exists

**Iterate until:** cost of further measurement exceeds expected benefit of the uncertainty reduction it will produce.

**Risk Paradox:** Organisations measure what they already understand well (costs) while ignoring the most uncertain variables (benefits), because benefits appear "intangible." This is the reverse of where measurement effort should go.
