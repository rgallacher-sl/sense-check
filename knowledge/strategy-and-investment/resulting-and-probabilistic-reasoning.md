---
name: resulting-and-probabilistic-reasoning
description: Why outcome quality is a misleading signal of decision quality — resulting, motivated reasoning, and luck/skill sorting. Load when evaluating a past decision, running a retrospective, reviewing team or individual performance, or diagnosing why a group is drawing wrong lessons from experience.
tags: [decision-making, cognitive-bias, strategy, retrospectives, probabilistic-thinking, annie-duke]
last_verified: 2026-06-08
source: Annie Duke, Thinking in Bets
---

# Resulting and Probabilistic Reasoning

Decision quality and outcome quality are not the same thing. Treating them as equivalent — "resulting" — is one of the most common and costly errors in strategic reasoning.

---

## Resulting

**Resulting** = equating the quality of a decision with the quality of its outcome.

Outcomes are noisy signals. In any environment with uncertainty, a good decision can produce a bad outcome and a bad decision can produce a good outcome — repeatedly, without correction.

**Named example:** Pete Carroll's 2015 Super Bowl pass call. The interception rate in that down-and-distance situation was ~2%. The decision was statistically sound on clock management and probability. It was labelled "the worst call in history" because of the outcome, not the decision logic.

**Organisational pattern:** Strategy abandoned after one bad quarter. Executive fired after a decision that was justified by the data available at the time, but whose outcome was unlucky. In both cases, the lesson drawn is wrong — and the organisation updates in the wrong direction.

**Diagnostic question for retrospectives:** "Was this a predictable result of the decision, or mainly caused by luck / unforeseeable circumstances?" If the honest answer is the latter, changing the decision process fixes nothing.

---

## Life as Poker, Not Chess (Information Gap Model)

Chess has perfect information — every piece is visible and outcomes correlate tightly with skill. Poker (and strategic leadership) has hidden information and a non-zero luck variable that cannot be removed, only managed.

**Implication:** Treating a poker-like environment as chess — assuming total control, taking full credit for wins, assigning full blame for losses — is the root of resulting. The "chess player's delusion" is over-crediting skill and under-crediting variance.

**John von Neumann's framing:** Real life consists of "bluffing, of little tactics of deception" rather than pure computation. Game theory originated from recognising that hidden information changes the structure of optimal strategy.

**Diagnostic:** Before attributing an outcome to a decision, ask — was this an environment with hidden variables and luck? If yes, you're playing poker, not chess.

---

## Belief Formation and Motivated Reasoning

Default belief formation is optimised for efficiency, not accuracy:

| Ideal (vetting) | Reality (default) |
|-----------------|------------------|
| Hear something | Hear something |
| Vet and analyse it | Believe it to be true |
| Form a belief | Vet it later only if time permits |

**Motivated reasoning:** New information is not used to update beliefs — it is interpreted to confirm existing beliefs. The mind finds reasons the new data doesn't apply.

**The intelligence trap:** Higher cognitive ability does not reduce motivated reasoning. It increases it. Smarter people are better at constructing complex narratives that rationalise data to fit pre-existing worldviews. This is counter-intuitive and load-bearing: assuming analytical rigour protects against bias is itself a bias.

**Blind-spot bias:** People are better at recognising motivated reasoning in others than in themselves. Applies symmetrically — including to the person making this observation.

**Named case study — "They Saw a Game" (1951):** Researchers showed footage of a violent Dartmouth-Princeton football game to students from each school and asked them to count infractions. Princeton students saw twice as many Dartmouth penalties as Princeton penalties. Dartmouth students saw them as roughly equal. Same footage; different pre-existing allegiances produce different perceptions. Motivated reasoning operates on perception, not just on analysis.

---

## The "Wanna Bet?" Heuristic

The question "Wanna bet?" functions as a forcing mechanism that shifts belief from default (Step 2: auto-accept) to vetting (Step 3: examine).

It forces an inventory of:
- What information is this belief based on?
- What are the plausible alternatives?
- How confident am I, and why?

**In practice:** Stating a belief as a probability ("I'm 70% sure this will work") is a version of the same mechanism. It:
1. Signals you've considered information quality — increases credibility.
2. Opens a gap for others to contribute hidden information without the social friction of "correcting" you.
3. Prevents binary right/wrong attribution — an unlikely outcome isn't a wrong prediction, it's an update.

Useful as a facilitation prompt in strategy sessions or investment reviews: "If you had to bet on it, what odds would you give?"

**Confidence scaling in practice:** Stating beliefs as percentages rather than binaries ("I'm 60% sure Citizen Kane won Best Picture" vs. "It won") allows belief updating without social cost. When the answer turns out to be wrong (*How Green Was My Valley* won), you adjust 10% of a belief, not 100%. This lowers the ego cost of being wrong and makes teams more likely to update when evidence arrives.

---

## Luck vs. Skill Sorting in the Learning Loop

Experience without proper sorting does not produce expertise. The feedback cycle requires an active step:

**Belief → Bet → Outcome → Sort (luck vs. skill) → Updated Belief**

Without the sorting step, the loop closes incorrectly — people update beliefs based on outcome alone, embedding resulting into their mental models.

**Common failure modes:**
- Ignoring years of losing feedback because of a strong prior belief (Nick the Greek: believed the worst poker hand was best because of "surprise value").
- Misattributing the cause of success (SnackWell's phenomenon: low-fat diet improved one metric; users attributed weight gain to the rule failing rather than to a different variable — carbs replacing fat).

**Sorting test:** For any outcome, ask: "If we ran this decision 100 times, what range of outcomes would we expect?" If the actual outcome falls within the expected range, it's within the noise — don't update the process. If it's outside the expected range consistently, update.

---

## Relationship to Decision Audit Protocol

This file addresses *why* outcome-based reasoning fails and *how to recognise it*. For a structured process to audit a decision before committing resources, see [decision-audit-protocol.md](decision-audit-protocol.md).

For quantifying uncertainty and building probability estimates, see [measurement-under-uncertainty.md](measurement-under-uncertainty.md).
