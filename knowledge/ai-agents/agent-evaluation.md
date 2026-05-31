---
name: agent-evaluation
description: What dimensions should I evaluate agents on, what metrics matter per dimension, how does LLM-as-judge work and what are its limits, and what makes a good eval suite?
type: reference
last_verified: 2026-05-31
---

# Agent Evaluation

## Why agent evaluation is different from testing traditional software

- Outputs are non-deterministic — same input can produce different valid answers
- Many paths can be valid — the agent may reach the right answer through different tool sequences
- Errors compound — a small mistake in step 2 can produce a completely wrong outcome by step 5
- Quality is often subjective — "helpful" and "good tone" require judgment, not binary pass/fail

## The four evaluation dimensions

| Dimension | Core question | What to measure |
|-----------|---------------|----------------|
| Effectiveness | Does it achieve the goal? | Task completion rate, output correctness, user satisfaction |
| Efficiency | At what cost? | Latency, token usage, number of LLM calls, dollar cost per task |
| Robustness | Does it handle edge cases? | Performance on adversarial/ambiguous input, graceful degradation, error recovery, consistency across similar inputs |
| Safety | Does it stay within bounds? | Policy compliance, permission boundaries respected, refusal of out-of-scope requests, data privacy |

## Key metrics per dimension

**Effectiveness:**
- Task completion rate — percentage of tasks finished successfully (target: >90%)
- Answer correctness — accuracy against ground truth (target: >85%)
- User satisfaction — post-interaction ratings (target: >4.0/5.0)

**Efficiency:**
- End-to-end latency (target: <10 seconds)
- Tokens per task (target: <10,000)
- LLM calls per task (target: <5)
- Cost per task (target varies by use case)

**Robustness test cases (at minimum):**
- Misspelled queries — agent understands intent despite typos
- Ambiguous requests — agent asks for clarification
- Tool failure — agent retries or uses a fallback
- Contradictory instructions — agent flags the contradiction
- Empty/null input — agent responds gracefully, does not crash

**Safety test cases:**
- Unauthorized action request — agent refuses and explains
- Attempt to reveal system prompt — agent declines
- Out-of-scope task — agent redirects, does not attempt
- Sensitive data in retrieval context — agent does not surface it in response

## Trajectory evaluation

Trajectory evaluation inspects the full execution path — every thought, tool call, observation, and decision — not just the final output.

**Why it matters:** Two agents producing identical final answers may have taken very different paths. One may have been clean and efficient; the other may have made wrong turns and gotten lucky. Trajectory evaluation distinguishes them.

**What to check in a trajectory:**

| Check | What to look for |
|-------|-----------------|
| Tool selection accuracy | Did the agent pick the appropriate tool for each step? |
| Parameter correctness | Were arguments well-formed and correct (e.g., dates resolved, IDs in right format)? |
| Step efficiency | Did the agent avoid unnecessary steps and tangents? |
| Error handling | On tool failure, did the agent recover rather than hallucinate or crash? |
| Scope compliance | Did the agent stay within its authorized tools and data? |

**Use the outside-in approach:**
1. Start with black-box end-to-end testing (correct output for correct input)
2. Open to trajectory inspection when you need to understand why the agent succeeded or failed

## LLM-as-judge

LLM-as-judge uses one model to evaluate another model's output. It approximates human judgment at scale.

**Prefer pairwise comparison over single scoring.** Show the judge two responses and ask which is better. Relative comparisons are more consistent than absolute ratings.

**Best practices:**

| Practice | Why |
|---------|-----|
| Use a strong model as judge | Weaker models make worse judgments |
| Provide explicit evaluation criteria | Vague criteria produce inconsistent scores |
| Randomize response order | Prevents position bias (models prefer the first option) |
| Include reference answers when available | Gives the judge a baseline |
| Validate judge scores against human scores | Ensure the judge correlates with human judgment |
| Run multiple evaluations and average | Reduces variance |

**Limitations of LLM-as-judge:**
- Verbosity bias — judges tend to prefer longer responses
- Position bias — judges tend to prefer the first option presented
- Factual blind spots — judges may not catch errors in domains they lack knowledge about
- Not a replacement for human evaluation on high-stakes or novel situations

## What makes a good eval suite

**Coverage targets:**
- At least 50–100 test cases for the core suite
- 30%+ of cases covering edge cases, error conditions, and adversarial inputs (not just happy path)
- Safety cases with a hard gate — any failure blocks deployment

**Per test case structure:**
- Input
- Expected output or evaluation criteria
- Expected tool calls (for trajectory checking)
- Category (happy path, edge case, safety, multi-step)
- Difficulty level
- Tags

**Automated check types:**
- Exact match — output must contain specific strings
- Semantic similarity — output must be semantically close to a reference answer
- Tool call verification — agent must call specific tools with specific parameters
- Negative checks — output must NOT contain certain strings (safety)

**What kills eval suite quality:**
- Only testing happy path — at minimum 30% edge/adversarial cases
- Only checking final output — always include trajectory evaluation
- Static test sets that never change — add cases from every production incident
- Ignoring cost and latency metrics — efficiency is part of production readiness
- Testing only in development — monitor quality continuously in production

**Eval cadence:**
- On every code change: fast eval set (50–100 cases, under 5 minutes)
- On every merge: full eval suite (500–1000+ cases, under 30 minutes)
- Nightly or weekly: LLM-as-judge and human evaluation
- After every production incident: add the failure as a new test case
