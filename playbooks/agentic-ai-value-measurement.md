---
name: agentic-ai-value-measurement
description: How to measure the business value of agentic AI systems — covering the jagged frontier precondition, Hubbard-based decomposition of intangible value claims, human time displacement accounting, the productivity paradox, asymmetric skill-level effects, and leading vs. lagging indicators. Companion to agentic-transformation.md which covers technical evaluation (Phases 9, 10, 12).
type: playbook
---

# Agentic AI Value Measurement

A playbook for answering the question: "Is this agent actually delivering value?" — as distinct from "Is the agent functioning correctly?" Those are different questions and require different measurement approaches.

**Scope:** Business value measurement only. For technical evaluation — eval suite design, CLEAR framework, escalation rate as a quality signal, trust calibration, LLM-as-judge — see [agentic-transformation.md](agentic-transformation.md) Phases 9, 10, and 12.

---

## The precondition: map the frontier before measuring aggregate value

The "Navigating the Jagged Technological Frontier" study (Dell'Acqua et al., 2023 — BCG/Harvard Business School, controlled field trial) found that AI-assisted workers completed eligible tasks 25% faster with 40% higher quality — but *underperformed* unassisted workers on tasks outside the model's capability boundary. They became overconfident and made worse decisions.

Aggregate ROI figures mislead until you know which tasks fall on which side of the frontier. The right measurement approach depends on which side you're on:

| Task position | What to measure |
| --- | --- |
| Inside the frontier (agent-capable) | Productivity uplift, quality improvement, cost reduction |
| Outside the frontier (agent-unreliable) | Error rate, harm cost, human override rate |

Measuring the average across both produces a number that understates value in some places and masks harm in others. Categorise the task portfolio before aggregating any results.

---

## Why "intangible" value is usually a definition problem

The three reasons business factors get labelled unmeasurable (Hubbard, *How to Measure Anything*, 2007):

- Belief that measurement requires certainty — it does not; a reduced range is sufficient
- The thing being measured is poorly defined
- Ignorance of empirical methods

**Clarification chain:** If it matters → it is detectable. If detectable → it can be detected as a range. If detectable as a range → it can be measured.

Applied to common agentic AI value claims:

| "Intangible" claim | What it actually means | How to measure |
| --- | --- | --- |
| "Frees up human time" | Hours shifted from task X to task Y | Time-tracking delta; self-report with calibration |
| "Improves decision quality" | Decisions previously skipped or slow now happen | Decision volume × outcome quality before/after |
| "Reduces cognitive load" | Humans make fewer errors on adjacent tasks | Error rate on *adjacent* tasks, not the agent's tasks |
| "Enables new capabilities" | Work that didn't exist before now gets done | Count new task types initiated since deployment |
| "Reduces knowledge concentration risk" | Work continues when the expert is unavailable | Process continuity events before/after |

**Information Value Filter:** measure where uncertainty is highest *and* where being wrong is most costly — not where instrumentation is easiest. Most organisations measure costs (already understood) while avoiding measurement of benefits (uncertain). This is backwards.

---

## Value types beyond productivity and error saving

Most measurement frameworks default to productivity (throughput, cost per task) and error saving (mistake reduction, cost avoidance). These are legible but incomplete. Three further value types are commonly overlooked:

**Option value**
Deploying an AI capability creates the right to scale it, pivot it, or enter a new market without rebuilding from scratch. Real options theory (Dixit & Pindyck) treats flexibility itself as having monetary value — the delta between having the capability and not having it, at the point where you want to expand. This does not appear in any current productivity metric. It realises when the decision to scale is made, not when the agent is first deployed.

**Access/democratisation value**
AI makes expert-level capability available where it previously wasn't affordable or accessible. This is new economic activity, not efficiency gain — an SME doing legal document review with an AI isn't faster than a lawyer, they're substituting a service they weren't buying. Standard before/after metrics miss this entirely because there is no baseline: the activity didn't exist before.

**Resilience value**
An agent that encodes expert knowledge reduces key-person risk. The cost model: expected cost of the bad event (critical skill unavailable) × probability reduction × frequency. This is closer to insurance than productivity.

**Critical caveat on resilience value:** the argument only holds when the AI is acting as a capture vehicle — producing durable artifacts (documents, decision logs, structured data) that survive the AI being turned off. If the institutional knowledge lives as "the AI knows how to do this", you have traded one dependency for another, with worse properties: you don't know when the model will be deprecated, and the capability disappears without warning.

| What is captured | Durable? | Survives AI being unavailable? |
| --- | --- | --- |
| Structured outputs — documents, decision logs, data | Yes | Yes — readable without AI |
| AI-generated process knowledge written into runbooks | Yes | Yes — humans can follow it |
| Embeddings / RAG chunks in vendor-neutral formats | Mostly | Yes if you own the data |
| "The agent knows how to do this task" | No | No — capability disappears with the model |
| Fine-tunes on a deprecated model | No | No — requires porting |

**Token cost vulnerability**
The resilience and knowledge capture argument also requires that the AI remains economically viable. Long-context, multi-step agentic tasks are the most exposed to cost increases — they are the cases where token usage scales fastest. Stress-test each use case at 3× and 10× current token cost to know which cases flip from viable to uneconomic before simpler scripted automation would.

**Continuous operation value**
An agent working overnight or over the weekend costs tokens. A human doing the same costs overtime or requires a rota. This is a category shift, not a speed improvement. Two effects follow:

- Tasks that were economically unviable at human rates (low-frequency monitoring, batch processing in off-peak hours, long-running research) become viable
- Workflows bottlenecked on human availability compress to near-zero wait time — work queued Friday completes by Monday rather than waiting for someone to open their laptop

This does not appear in standard productivity metrics because it eliminates wait time between human-paced steps, not the steps themselves. Measure it by looking at end-to-end cycle time across calendar time (including weekends and overnight), not just active processing time.

---

## Human time displacement accounting

Freed hours are only captured value if they go somewhere. Track where they went:

- **Into higher-value work** — captured value; requires tracking what humans actually did with the time
- **Into the same volume of lower-stakes work** — partial capture
- **Into idle time or meeting overhead** — not captured value, even if the agent is performing correctly

You cannot determine this from agent metrics alone. Time displacement requires tracking the human side of the workflow alongside the agent side.

---

## The productivity paradox

Erik Brynjolfsson's research on general-purpose technologies identifies a consistent pattern: AI value does not appear in standard productivity statistics for years after deployment, because:

- Measurement frameworks capture what the *previous* production function looked like
- Benefits are distributed across workflows, not concentrated in one measurable place
- **Complementarity effects** — what humans do *differently because the agent exists* — are invisible to before/after task comparisons

This is particularly acute for agentic systems doing knowledge work. An agent that handles research, synthesis, or first-draft generation isn't replacing a discrete task — it's changing how humans allocate attention across a whole workflow. Standard productivity metrics (cost per task, tasks per hour) will systematically undercount this even when the deployment is working well.

**Implication:** cost-per-task metrics are reliable for narrow, well-bounded process automation. For open-ended knowledge work agents, they will understate value. Design measurement to capture the complementarity effects, not just the task-level substitution.

---

## Asymmetric skill-level effects

Brynjolfsson et al.'s research on AI assistance in customer support found a 14% throughput gain for novice agents and near-zero effect for expert agents. The implication for measurement: aggregate performance statistics obscure *who* the agent is actually helping.

- Measuring average throughput may average a large gain at the floor with a small loss (or mild harm) at the top
- If deploying across a mixed-skill team, segment measurement by skill level before reporting aggregate results
- The asymmetric effect also has implications for where to prioritise deployment: the floor, not the ceiling

---

## Leading vs. lagging indicators

Most agentic AI measurement is lagging — did it complete the task, what did it cost. These report what happened; they do not predict whether the deployment is building toward sustainable value.

**Leading indicators** — signals that predict future value before it arrives:

| Indicator | What it predicts |
| --- | --- |
| Correction rate trajectory | Is human override rate declining? If not, trust isn't building and efficiency gains won't materialise |
| Re-engagement rate | Are people acting on the agent's output, or discarding it? Passive acceptance ≠ value extracted |
| Task delegation growth | Are people voluntarily handing more work to the agent over time? Voluntary adoption is a stronger signal than mandated usage |
| Adjacent error rate | Are humans making fewer mistakes on surrounding tasks? Indicates cognitive load reduction is real |

**Lagging indicators** — what happened, useful for reporting but not for early warning:

- Cost per task
- Throughput vs. baseline
- Task completion rate

Use leading indicators to govern the deployment; use lagging indicators to report on it.

---

## Practical measurement stack

1. **Baseline before deployment** — time-on-task, error rates, and cycle times for the specific workflows the agent touches. No delta without a before.
2. **Frontier mapping** — categorise the task portfolio by whether it falls inside or outside the agent's reliable capability range before aggregating any results.
3. **Error cost model** — define what a mistake costs, then multiply by frequency. This sets the floor for reliability investment and is the metric most teams skip.
4. **Human time displacement** — track where freed hours go. Requires observing the human side of the workflow, not just the agent's outputs.
5. **Decision volume** — are more decisions getting made, or better ones? Volume is easier to measure; quality requires periodic sampling and human review.
6. **Leading indicator set** — correction rate trajectory, re-engagement rate, voluntary delegation growth.
7. **Pre-defined thresholds** — set the success bar before results are known. Post-hoc interpretation allows rationalising any outcome.

---

## What to avoid

**Vanity metrics** — tasks automated, tokens processed, prompts sent, hours of "time saved" based on self-reports. These mask a failing deployment until it is too late to pivot.

**Aggregating across the frontier** — a single ROI figure across tasks that are inside and outside the capability frontier is misleading by construction.

**Measuring only the agent's tasks** — value often shows up as improved outcomes on work the agent didn't touch (reduced cognitive load, better decisions elsewhere). Instrument the surrounding workflow, not just the agent's direct outputs.

**Skipping the baseline** — you cannot measure delta without a before. Baseline measurement before deployment is the single most commonly skipped step.

---

## Sources

| Claim | Source | Confidence |
| --- | --- | --- |
| Jagged frontier — 25% speed, 40% quality uplift; underperformance outside boundary | Dell'Acqua et al., 2023 (BCG/Harvard Business School, controlled field trial) | High |
| 14% novice uplift, near-zero expert effect | Brynjolfsson et al., AI assistance in customer support | Medium — training knowledge, research programme well-established, specific paper not verified here |
| Productivity paradox / complementarity effects | Brynjolfsson et al., general-purpose technology research programme | High |
| Hubbard methodology — clarification chain, Information Value Filter | Douglas Hubbard, *How to Measure Anything*, 2007 | High — verified via knowledge/strategy-and-investment/measurement-under-uncertainty.md |
| Vanity vs. actionable metrics; pre-defined thresholds | knowledge/strategy-and-investment/corporate-innovation-metrics.md | Verified |
| Technical evaluation dimensions (CLEAR, eval cadence, trust calibration) | [agentic-transformation.md](agentic-transformation.md) Phases 9, 10, 12 | Verified |
