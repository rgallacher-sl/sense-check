---
name: agent-production
description: What are the production readiness dimensions for agents, what are the key decision points for moving from prototype to production, and what are the common failure modes in production agents?
type: reference
last_verified: 2026-05-31
---

# Agent Production Readiness

## The prototype-to-production gap

The gap between a working demo and a reliable production system is large. Demos succeed because the presenter controls inputs and retries failures off-screen. Production users send unexpected inputs, trigger edge cases never imagined, and retry failed interactions repeatedly.

| Dimension | Prototype | Production |
|-----------|-----------|------------|
| Users | You and your team | Hundreds or thousands of real users |
| Inputs | Curated test cases | Anything anyone types, including adversarial input |
| Uptime | Restart when it breaks | 24/7 with graceful degradation |
| Latency | "A few seconds" is acceptable | Users expect consistent response times |
| Cost | Burn rate does not matter | Every token costs money at scale |
| Quality | "Usually works" is acceptable | Consistent quality required — bad responses erode trust |
| Safety | Informal testing | Systematic guardrails, monitoring, incident response |
| Debugging | Print statements | Structured logs, traces, and metrics |
| Updates | Edit and restart | CI/CD pipeline with evaluation gates |

## Production readiness dimensions

### Reliability

- [ ] Health checks and liveness probes configured
- [ ] Graceful degradation when dependencies fail (model API down, tool unavailable)
- [ ] Retry logic with exponential backoff for transient failures
- [ ] Circuit breakers for external service calls
- [ ] Timeout limits on all LLM and tool calls

### Deployment

- [ ] CI/CD pipeline with eval gates at each stage — no version ships without passing evals
- [ ] Rollback procedure tested and documented
- [ ] Canary or blue-green deployment configured
- [ ] Feature flags for new capabilities
- [ ] Prompt versioning and change tracking in version control

### Observability

- [ ] Structured logging for all agent events (LLM calls, tool calls, decisions, guardrail activations)
- [ ] Distributed tracing across multi-step interactions
- [ ] Dashboards for key metrics — completion rate, latency, cost, safety incidents
- [ ] Alerting configured for critical thresholds
- [ ] On-call rotation and incident response runbook

### Cost

- [ ] Model routing configured — use cheapest model that meets quality requirements per task type
- [ ] Caching strategy implemented (exact match, semantic, tool result, prompt prefix)
- [ ] Token budgets per session with enforcement
- [ ] Cost monitoring and alerting
- [ ] Regular cost reviews and optimization

### Safety

- [ ] Guardrails implemented and tested (see agent-safety.md)
- [ ] Safety evals passing at 100% — any failure blocks deployment
- [ ] Red team review completed
- [ ] Incident response plan for safety failures
- [ ] User feedback channel for reporting problems

## Key decision points: prototype to production

| Decision | What to decide |
|---------|---------------|
| Evaluation gate definition | What pass/fail criteria must be met before each deployment stage? |
| Rollout strategy | Canary (% traffic), blue-green (full cutover), or feature flag? |
| Safety review threshold | Which changes require human review before deployment (e.g., any prompt change)? |
| Model routing rules | Which task types use which model tier? |
| Cost cap | What is the per-session and per-day token budget? |
| Escalation triggers | Under what conditions does the agent hand off to a human? |
| Incident severity levels | What constitutes a P1 safety incident vs a quality degradation? |

## Evaluation-gated deployment pipeline

```
Code change → Fast evals pass? → Deploy to staging → Full evals pass? →
Deploy to production (canary) → Production metrics OK? → Full rollout
```

If any gate fails: fix and retry. Do not proceed to the next stage without passing.

**Safety evals have a hard gate.** Any failure blocks deployment regardless of other metrics.

**Other categories can have soft thresholds** — accept small regressions if overall quality improves.

## Common failure modes in production agents

| Failure mode | Root cause | Prevention |
|-------------|-----------|------------|
| Demo gap | Prototype tested only with curated inputs; production gets adversarial inputs | Include adversarial and edge cases in eval suite; run red teaming before launch |
| Quality drift after model update | New model version changes behavior without triggering a deployment review | Run full eval suite on every model version change; treat model updates as code changes |
| Cost blowup | High-cost edge cases (long inputs, many tool calls) not caught in development | Set hard per-session token budgets; alert on cost per interaction exceeding threshold |
| Silent failures | Agent produces a plausible-sounding but wrong answer; user accepts it without realizing | Add factual grounding checks; monitor for low-confidence signals; track user correction rate |
| Cascading tool failures | One tool returning errors causes the entire interaction to degrade without clear error message | Trace back failures to root cause; fail fast on critical dependencies; never surface tool error codes directly to users |
| Prompt regression | Prompt change that looks minor causes quality degradation on edge cases | Regression test set required; no prompt change ships without eval pass |
| Context rot in long sessions | Important early information gets buried as session grows | Implement summarization or sliding window; monitor for agent contradicting itself across a session |

## The observe-act-evolve loop

Production is not a destination — it is the start of continuous improvement.

1. **Observe** — collect metrics, logs, traces, user feedback, and production eval results
2. **Act** — identify issues and prioritize improvements from observed failures
3. **Evolve** — deploy improvements through the eval-gated CI/CD pipeline; add new test cases from every production incident

Every production incident becomes a new eval case. The eval suite grows harder to break with each iteration.

## Rollout strategies

| Strategy | How it works | Use when |
|---------|-------------|---------|
| Canary | Route 5% of traffic to new version; increase if metrics are healthy | Default for most changes |
| Blue-green | Switch all traffic from old environment to new at once | When a clean cutover is required and rollback must be instant |
| A/B testing | Compare two versions on real traffic with defined success metrics | Evaluating model changes, prompt variants, or architectural differences |
| Feature flags | Toggle capabilities at runtime without redeployment | Gradual rollout of new agent capabilities; quick disable of problematic features |

## Observability: what to log per event type

| Event | What to capture |
|-------|----------------|
| LLM call | Model, input tokens, output tokens, latency, response |
| Tool call | Tool name, arguments, result status, latency |
| Agent decision | Which path chosen and the reasoning |
| Guardrail activation | What was blocked and which rule triggered |
| Escalation | Trigger reason and user context |
| Session summary | Total cost, turn count, task completion status |
