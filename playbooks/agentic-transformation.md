---
name: agentic-transformation
description: End-to-end playbook for transforming organisational processes with agentic AI — from process selection through to production monitoring and scale
type: playbook
---

# Agentic Transformation Playbook

A practitioner playbook for transforming organisational processes using agentic AI. Covers process selection, discovery, design, engineering, evaluation, deployment, and governance.

---

## Orienting principle: the clean-sheet debate

A common take on agentic transformation is: don't document the as-is, start with a clean sheet and imagine the future. The instinct is right — anchoring to the current process structure limits ambition, and many existing workflows exist purely because humans had to be in the loop at every judgment point. If agents remove that constraint, the whole architecture can change, not just the execution speed.

The prescription is wrong. Discarding as-is documentation conflates two separate things: *using the as-is as a template* (a mistake) versus *understanding the as-is to know what you're dealing with* (necessary). Skipping current-state understanding creates three failure modes:

- **Chesterton's Fence**: processes encode institutional knowledge — compliance requirements, exception handling, edge cases learned through years of failure. Reimagining without understanding why the fence is there produces systems that walk back into solved problems.
- **Migration blindness**: even with a perfect future-state design, you still have to get from here to there. As-is understanding is required for cutover planning, data migration, training, and risk identification.
- **Agent design without operational reality**: to design effective agent interventions, you need to know where decisions are made, what triggers them, and where handoffs break. That's empirical, not assumable.

The correct reframe: document the as-is to understand constraints, not to inherit structure. Use it as a diagnostic. Think from the future state, not the current one — but with eyes open.

---

## Phase 1: Resolve the retrofit-or-reengineer decision first

Before selecting a process, decide which mode you're in. MIT Sloan / BCG's 2025 *Emerging Agentic Enterprise* research (2,102 respondents, 116 countries) identifies "retrofit versus reengineer" as one of four fundamental strategic tensions — and the one most commonly left unresolved. Organisations that don't make this decision explicitly tend to produce neither the speed of incremental improvement nor the value of genuine redesign.

**Reengineer when**: the current process shape exists because humans had to be in the loop at every judgment point. Agents can handle that judgment, so the whole structure can change.

**Retrofit when**: the process is already well-designed and the agent is accelerating or augmenting sound logic, not replacing it.

66% of extensive agentic AI adopters in the MIT Sloan research expect significant operating model changes, versus 42% of organisations still at the experimental stage. The gap is the retrofit trap: experimentation without reengineer intent produces incremental results.

---

## Phase 2: Select the right process

> Companion: [automation-vs-ai-opportunity.md](automation-vs-ai-opportunity.md) — for each candidate task, use this to decide whether it calls for rules-based automation, an LLM classifier, or a genuine agent before committing to the full transformation track.

Use a two-axis framework to shortlist candidates: **volume against variability**. High-volume, low-variability processes have the clearest ROI and lowest risk. arXiv 2512.08769 found empirically that agents handling multiple responsibilities across high-variability tasks show measurably more non-deterministic failures — which is why single-responsibility design is their lead architectural recommendation.

Apply four disqualifiers before proceeding:

- **Bad data**: inconsistent, incomplete, or inaccessible data is inherited and amplified by the agent — fix it upstream or deprioritise the candidate
- **No measurable outcome**: if success can't be defined, it can't be evaluated
- **Unclear ownership**: each agent needs a designated business owner and technical owner before build, not after
- **High-stakes irreversibility**: errors that can't be caught and corrected quickly belong later, once trust is established

The MIT Sloan research found 80% of implementation effort is consumed by "unglamorous tasks: data engineering, stakeholder alignment, governance, and workflow integration." Process selection is where you eliminate candidates that will hit those walls early.

---

## Phase 3: Discover operational reality, not the SOP

> Companion: [automation-candidate-discovery.md](automation-candidate-discovery.md) — 20 dimensions with specific discovery questions covering volume, judgment, handoff points, shadow processes, reversibility, and stakeholder readiness. Run this alongside the guidance below.

The standard operating procedure is the official version of how a process works — often written for compliance, frequently outdated, and almost always idealised. What you need is how work actually happens: the workarounds, the shadow processes, the informal handoffs, the steps people skip because they know a shortcut. These are what an agent will encounter in production.

arXiv 2602.10122 identifies "domain disconnect — insufficient integration of tacit business knowledge into agent design" as one of seven critical organisational failure modes blocking scale. Separately, it identifies "wrong bottleneck — overestimating engineering as the constraint while overlooking workflow design." Both trace to under-investment in this phase.

**What to surface**:

- How the process actually works, not how the SOP says it does
- Frequency, duration, and variability — determines whether ROI exists and what latency tolerance is
- Handoff points — where information or responsibility moves between people or systems; these are the seams where agents intervene, and they're often invisible because they're habitual
- Decisions and judgment calls — what triggers them, what information is in play, how confident practitioners are, what they do when uncertain
- Failure modes and recovery — what goes wrong and how people fix it; the agent will encounter these
- Trust calibration — how people currently verify outputs; what would make them comfortable not verifying; this is empirical, not assumable

**When to observe vs interview**:

Interviews work for the shape of the process — structure, sequencing, the typical case. Observation becomes necessary when:

- Work is highly habitual — people have automated it to the point they can't accurately report what they do
- Judgment is embedded in context — the decision depends on cues that are hard to verbalise, and practitioners don't realise they're using them
- Variation matters — interviews surface the typical case; observation surfaces edge cases people don't think to mention
- The process spans multiple people — interviews with individuals miss what happens at handoff points

The subject of research also expands. Traditional user research focuses on the end user. Agentic transformation puts the whole value chain in scope — everyone who processes, approves, or passes on work, not just the person at the start or end of a journey.

The research does double duty: it produces inputs for design AND inputs for scope — which parts are feasible, which are too high-stakes, which are too variable to automate reliably.

---

## Phase 4: Design the future state from outcomes, not current structure

Start from what the process should achieve, not what it currently does. Use the as-is findings to understand constraints and failure modes — not as a template.

For each step in the future-state process, explicitly allocate responsibility across four modes:

| Mode | When to use |
|------|------------|
| Agent acts autonomously | Low stakes, high confidence, errors are reversible and catchable |
| Agent recommends, human decides | Higher stakes, or insufficient trust evidence yet |
| Human acts, agent monitors | Human does the work, agent flags anomalies or quality issues |
| Human only | Too high-stakes, too relationship-dependent, or outside current agent capability |

Design the escalation paths at this stage, not during build. What triggers handoff to a human? What does graceful failure look like? These are design decisions with governance implications, not engineering details.

The problem statement also needs to hold space for genuine uncertainty about what agents can do. Agent capability is partly unknown until you prototype — scope may need to stay loose longer than is comfortable.

MIT Sloan's research operationalises the boundary as risk-based decision rights: human-in-the-loop for high-risk actions, human-out-of-the-loop for low-risk. Only 6% of companies fully trust AI agents to autonomously handle core business processes (HBR Analytic Services, 603 leaders surveyed, July 2025). Design for that reality — build oversight mechanisms that allow trust to be earned incrementally.

**Design the boundary to be adjustable.** The human-agent allocation will shift over time as trust is established. If it's hardcoded, you're either permanently over-supervised or permanently under-supervised.

---

## Phase 5: Ideate and prototype differently

**Ideation**: standard provocations (SCAMPER, Crazy Eights) generate solutions to human experience problems. For agentic design, you also need to allocate work between humans and agents — a different class of design decision. Add these questions explicitly to ideation:

- What does the agent do autonomously?
- What does the human do?
- What triggers escalation?
- What does graceful failure look like and who handles it?

**Prototyping**: agentic prototypes are probabilistic, not deterministic — the same input can produce different outputs. This changes the fidelity ladder:

- A prompt is a prototype; start there before building infrastructure
- Use Wizard of Oz testing (a human playing the role of the agent) to test the surrounding experience — handoff design, trust calibration, escalation paths — before investing in agent build. This is significantly cheaper and surfaces experience problems early.
- Prototype failure cases explicitly, not just the happy path. A prototype that only demonstrates success tells you almost nothing about how the system behaves in production.

---

## Phase 6: Check data and integration readiness

Agents are only as good as the data and systems they can access. Check:

- Is the data the agent needs available, accurate, and accessible via API or structured source?
- Are the systems the agent needs to act on integration-ready, or does screen-scraping fill the gap?
- Are there data residency, privacy, or compliance constraints on what the agent can access?
- Is there a deletion path for sensitive data the agent will process?

Don't proceed to build until these are resolved or explicitly scoped as known constraints. The MIT Sloan research is direct: 80% of effort in agentic AI implementation is data engineering and integration, not model or agent work.

---

## Phase 7: Specify requirements for the probabilistic case

Traditional requirements specify what the system should do in the expected case. Agentic requirements also need to specify behaviour in ambiguous and edge cases — because the agent will encounter them, and "we'll figure it out in engineering" produces inconsistent, ungoverned behaviour.

Specify before build:

- What should the agent do when it's uncertain about the input?
- What should it do when required data is missing or contradictory?
- When should it attempt vs escalate?
- What constitutes an acceptable output in borderline cases?
- What is the escalation path and trigger threshold?

Also specify that the human-agent boundary is adjustable. Early deployment should have tighter oversight than the mature state. Write requirements that describe both the initial state and the intended trajectory.

---

## Phase 8: Architect for inspectability and simplicity

> Companion: [agent-design-primer.md](agent-design-primer.md) — capability levels (0–4), patterns (ReAct, Reflection, Planning, Tool Use), combination strategies, and cost tradeoffs. Load this when making concrete architectural decisions.
> If the system uses retrieval: [agentic-rag.md](agentic-rag.md) — basic vs agentic RAG decision table, the retrieval loop, and failure modes. Relevant to both this phase and Phase 12 (retriever drift).

arXiv 2512.08769 provides nine empirically-grounded architectural best practices. The four most consequential:

**Single-responsibility agents**: one agent, one clearly defined task. Combining generation, validation, and transformation in a single agent measurably increases non-deterministic failures.

**Avoid tool overload**: agents with multiple tools frequently invoke only one, invoke them in the wrong order, or fail to call them at all. Assign one tool per agent where tool use is required.

**Externalise prompt management**: store prompts in an external repository, not embedded in application code. This allows domain experts and policy teams to update agent behaviour without engineering involvement, and creates the separation needed for version control, rollback, and governance.

**Keep it simple**: resist applying traditional architectural patterns (complex orchestration layers, over-engineered abstractions) to agentic systems. Prefer flat, readable, function-driven designs. Operations without language reasoning — API calls, database writes — should bypass the LLM entirely and run as deterministic pure functions.

**Inspectability and auditability are first-class architectural concerns**, not bolt-ons. An agent making consequential decisions needs to be observable — its reasoning traceable, its actions logged with sufficient context for a human reviewer to understand why a decision was made. Design for this from the start.

---

## Phase 9: Build evaluation before building the agent

Define what "working" means before you build, not after. Without this, you have no way to know when you're done or when a change has caused regression.

The arXiv EDDOps framework (2411.13768, synthesising 134 academic sources and 27 industry tools) makes the strongest available case for this: evaluation must be a continuous governing function across the full lifecycle, not a terminal checkpoint. Pre-deployment evaluation alone leaves "production-only issues like emergent failures, drift, and SLO breaches undetected until after deployment."

**Two parallel evaluation tracks**:

- **Unit tests** for deterministic components — tool calls, API integrations, data transformations. These behave predictably and should be tested as standard software.
- **Evals** for agent reasoning — golden-set testing, LLM-as-judge, adversarial inputs. These assess the probabilistic layer that unit tests cannot reach. Evals are a parallel discipline, not a replacement.

The **CLEAR framework** (arXiv 2511.14136, validated with 15 domain experts) defines the evaluation dimensions that actually predict enterprise production success — Cost, Latency, Efficacy, Assurance, Reliability — with correlation ρ=0.83 versus ρ=0.41 for accuracy-only metrics. Key findings:

- Agents optimising for accuracy alone were 4.4–10.8x more expensive than cost-aware alternatives
- Consistency dropped from 60% (single run) to 25% (8-run scenario) — brittleness invisible in standard benchmarking
- Enterprise-critical dimensions — security, compliance, graceful error handling — are absent from most current benchmarks

**Two evaluation timings**:

- **Offline (pre-deployment)**: controlled benchmark runs, regression baselines, adversarial test cases, domain-specific expert-curated scenarios
- **Online (production)**: continuous monitoring, shadow evaluation during canary rollout, signal-triggered adaptive probes activated by drift detection or uncertainty spikes

Testing also needs to assess trust calibration — not just "did the agent complete the task?" but "does the user trust the output appropriately?" Standard usability testing doesn't surface trust miscalibration. Add adversarial scenarios specifically designed to probe what happens when the agent is wrong but confident.

---

## Phase 10: Pilot with tight, structured oversight

Start narrower than feels necessary. One team, one process variant, maximum human oversight. The goal is building an evidence base for expanding autonomy, not demonstrating the full vision.

Use canary rollout with shadow evaluation running in parallel — the agent acts, but outputs are reviewed against human judgments before being actioned. This allows calibration without risk.

Track during the pilot:

- **Trust calibration**: over-trust removes oversight that catches errors; under-trust means efficiency gains never materialise; both are problems
- **Escalation rate**: rising escalation often signals agent degradation or context drift — a leading indicator
- **Override rate**: how often humans correct or reject outputs; a rising rate before any system change signals something shifting in the environment
- **Closed feedback loops**: the EDDOps framework found only 29% of academic evaluation approaches link findings to concrete improvements, versus 81% of industry tools — build the feedback mechanism before the pilot, not after

Each agent needs a designated business owner and technical owner. Humans retain ultimate responsibility and the ability to override.

---

## Phase 11: Deploy with prompts as production artifacts

A prompt change is a deployment event. Apply the same change management discipline as code: version control, review process, evaluation gate before promotion to production, canary rollout, and rollback capability.

arXiv 2512.08769 identifies externalised prompt management as a core architectural practice specifically because it creates this separation — prompts stored in an external repository, promotion to production requiring passing automated evaluation gates, with feature flags for instant rollback without full redeploy.

Organisations that treat prompt changes as informal edits discover regressions through user complaints rather than monitoring.

---

## Phase 12: Monitor for quality, not just availability

Traditional monitoring watches for errors and latency. Agentic systems also degrade silently — outputs that are technically valid but wrong, trust miscalibration at scale, drift over time. The EDDOps framework distinguishes this explicitly: pre-deployment evaluation emphasis leaves production-only issues undetected.

What to monitor beyond standard uptime:

- **Output quality trends** — continuous signal, not spot checks
- **Escalation and override rates** as leading indicators of degradation
- **Retrieval vs generation drift** — whether the agent is drifting from retrieved context toward generic knowledge; a peer-reviewed study (arXiv 2511.07585) traced a -7.4 percentage point drop in factual accuracy to retriever drift after month 5, with no error signal
- **Model provider updates** — these change agent behaviour without any action on your part; a system that worked on one model version may quietly degrade when the underlying model is updated. This is a new category of dependency with no prior tooling.

The EDDOps "closed feedback loop" requirement: monitoring findings must be traceable to concrete changes. Monitoring that produces dashboards but no action is overhead, not governance.

---

## Phase 13: Scale on evidence, not enthusiasm

The MIT Sloan research is direct on the scaling constraint: "The challenge of agentic AI is organisational, not technological." The arXiv transition guide (2602.10122) identifies seven critical failure modes preventing scale — all organisational: misalignment between engineering and business, siloed teams, insufficient domain knowledge in agent design.

The Six Sigma Agent paper (arXiv 2601.22290) reports that 95% of enterprise generative AI implementations fail to meet production expectations, with 42% of companies abandoning most AI initiatives. The bottleneck is almost always governance and operating model, not technology.

**Scale criteria** — all must be true before expanding to a new process or team:

- Evaluation suite passing consistently
- Trust calibration in a healthy range
- Escalation paths working as designed
- Business owner and technical owner in place
- Monitoring and rollback operational

The MIT Sloan research recommends developing an "HR for agents" function as organisations scale — structured onboarding, performance review, and retirement processes for agent systems. Agents are managed production systems, not tools. Managing them as tools produces the 95% failure rate.

---

## What changes about the standard approach

### Design thinking

| Phase | What traditionally happens | What changes |
|-------|--------------------------|--------------|
| Empathise | Research user experience and pain points | Research expands to decisions, handoff points, judgment calls; observation becomes necessary not optional; trust is researched empirically; subject expands to the whole value chain; research does double duty (design + scope) |
| Define | Synthesise into HMW problem statement | Output must also include responsibility allocation — who or what owns each step; problem statement holds space for capability uncertainty |
| Ideate | Generate solutions to human experience problems | Must also generate across human-agent allocation; add: what does the agent do, what triggers escalation, what does failure look like |
| Prototype | Deterministic mockups and wireframes | Probabilistic; a prompt is a prototype; Wizard of Oz for surrounding experience before agent build; failure cases prototyped explicitly |
| Test | Usability: can the user do the task? | Also: does the user trust appropriately? What happens when the agent is confidently wrong? Requires adversarial scenarios, not just standard task scenarios |

### Software engineering

| Discipline | What changes |
|-----------|-------------|
| Requirements | Must specify behaviour in ambiguous and edge cases; must specify the human-agent boundary and how it adjusts over time |
| Architecture | New concerns: agent topology, tool design, context management, prompt versioning; inspectability and auditability are first-class, not bolt-ons |
| Testing | Evals are a parallel discipline alongside unit tests — not a replacement; different tooling, different pass/fail criteria |
| Deployment | Prompts are deployable artifacts with the same change management as code |
| Monitoring | Quality surveillance alongside availability monitoring; model provider updates are a new drift source |
| Maintenance | Model drift is a new category of dependency — a system can degrade without error when the underlying model changes |

---

## Sources

| Claim | Source |
|-------|--------|
| Nine best practices for production-grade agentic workflows | [arXiv 2512.08769](https://arxiv.org/abs/2512.08769) |
| Seven organisational failure modes blocking agentic scale | [arXiv 2602.10122](https://arxiv.org/html/2602.10122v1) |
| EDDOps: evaluation as continuous governing function | [arXiv 2411.13768](https://arxiv.org/html/2411.13768v3) |
| CLEAR framework: multidimensional evaluation (ρ=0.83 vs ρ=0.41) | [arXiv 2511.14136](https://arxiv.org/html/2511.14136v1) |
| 95% of enterprise gen AI fails production expectations | [arXiv 2601.22290](https://arxiv.org/html/2601.22290) |
| Retriever drift: -7.4pp factual accuracy drop, no error signal | [arXiv 2511.07585](https://arxiv.org/html/2511.07585v1) |
| Retrofit vs reengineer tension; 80% effort on data/governance | [MIT Sloan / BCG: The Emerging Agentic Enterprise](https://sloanreview.mit.edu/projects/the-emerging-agentic-enterprise-how-leaders-must-navigate-a-new-age-of-ai/) |
| 6% of companies fully trust agents for core processes | [HBR Analytic Services via Fortune](https://fortune.com/2025/12/09/harvard-business-review-survey-only-6-percent-companies-trust-ai-agents/) |
| UX research methods must change for agentic systems | [Microsoft UXR on Medium](https://medium.com/uxr-microsoft/why-ai-agents-should-change-ux-research-837bc6a2a488) |
| Wizard of Oz testing for agentic experience design | [UXmatters: How Agentic AI Reimagines User Journeys](https://www.uxmatters.com/mt/archives/2025/10/how-agentic-ai-reimagines-user-journeys-a-psychological-framework.php) |
