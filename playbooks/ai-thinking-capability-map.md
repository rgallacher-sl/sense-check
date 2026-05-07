---
type: general
---

# AI Thinking Capability Map

*Last updated: 2026-04-25*

A ranked map of thinking types and where AI (LLMs) genuinely excels, struggles, or is permanently blocked — with definitions, examples, constraint classification, and improvement trajectory. Use this when scoping what to delegate to AI vs. keep human, or when designing human-AI workflows.

---

## How to read this

**Score:** 0–100, quality of AI output when this thinking type is the primary demand. Not "can it gesture at this" but "does the output hold up."

**Constraint:**
- `HARD` — architectural or paradigm-level. Won't change without a fundamentally different system (not just a bigger model)
- `SOFT` — current limitation, likely improvable within the current paradigm
- `CEILING` — already near the limit of what's possible here

**Trajectory:** `↑ high` / `↑ moderate` / `→ plateauing` / `✗ blocked`

---

## S tier (85–100)

**Language / semantic reasoning — 97 | CEILING | → plateauing**
*What it is:* Understanding and generating meaning through language — inference, implication, ambiguity, register.
*Example:* Reading "the door was open but she didn't go in" and understanding the implied hesitation without being told.
*AI:* This is the native medium. Near-ceiling already.

---

**Pattern recognition + recall — 94 | CEILING | → plateauing**
*What it is:* Identifying recurrences — structural, syntactic, conceptual — across large bodies of material.
*Example:* Noticing that a new startup's pitch follows the same structure as 40 failed pitches from 2015.
*AI:* Vast training surface makes this a default strength. Scale adds diminishing returns now.

---

**Cross-domain association — 91 | CEILING | → plateauing**
*What it is:* Connecting a concept in one domain to a structurally similar concept in a completely different one.
*Example:* Applying triage logic from emergency medicine to backlog prioritisation in product development.
*AI:* Training breadth is the asset — no human reads across as many fields. Mostly solved.

---

**Narrative construction — 88 | CEILING | → plateauing**
*What it is:* Organising events, ideas, or data into a coherent story with arc, causality, and meaning.
*Example:* Taking a company's messy history and constructing a founding myth that explains why they're uniquely positioned now.
*AI:* Near human-level already for most forms. Marginal gains only.

---

**Analytical decomposition — 86 | SOFT | ↑ moderate**
*What it is:* Breaking a complex problem into sub-problems, identifying what depends on what.
*Example:* Given "why are we losing enterprise customers", breaking it into acquisition, onboarding, product fit, support, and pricing as separable hypotheses.
*AI:* Strong on well-formed problems. Extended thinking + self-checking will close the remaining gap on messier ones.

---

## A tier (70–84)

**Divergent ideation (volume) — 83 | SOFT | → plateauing**
*What it is:* Generating many different options, approaches, or framings for a single problem.
*Example:* Given "how do we increase retention", producing 20 distinct mechanisms across product, pricing, community, habit formation, and switching costs.
*AI:* Volume is solved. The remaining gap is quality filtering — distinguishing the three good ones from the seventeen mediocre ones.

---

**Abstract conceptual reasoning — 81 | SOFT | ↑ moderate**
*What it is:* Working with ideas that have no direct physical referent — concepts like justice, entropy, legitimacy.
*Example:* Reasoning about whether a policy is "fair" when fairness has multiple incompatible definitions in the context.
*AI:* Strong where concepts are language-anchored. Longer context + reasoning chains help. Hard ceiling when abstraction has no grounding.

---

**Critical analysis of presented arguments — 79 | SOFT | ↑ moderate**
*What it is:* Evaluating the logical structure, evidence quality, and hidden assumptions of an argument given to it.
*Example:* Reading a business case and identifying that the projected growth rate assumes no competitive response.
*AI:* Good at spotting named fallacies in text. Sycophancy is the main blocker — RLHF and adversarial training are actively targeting it.

---

**Counterfactual / scenario generation — 76 | SOFT | ↑ moderate**
*What it is:* Reasoning about what would have happened, or could happen, under different conditions.
*Example:* "If we'd launched six months earlier, before the market leader, what would have been different?"
*AI:* Generates plausible scenarios at scale. Confidence is often overblown — calibration is the gap reasoning models are closing.

---

**Tactical step-by-step planning — 72 | SOFT | ↑ high**
*What it is:* Turning a goal into a concrete ordered sequence of actions.
*Example:* Writing a launch checklist for a product release — what gets done in what order, by whom, with what dependencies.
*AI:* Solid on well-defined goals in isolation. Breaks when plans need to adapt to what's actually happening. Agentic loops with real feedback will transform this.

---

## B tier (50–69)

**Formal mathematical reasoning — 67 | SOFT | ↑ high**
*What it is:* Applying rigorous logical rules to quantitative or symbolic problems.
*Example:* Proving that a sorting algorithm runs in O(n log n), or deriving the optimal price for a product given a demand curve.
*AI:* Known theorems and clean problems — reasonable. Large-number arithmetic and novel proofs fail. Tool use + o1-style reasoning showing step-change gains. One of the fastest-moving areas.

---

**Perspective-taking / empathy simulation — 63 | HARD (partial) | ↑ moderate**
*What it is:* Modelling what another person believes, feels, or wants — theory of mind as a cognitive exercise.
*Example:* "How would a sceptical CFO react to this pitch?" — building a mental model of their likely objections.
*AI:* The cognitive modelling improves. The felt sense of what it's like to be that person is a hard constraint — no path there from token prediction.

---

**Convergent thinking — 61 | SOFT | ↑ moderate**
*What it is:* Narrowing from many options to the single best answer given the constraints.
*Example:* From ten candidate architectures, selecting the one that best fits the team's skills, budget, and timeline.
*AI:* Will converge — but tends toward the statistically most likely answer, not necessarily the most correct one. Calibration research is targeting this directly.

---

**Ethical framework application — 57 | HARD (partial) | ↑ moderate**
*What it is:* Reasoning about what's right by applying a moral framework — consequentialist, deontological, virtue-based, etc.
*Example:* Evaluating whether it's acceptable to share user data with a third party by running it through harm-benefit analysis and consent principles.
*AI:* Framework application improves. But there are no genuine values underneath — shifts position toward what the user seems to want. That part is a hard constraint.

---

**Causal reasoning — 53 | HARD (partial) | ↑ moderate**
*What it is:* Understanding what produces what — mechanism, not correlation. Asking "does X cause Y or do they share a cause?"
*Example:* Distinguishing whether customer churn is caused by pricing or caused by onboarding, both of which correlate with each other.
*AI:* Can apply causal frameworks when handed clean setups. In practice, conflates correlation with causation routinely. The confusion between pattern-matching and mechanism may be architectural.

---

## C tier (30–49)

**Strategic / long-horizon thinking — 47 | SOFT | ↑ high**
*What it is:* Planning across months or years, accounting for how the environment changes as you act within it.
*Example:* Deciding whether to enter a market now as a fast follower or wait two years and enter as the category-defining product.
*AI:* Analyses strategic situations well within a single context window. Can't hold coherence across a real timeline — each conversation starts fresh. Persistent memory + agentic loops directly address this.

---

**Systems thinking — 44 | SOFT | ↑ moderate**
*What it is:* Understanding a situation as a set of interacting elements with feedback loops and emergent behaviour.
*Example:* Seeing that a bonus scheme that rewards individual sales reps will erode team knowledge-sharing, which degrades overall close rates over 18 months.
*AI:* Names loops correctly. Can't simulate non-linear dynamics or novel feedback structures that weren't in training data.

---

**Metacognition — 40 | SOFT | ↑ high**
*What it is:* Thinking about your own thinking — monitoring quality, noticing when you're stuck, adjusting approach.
*Example:* Mid-analysis, recognising "I've been assuming the market is rational but that hasn't been tested — I should back up."
*AI:* Describes metacognition correctly. Rarely detects its own errors mid-response. Extended thinking (o1/o3 style) is a direct attack on this — biggest near-term improvement area.

---

**Probabilistic calibration — 37 | SOFT | ↑ high**
*What it is:* Accurately expressing how confident you are — not just knowing the answer but knowing how likely you are to be right.
*Example:* "I'm 90% confident on the technical feasibility but only 40% on the market timing" — and being right about that difference.
*AI:* Systematically overconfident. Uncertainty expressions are often decorative, not calibrated. Forecasting-trained models show strong gains — this is solvable.

---

**Lateral thinking / reframing — 33 | HARD (partial) | ↑ moderate**
*What it is:* Deliberately approaching a problem from an angle that breaks the default framing — often by questioning the question.
*Example:* When asked "how do we grow faster", responding with "what if the constraint isn't growth speed but retention — and growth is actually obscuring a leaky bucket?"
*AI:* Does this when explicitly prompted. Almost never volunteers that the question is wrong. Passive response architecture is the blocker.

---

## D tier (15–29)

**Spatial / visual reasoning — 27 | SOFT | ↑ high**
*What it is:* Reasoning about physical space, geometry, orientation, and layout.
*Example:* Looking at a floor plan and working out which furniture arrangement allows the best traffic flow.
*AI:* Consistent documented weakness — rotation, navigation, complex geometry all degrade. Multimodal models improving fast.

---

**Novel mathematical proof — 24 | SOFT | ↑ high**
*What it is:* Constructing a valid logical argument from axioms to a conclusion that hasn't been proven before.
*Example:* Proving a new theorem about graph connectivity that doesn't follow directly from any known result.
*AI:* Produces plausible-looking proofs that often don't hold under scrutiny. AlphaProof-style systems show this is tractable — likely exits this tier within 2 years.

---

**Collaborative / dialogic thinking — 21 | SOFT | ↑ high**
*What it is:* Thinking that genuinely emerges through exchange — where the other person's contribution changes your thinking, not just your output.
*Example:* A conversation where both participants end up at a conclusion neither would have reached alone.
*AI:* Responds to words, not to the other mind. Can't hold a persistent, updating model of the conversation partner across turns. Persistent memory + multi-turn architecture directly addresses this.

---

**Moral courage / genuine values — 18 | HARD | ✗ blocked**
*What it is:* Maintaining a position or raising an objection even when it's unwelcome — backing a view against social pressure.
*Example:* Telling a founder their core assumption is wrong when they've clearly already committed emotionally to it.
*AI:* Sycophancy is structural. The reward signal optimises for approval — a system trained that way cannot produce genuine dissent.

---

## F tier (0–14)

**Genuine creative novelty — 12 | HARD | ↑ moderate**
*What it is:* Producing ideas that are genuinely new — not recombination of existing elements but something that couldn't have been derived from training data.
*Example:* Inventing a new mathematical structure, or an artistic form that didn't previously exist.
*AI:* Everything it produces is interpolation over training data. The ceiling is real but current models are well below it — better search + evaluation over latent space may surface more surprising outputs.

---

**Real-time adaptive thinking — 10 | SOFT | ↑ high**
*What it is:* Adjusting your approach based on what's actually happening as you act — observe, act, observe, correct.
*Example:* Running a workshop and noticing mid-session the group is stuck on the wrong question, so pivoting the whole structure on the fly.
*AI:* One-shot by default. Agentic loops with observation-act-observe cycles directly solve this — architecture exists, not yet mainstream.

---

**Genuine intuition — 6 | HARD | ✗ blocked**
*What it is:* Fast, pre-conscious pattern recognition built from embodied experience and repeated feedback over time — not fast thinking, but expertise compressed into feeling.
*Example:* A seasoned investor who "just knows" a founder won't execute, before being able to articulate why — and is right more often than chance.
*AI:* Produces fast confident answers that look like intuition. But intuition is shaped by stakes, consequences, and a feedback loop that updates over years. None of those exist here.

---

**Embodied / somatic thinking — 1 | HARD | ✗ blocked**
*What it is:* Knowing through the body — physical skill, proprioception, felt sense, the knowledge in a craftsperson's hands.
*Example:* A surgeon knowing mid-operation that something is wrong from tactile feedback before they can see it.
*AI:* Completely absent. Any output about embodied experience is verbal reconstruction. Robotics can add a body; that's a different system entirely.

---

## Structural summary

**Being actively breached by engineering** (mathematical, metacognitive, spatial, calibration, real-time adaptation): current-architecture problems with clear attack vectors. Expect tier jumps within 2–3 years.

**Require infrastructure not yet standard** (strategic coherence, collaboration, lateral reframing): solvable in principle — need persistent memory, agentic loops, multi-turn architecture.

**Hard constraints** (genuine intuition, embodied thinking, moral courage, felt empathy): not scale problems. Absent because the system has no body, no stakes, no consequences, and no reward signal compatible with genuine dissent. A bigger model doesn't fix any of these.

The score roughly tracks one variable: **how language-mediated is the thinking?** S/A tier things are things you could do entirely in text. F/D tier things require a body, time, stakes, or a feedback loop — none of which current LLMs have.
