---
name: logic-tree-disaggregation
description: Logic trees and the Cleaving Frame for analytical disaggregation — load when breaking a complex problem into testable parts, choosing how to split a problem, or diagnosing why analysis is missing the root cause
tags: [logic-tree, MECE, disaggregation, cleaving, problem-solving, analysis]
source: Bulletproof Problem Solving — Conn & McLean (2019)
last_verified: 2026-06-05
---

# Logic Trees and Disaggregation Techniques

Tools for breaking a jumbled problem into transparent, testable component parts. Without cleaving, analysis stays surface-level and non-actionable.

---

## Logic Trees

**What they are:** Visual representation of a problem's structure, branching into component variables joined mathematically.

**MECE requirement:** Every branch must be mutually exclusive and collectively exhaustive — no overlaps, no gaps.

**Two tree types:**
- **Mathematical / supply-demand tree:** Problem = Supply − Demand, each side cleaved into its component variables.
- **Hypothesis tree:** Problem disaggregated by testable yes/no propositions rather than math.

**Example (Sydney Airport):**
`Capacity adequacy = Supply (runways × capacity per runway × utilization) − Demand`

Cleaving Supply into three factors revealed that runway utilization (operating hours × planes per hour × people per plane) was the only actively manageable lever. Led to slot pricing policy favoring larger planes — no capital expenditure required.

**Failure modes:**
- Overlapping branches — same variable counted twice, inflates the contribution
- Gaps in coverage — a driver exists that no branch captures
- Wrong split point — disaggregating at a level that doesn't reveal root cause

---

## The Cleaving Frame

**What it is:** An advanced disaggregation technique that splits a problem along the dimension with the highest variance — revealing root causes hidden by aggregate data.

**When to use:** When a standard logic tree shows no clear path to action, or when aggregate data masks a structural difference across sub-groups.

**When not to use:** When a simple mathematical split already provides transparency.

**How it works:** Split the problem along lines of incidence vs. severity, or by geography, segment, or time period. Choose the cleaving point based on where variance is highest — not based on what data is available.

**Case study — Sydney Asthma:**
Western Sydney asthma incidence was only 10% higher than Northern Sydney. Standard aggregate analysis underplayed the issue. Cleaving by hospitalization rate revealed a 54–65% gap. Cleaving by geography then revealed PM 2.5 particulate levels 50% higher and tree cover 50% lower in the West. Root cause: air quality, not incidence rate. Solution: increase tree cover — a "natural solution" invisible without the cleaving.

**Failure mode:** Choosing the cleaving point based on available data rather than relevant data. The correct split may require new data collection.

---

## Heuristics and Back-of-Envelope Calculations

**What they are:** Analytical shortcuts and simplified ratios used to test scale before committing to detailed analysis.

**When to use:** Early in analysis (Step 5) to prioritize which variables warrant deep-dive work.

**When not to use:** For final high-stakes investment decisions requiring precision.

**How it works:** Use first-principles estimates to verify whether a variable is even worth analyzing in depth.

**Example:** Estimate the throughput impact of a 20% utilization increase on passengers per year before running a full simulation. If the estimate shows the impact is negligible, the variable drops from the priority list.

**Failure mode:** Over-reliance on shortcuts in highly sensitive or non-linear systems where small input changes produce large outcome swings.

---

## Incomplete Data Sets — The Counterfactual Failure

Analyzing only failed cases (or only successful ones) produces a distorted picture of the actual risk relationship.

**Case study — Space Shuttle Challenger (1986):**
Engineers analyzing O-ring failure linked it to launch temperature but used only data from unsuccessful launches. By excluding successful launches — the counterfactual — they obscured the temperature-failure relationship. NASA estimated failure risk at 1 in 100,000. Feynman argued 1 in 100. Bayesian analysis later showed that at 21°F (the launch temperature), failure was near-certain.

**Rule:** Always include the full data set — successful and unsuccessful cases. A missing counterfactual is not a data gap, it is a design flaw in the analysis.

---

## Prioritization After Disaggregation

Once the logic tree is built, prune it to the "crucial few" variables before beginning analysis.

**How to prioritize:**
1. Rank branches by their potential impact on the governing equation — largest impact first.
2. Assess which branches are actively controllable vs. fixed constraints.
3. Assign analytical effort only to high-impact, controllable variables.

**Failure mode:** Attempting to analyze every branch equally — "boiling the ocean." The goal of disaggregation is not comprehensive analysis; it is focused analysis on the variables that move the needle.
