# Plain-English Explainers

Plain-language explanations of exam concepts I found confusing, built up from discussions. Each entry: the simplest framing + an analogy that makes it stick. Not a course summary — those live in `*-course-notes.md`. This is the "explain it like I'm new" file.

---

## Agents and subagents

**What an agent is**
A worker that can take *actions* to get a job done — not just reply with words. It can read files, run commands, edit code.

> Chatbot = a librarian answering questions from the desk.
> Agent = an assistant who gets up, pulls the books, photocopies the pages, and brings you the result.

**An agent is just three things:**

| Ingredient | Plain meaning | Hiring analogy |
|---|---|---|
| Instructions | Its job description / how it behaves | What the role does |
| Tools | What it's allowed to touch (files, terminal, web) | Which rooms it has keys to |
| Model | Which brain it uses (faster/cheaper vs. smarter) | How senior it needs to be |

Write those three down in a file and you've "created an agent."

**Agent vs. subagent = same thing, different role.**
"Agent" and "subagent" are the same object. An agent becomes a "subagent" *the moment another agent hands it a task* — it's running *under* the main one.

> Like "passenger": a person is just a person, but the moment they get in your car they're a passenger. Role, not a different kind of thing.

**Built-in vs. custom = where it comes from.**

| Type | Where from | Skills allowed? |
|---|---|---|
| Built-in (Explore, Plan, general-purpose) | Ship with Claude Code, used automatically | **No — cannot use skills at all** |
| Custom | A file *you* write in `.claude/agents/` | Yes, but **only** the ones listed in its `skills:` field |

**Why subagents exist:**
1. **Keep the main conversation clean** — the helper does its messy work (reading 40 files) in its own context and hands back *only the answer*.
2. **Make specialists** — a "frontend reviewer" and "backend reviewer" each with their own expertise and tools.

> Main Claude = manager with full project memory.
> Subagent = a contractor called in for one task. Shows up knowing nothing about the project, does the one thing, hands back a one-page summary, leaves.

**The skills wrinkle (the exam gotcha):**
A *skill* is a reusable checklist/playbook. The main agent grabs skills freely. A freshly-spawned subagent starts with an **empty desk** — it does NOT inherit the repo's skills. If you want a custom subagent to follow a checklist, you **staple it on when you create it** (list it in `skills:`). Built-in subagents can't have skills at all.

> Trap to avoid: "the repo has skills → therefore any agent in the repo has them." No. Skills travel with *whoever was explicitly given them*, not with the repo.

**Naming collision to watch for:** "Plan *mode*" (the toggle where the main Claude proposes a plan before editing) is NOT a subagent — it's a *mode of the main agent*. There also happens to be a built-in subagent *named* "Plan." Same word, two different things.

---

## Two worlds the word "agent" lives in

Don't infer which from the wording — infer it from **which course/domain you're in**.

| | A · Claude Code custom agent | B · API / Agent SDK agent |
|---|---|---|
| What it is | A config file (`.claude/agents/*.md`) | A system you build in code |
| Who it serves | **You**, while coding | **Your users** (or a job/event) |
| How you "build" it | Write a small Markdown file | Write a coordinator + subagents in code |
| Cert domain | Domain 3 (Claude Code Config) | Domain 1 (Agentic Architecture) |
| Source we saw it in | The Skills course excerpt | CCA-F 1.2 Multi-Agent Orchestration |

> **A = a tool you use. B = a product you make.** The *concepts* (isolation, one-shot delegation, "the brief carries everything") are identical in both — only the **layer** differs.

---

## Multi-agent orchestration (CCA-F 1.2 — Domain 1, biggest at 27%)

Interactive demo of all this: `multi-agent-orchestration-interactive.html`. See also [[agents-and-subagents]].

**The one idea:** a *coordinator* breaks a big task into pieces and delegates each to a specialized subagent. Buys **parallelism** + avoids **context overflow** — at the cost of complexity and **~15× tokens**.

**Everything is the same building block — an agent.** "Coordinator" and "subagent" are **roles**, not types. The agent only *becomes* a coordinator when it decides to delegate. If a task doesn't need help, it just answers solo and stays a **single agent** (Lesson 1.1). Subagents are **optional**.

**Hub-and-spoke (the only shape the exam wants):**
- Coordinator = the **hub**. Each subagent = end of a **spoke**.
- Defining rule: **spokes connect only to the hub, never to each other.** All communication routes through the coordinator.
- Buys: observability, consistent error handling, controlled information flow.
- Exam: *any answer proposing direct subagent-to-subagent communication is wrong.*

**Isolation principle (MOST tested):** subagents start **BLANK** — no coordinator history, no peers' results, no memory between runs. "The brief must carry everything it needs, explicitly." A brief needs: **objective, output format, tool/source guidance, boundaries.**

**Note on "blank":** blank *conversation*, not blank *configuration*. A subagent still has its own baked-in setup (instructions, tools, and — in Claude Code — any skills explicitly attached). It just inherits nothing from the main conversation. Skills can ride along **only** if explicitly attached at definition time; built-in subagents get none.

**Coordinator's four jobs:** (1) **decompose & select** — split into the right pieces AND invoke only the subagents this query needs (don't always run the full pipeline); (2) **partition scope** — distinct slices, no duplication; (3) **refine iteratively** — check for gaps, re-delegate; (4) **route everything** through itself.

**Spawning:** happens the moment the coordinator *decides* it needs help — it's a **tool call** (`delegate(brief)`). Emit **several delegate calls in one turn → they run in parallel.** One-at-a-time → sequential. Parallelism is not automatic.

**Signature failure (the trap):** result is incomplete but **every subagent succeeded** → cause is the coordinator's **too-narrow decomposition**, upstream of the workers. *"Read the decomposition logs first."* Wrong fixes: blame a worker, add more subagents, expand queries, bolt on a gap-detector. Right fix: **broaden the decomposition.**

**When to go multi-agent — it's about the SHAPE of the work, not difficulty:**

| Reach for multi-agent | Stick with single agent |
|---|---|
| Heavily parallelizable | Each step depends on the previous |
| Exceeds one context window | Fits comfortably in one context |
| Breadth-first (many directions) | Narrow and deep |
| Many complex tools | Agents would all need the same shared state |

Numbers: Opus-4 lead + Sonnet-4 subagents beat single Opus-4 by **90.2%** on research, but used **~15×** tokens (general agents ~4×); token usage explains **~80%** of the variance in success. Simple query = 1 agent, 3–10 tool calls; complex research = 10+ subagents.

---

## The loop spectrum: single call → workflow → agent → multi-agent

The confusion: "isn't every loop agentic?" No. **A loop alone isn't agentic — what matters is *who decides the next step*.**

| Tier | Loop? | Who drives the next step | Example |
|---|---|---|---|
| Single LLM call | none | — | S6 core extraction |
| **Workflow** | a loop **in your code** | **your code** (if/else, retry) | S6 validate→retry |
| **Agent** | the **agentic** loop | **the model** (it picks the next tool) | S5 review, S4 dev tools |
| Multi-agent | agentic + coordination | coordinator + subagents | S3 research |

> Agent = a loop the **model** drives. Workflow = a loop **your code** drives. The model filling one form then your code re-sending it on failure is a *workflow*, even though it loops.

**The test:** *"who decides what happens in the next iteration — the model, or my code?"* Model → agent. Your code → workflow. Nothing iterates → single call.

**Exam reflex:** pick the **simplest tier that works**. Reaching for an agent/multi-agent when a single call + workflow suffices is the over-engineering trap. If an extraction question offers "spawn a coordinator / subagents," it's almost always a distractor.

---

## CI/CD: where does Claude Code actually run? (S5)

The confusion: "where does the Claude that does CI/CD live?"

- **A "runner" is just a borrowed computer.** When a PR fires the pipeline, GitHub spins up a throwaway machine (usually a **container** — a walled-off slice of a server) in its own data centre, runs your steps, then deletes it. You never see it.
- **Two machines, two roles.** The **Claude Code CLI** runs *on that runner* (ephemeral, your pipeline). The **model** runs *on Anthropic's servers*, reached over HTTPS. The CLI is the hands; the API is the brain.

> The runner is a borrowed computer in GitHub's warehouse that types your commands for you, then disappears. The CLI lives there for 2 minutes; the model it phones lives elsewhere, permanently.

**Headless = `-p` / `--print`.** Normally Claude Code runs on *your* laptop, interactively. In CI there's no human to answer prompts, so you run it headless with `-p` or the job hangs waiting for input. (`CLAUDE_HEADLESS`, `--batch` = fake distractors.)

**The trigger isn't Claude.** A pipeline file you commit (`.github/workflows/*.yml`, `on: pull_request`) is what runs `claude -p` on every PR. *Claude doesn't watch for PRs; the CI system does.* Same pattern in S6: *Claude doesn't watch for documents; your backend's trigger (upload/cron/queue) does.*

**Not browser "client-side."** None of CI/CD is front-end. Everything runs on servers. The only "client/server" that applies is the API sense: **client = whoever makes the call** (Claude Code), **server = whoever answers** (the Claude API). "Client" ≠ browser here.

---

## What a "tool" really is — and tool_choice

The confusion: "does the backend use a tool to read the docs?" and "Claude decides what tools to call, right?"

**"Tool" = something declared to the model in the request (the `tools` array). Nothing else.**

| Thing | Declared to the model? | Is it a "tool"? |
|---|---|---|
| `extract_invoice` schema | yes (in `tools`) | **Yes** — even though no code runs behind it |
| your `readFile()`, validation, DB write | no | **No** — just your backend's functions |

> The test is **visibility to the model**, not whether code executes. Your backend reading the docs is *just code*, never a "tool."

**Two flavours of tool:**
- **Output/extraction tool** (`extract_invoice`) — a *form/schema*; no function runs; you read the model's filled-in arguments. Used purely to **force JSON**.
- **Action tool** (`process_refund`) — a schema *plus* a real function the SDK runs when the model calls it.

**`tool_choice` is a freedom dial** — resolves "but Claude decides which tool":

| `tool_choice` | Who decides | Use |
|---|---|---|
| `auto` (default) | **Claude decides** whether/which | agentic / conversational |
| `any` | Claude picks, but must call *some* tool | several schemas, unknown which |
| `{type:"tool",name}` | **You force** one specific tool | extraction — guarantee structure |
| `none` | no tools | force plain text |

> "Claude decides what tools to call" = the **default (`auto`)**. For extraction you *take the wheel* and force one tool — which is also *why extraction isn't agentic* (you removed its choice).

---

## What the Claude API actually does in extraction (the single call)

The confusion: "what is the API doing?" It does **one** thing: **messy text in → structured JSON out, one stateless call.**

1. You put the **document inside the request** (text, a PDF block, or a Files-API `file_id`) — the model doesn't fetch it.
2. The model **reads what's in the request**, is **forced** by `tool_choice` to emit a `tool_use` block matching your schema, **fills the values** (honest `null` where allowed), and **returns** (`stop_reason: "tool_use"`).
3. Then it **forgets** — stateless; the next doc is a blank slate.

**What it is NOT doing:** not reading the file, not checking values are correct, not looping, not remembering, not running any function. All of that is your backend.

> The API is a single "understand this and shape it" step. Reading, validating, retrying, routing, storing = your backend (the green boxes around the one model box).

---

## Confidence / escalation: a field you ask for, your code routes (S6 + S1/S5)

The confusion: "when does Claude communicate its certainty, and what makes the backend escalate?"

- **There's no automatic confidence score.** It exists **only if you add a `confidence` field to the schema.** The model then self-reports it **in the same `tool_use` response, alongside the data** — same moment, not a separate step.
- **The model emits signals; your backend decides.** It outputs a low score / `ambiguous` / `conflict_detected` / `extraction_status:"partial"`; *your code's if-statement* turns that into "route to a human."

> Don't let the model output `should_escalate:true` and trust it — that's the "trust the model's self-assessment" trap. It reports **evidence**; your **calibrated** rule does the escalating.

- **Raw confidence is poorly calibrated.** A `0.95` might mean 88% real accuracy in one context, 99% in another. So **calibrate against a labelled validation set**, then route. Use it to **route** review attention, **never as a hard gate**.
- **Stratified sampling** (include *high*-confidence items too) catches novel errors that low-confidence-only review misses.

> Same lesson in three scenarios: **self-reported confidence is unreliable until calibrated, and it's a routing aid, not a gate.** (S1 escalation, S5 review, S6 routing.) Any answer that's "use the model's raw confidence with a fixed cutoff" is the distractor; the one that adds "calibrated against labelled data" is right.

---

## MCP: resources vs tools (and is MCP heavyweight?)

The confusion: "the agent burns calls just discovering what schemas/issues exist — fix?" and "isn't MCP heavyweight?"

**An MCP server provides three things, not just tools:**

| Primitive | What | Analogy |
|---|---|---|
| **Tools** | actions the model *calls* (a round-trip each) | placing an order |
| **Resources** | **read-only catalogs** the agent can *see* without a call | glancing at the menu |
| Prompts | reusable instruction templates | a recipe card |

> **Discovery = reading a menu (Resource), not asking the waiter to describe every dish (Tools).** When the agent wastes calls *finding out what exists*, expose it as a **Resource**. (Not a `list_everything` mega-tool = still a call + anti-pattern; not CLAUDE.md = stale always-on bloat; not a cache = first-run cost + staleness.)

**Is MCP heavyweight?** Depends what you compare to:
- **Overkill** for a one-off, single-agent, static data you control → just use a prompt / function / CLI.
- **The *lighter* path** when it's an **external system** (GitHub/Jira/DB), **reused** across agents, and a **community server already exists** (use it — don't build). Connect once → all tools auto-discovered. Secrets via `${ENV_VAR}`; team config in **project `.mcp.json`** (user scope `~/.claude.json` is private — the "teammate missing the server" trap).

> Built-in tools touch the *code*; MCP servers reach the *outside world*. Both are "tools" to the model — keep ~4–5 per agent, describe them clearly. A polymorphic `execute_action` enum kills tool-selection signal → prefer **dedicated tools**.

---

## The built-in toolbox: Grep vs Glob, Edit anchors, atomic Write (S4)

**Grep vs Glob:** *Grep finds what's INSIDE files; Glob finds files by their NAMES.* (Find callers → Grep. Find `*.test.ts` → Glob.) Don't read everything upfront — go **Grep → Read → Grep**, narrowing.

**Edit "anchor":** Edit doesn't use line numbers — it finds an **exact chunk of text you give it (the anchor)** and replaces it. The anchor must be **unique**, or you get a non-unique-match error. *Recovery ladder:*
1. **Extend the anchor** (add surrounding lines) → if content can be made unique.
2. If content recurs and can't be unique → **target by line number** (`sed`), since only *position* disambiguates.
3. **replace-all** → only if you genuinely want *every* occurrence changed.
4. Read+Write the whole file → last resort (heavy; exam penalises it for small edits).

**The atomic-Write exception:** normally prefer surgical **Edit** over **Write**. BUT when a **malformed intermediate state is dangerous** (a service **hot-reloads** the file; a watcher reads on every change), build the **whole correct file in memory and Write it once** — one atomic valid→valid swap. Multiple Edits/seds = multiple writes = multiple reloads of half-updated, possibly-inconsistent states.

> Default: small change → surgical Edit. But "a partial state crashes it / hot-reload" → single atomic Write. **Atomicity beats minimalism when intermediate states are seen.**

---

## False positives (S5)

A **false positive** = the reviewer flags something as a problem **when it isn't** — a false alarm (e.g. "rename this variable," a formatting nit). Opposite of a **false negative** = a real bug it *missed*.

> Why the CI scenario obsesses over them: a flood of harmless false alarms makes developers **mute the bot entirely** — so the one real null-deref gets ignored too. "Minimise false positives" is really *protect developer trust*. Fix with **explicit categorical criteria** (report bugs/security, skip style), not a vague "be conservative" or a confidence filter.
