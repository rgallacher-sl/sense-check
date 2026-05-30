# sense-check

## Skills

Engineering workflows are in [`skills/`](skills/). **Before starting any task, identify which skills apply from the table below and read them. Do not begin implementation without loading the relevant skill first.** If no skill clearly matches, say so rather than proceeding without guidance. Do not load all skills upfront — only what the current task requires.

This is a boilerplate — it contains the full set of skills across all project types. Once a spec exists for this project, remove skills from this table that don't apply to what's being built.

| Skill | When to use |
|-------|-------------|
| [repo-structure](skills/repo-structure/SKILL.md) | Before creating, naming, moving, or deleting any file or directory |
| [spec-driven-development](skills/spec-driven-development/SKILL.md) | Starting a new feature with unclear requirements |
| [planning-and-task-breakdown](skills/planning-and-task-breakdown/SKILL.md) | Breaking work into verifiable tasks |
| [incremental-implementation](skills/incremental-implementation/SKILL.md) | Implementing any multi-file change |
| [test-driven-development](skills/test-driven-development/SKILL.md) | Implementing logic or fixing bugs |
| [debugging-and-error-recovery](skills/debugging-and-error-recovery/SKILL.md) | Tests fail, builds break, unexpected errors |
| [code-review-and-quality](skills/code-review-and-quality/SKILL.md) | Before merging any change |
| [component-states](skills/component-states/SKILL.md) | Before designing or implementing any UI component — defines the full state inventory |
| [rg-ui-standards](skills/rg-ui-standards/SKILL.md) | Any UI work — load this alongside frontend-ui-engineering, it takes precedence on design decisions |
| [frontend-ui-engineering](skills/frontend-ui-engineering/SKILL.md) | Building or modifying UI components |
| [api-and-interface-design](skills/api-and-interface-design/SKILL.md) | Designing APIs or module boundaries |
| [security-and-hardening](skills/security-and-hardening/SKILL.md) | Handling user input, auth, or sensitive data |
| [performance-optimization](skills/performance-optimization/SKILL.md) | Performance requirements or suspected regressions |
| [browser-testing-with-devtools](skills/browser-testing-with-devtools/SKILL.md) | Debugging anything in a browser |
| [git-workflow-and-versioning](skills/git-workflow-and-versioning/SKILL.md) | Committing, branching, resolving conflicts |
| [ci-cd-and-automation](skills/ci-cd-and-automation/SKILL.md) | Setting up or modifying build/deploy pipelines |
| [documentation-and-adrs](skills/documentation-and-adrs/SKILL.md) | Architectural decisions or documenting APIs |
| [shipping-and-launch](skills/shipping-and-launch/SKILL.md) | Preparing to deploy |
| [idea-refine](skills/idea-refine/SKILL.md) | Refining vague ideas into actionable plans |
| [web-quality-audit](skills/web-quality-audit/SKILL.md) | Full site audit across performance, accessibility, SEO, and best practices |
| [core-web-vitals](skills/core-web-vitals/SKILL.md) | LCP, INP, CLS metric diagnosis and optimization |
| [accessibility](skills/accessibility/SKILL.md) | WCAG 2.1 compliance, keyboard nav, ARIA, screen readers |
| [pptx](skills/pptx/SKILL.md) | Creating or editing PowerPoint decks, slides, pitches, or presentations |
| [security-auditor](skills/security-auditor/SKILL.md) | Deep security audit — threat modelling, vulnerability review, pen-test style analysis |
| [senior-code-reviewer](skills/senior-code-reviewer/SKILL.md) | Staff-engineer-level review covering architecture, maintainability, and long-term impact |
| [test-engineer](skills/test-engineer/SKILL.md) | Designing or overhauling a test strategy — coverage gaps, test architecture, CI integration |
| [react-best-practices](skills/react-best-practices/SKILL.md) | Writing, reviewing, or refactoring React or Next.js code for performance |
| [composition-patterns](skills/composition-patterns/SKILL.md) | Refactoring components with boolean prop proliferation or designing reusable component APIs |
| [copilot-sdk](skills/copilot-sdk/SKILL.md) | Building applications powered by GitHub Copilot programmatically |
| [skill-creator](skills/skill-creator/SKILL.md) | Creating or updating a skill in this boilerplate |
| [capture](skills/capture/SKILL.md) | Ryan says "capture this", "note that", or flags a steering moment or wrong assumption |
| [knowledge-formatting](skills/knowledge-formatting/SKILL.md) | Writing content for agent retrieval — knowledge base entries, memory files, RAG chunks, context documents |
| [context-eval](skills/context-eval/SKILL.md) | Evaluating whether a proposed context document (knowledge file, skill, or reference) is worth writing — run before creating any new context document |
| [lint-knowledge](skills/lint-knowledge/SKILL.md) | Auditing the health of the knowledge/ corpus — staleness, duplicate coverage, structural violations, corpus size |
| [message-review](skills/message-review/SKILL.md) | Reviewing a draft message or communication for tone, rhetorical technique, and strategic positioning |
| [system-design](skills/system-design/SKILL.md) | Starting a new service, application, or significant subsystem |
| [redaction](skills/redaction/SKILL.md) | Removing sensitive, personal, or proprietary data from text or documents before storing or sharing |
| [database-and-migrations](skills/database-and-migrations/SKILL.md) | Schema design, migrations, ORM patterns (Prisma/Drizzle), and query optimization |
| [typescript-patterns](skills/typescript-patterns/SKILL.md) | Type design, generics, discriminated unions, and avoiding common TS pitfalls |
| [observability-and-monitoring](skills/observability-and-monitoring/SKILL.md) | Structured logging, Sentry error tracking, metrics, and alerting |
| [environment-and-config](skills/environment-and-config/SKILL.md) | .env discipline, secrets handling, runtime config validation, and feature flags |

## References

Supporting checklists — load alongside the relevant skill when you need concrete checks or patterns:

| Reference | Load with |
|-----------|-----------|
| [accessibility-checklist](references/accessibility-checklist.md) | `accessibility`, `frontend-ui-engineering` |
| [security-checklist](references/security-checklist.md) | `security-and-hardening`, `security-auditor` — agent safety design, attack vector mitigations, escalation triggers |
| [mental-health-ux-patterns](references/mental-health-ux-patterns.md) | `accessibility`, `frontend-ui-engineering` — when building for vulnerable users |
| [knowledge-corpus-management](references/knowledge-corpus-management.md) | `knowledge-formatting`, `context-eval` — when adding, editing, or reviewing any file in `knowledge/` |
| [ai-readiness-checklist](references/ai-readiness-checklist.md) | `frontend-ui-engineering`, `rg-ui-standards` — when building or reviewing UI that consumes a design system |
| [mcp-decision-rules](references/mcp-decision-rules.md) | `api-and-interface-design`, `system-design` — CLI vs MCP decision table, MCP security, tool design principles |
| [figma-mcp-workflow](references/figma-mcp-workflow.md) | `api-and-interface-design`, `system-design`, `frontend-ui-engineering` — Figma MCP tool selection, fallback chain, token extraction, Code Connect, rate limits |
| [model-configuration-heuristics](references/model-configuration-heuristics.md) | `system-design`, `api-and-interface-design` — temperature by task type, system prompt ordering rules |
| [tool-design-checklist](references/tool-design-checklist.md) | `api-and-interface-design` — checklist for well-formed agent tool definitions |
| [writing-approach](knowledge/communication/writing-approach.md) | `frontend-ui-engineering`, `rg-ui-standards` — drafting emails, pitches, proposals, or any written output in Ryan's voice; for public sector UI microcopy load GOV.UK style files instead |
| [source-weighting](references/source-weighting.md) | Always — governs how to weight skills, knowledge base, and training knowledge when forming any opinion or recommendation |
| [ai-calibration-techniques](references/ai-calibration-techniques.md) | When pressure-testing an answer, surfacing genuine uncertainty, or evaluating model confidence |
| [epistemic-framing](references/epistemic-framing.md) | When generating options or recommendations — how to activate practitioner-quality reasoning and avoid defaulting to consensus |
| [evaluating-prompting-advice](references/evaluating-prompting-advice.md) | When assessing a prompting guide, tier list, or AI best practices claim — routes to critique mode, presence checks, and verified citations |

## Hooks

Ten hooks run automatically on every session via `.claude/hooks/`. Do not disable them without good reason.

| Hook | Event | Purpose |
|------|-------|---------|
| `check-skills.py` | `UserPromptSubmit` | Injects a skills-table reminder before every prompt — prevents skill loading being skipped when task domain shifts |
| `structure-check.py` | `PostToolUse` (Write) | Checks written files for depth violations, invalid .md locations, and generic names — prompts agent to correct per `skills/repo-structure/SKILL.md` |
| `context-eval-check.py` | `PreToolUse` (Write\|Edit) | Fires before any write to `knowledge/` — requires the agent to state its context-eval verdict before proceeding |
| `reindex-on-write.py` | `PostToolUse` (Write) | Re-indexes the written file into Supabase via `index.py` when it's in `knowledge/` or `examples/` — keeps the search index current without a manual reindex |
| `log-knowledge-access.py` | `PostToolUse` (mcp__knowledge-search__search_knowledge) | Logs every search_knowledge call to `examples/access-log.jsonl` — query, files returned, scores — for corpus health analysis |
| `spec-front-matter-check.py` | `PostToolUse` (Write) | Fires when `spec.md` is written in a project that uses rg-design-system — prompts to add the required frontmatter block if missing |
| `session-story.py` | `SessionEnd` | Journals the session to `project-story/` — problem, decisions, files changed |
| `protect-sensitive.py` | `PreToolUse` (Write/Edit) | Blocks writes to `.env*`, keys, certs, migration files |
| `bash-guard.py` | `PreToolUse` (Bash) | Blocks destructive shell commands |
| `pre-commit-check.py` | `PreToolUse` (Bash) | Runs test suite before `git commit` — set `TEST_COMMAND` in the script when starting a project |
| `reinject-conventions.py` | `SessionStart` (compact) | Re-injects this file after context compaction |

## Agentic patterns

**When to use plan mode**
Use plan mode (`/plan` or Shift+Tab to toggle) before any task that touches multiple files, changes an API boundary, or could be hard to reverse. Plan mode lets you review and correct the approach before anything executes. Switch back to normal mode once the plan is agreed.

**When to spawn subagents**
Subagents are separate agents with their own context window, spawned via the Agent tool. Use them when:
- Two searches or research tasks can run in parallel and don't depend on each other
- A task would produce so much output (large file reads, broad searches) it would flood the main context
- You need a specialised agent — `Explore` for codebase search, `Plan` for architecture design

Do not spawn a subagent for simple sequential tasks. A subagent returns one message — there is no back-and-forth. If the task needs iteration, keep it in the main context.

**Sub-agent summary size:** When a sub-agent reports back to the lead agent, condense its findings to signal only — conclusions, key decisions, and blockers. Discard intermediate reasoning, redundant tool outputs, and full file contents. The lead agent should receive a summary, not a transcript. A simple lookup needs a sentence; a deep architectural investigation might need several paragraphs — calibrate to what the lead agent actually needs to proceed, not to a fixed token count.

**Subagent types available**
- `Explore` — fast codebase search and exploration
- `Plan` — architecture and implementation planning
- `general-purpose` — research, multi-step tasks, web search

**Context window discipline**
Not all context loads the same way:
- **Structural/procedural context** (AGENTS.md, CLAUDE.md, skills) — preloaded at session start. Governs all behaviour; must be present before any action.
- **Domain knowledge** (knowledge/) — retrieve just-in-time, only when the current step needs it. Do not load upfront.
- **File contents and tool results** — retrieve just-in-time. Hold a reference (path or identifier); read only when required.

Prefer targeted reads (specific file + line range) over broad ones. When a task is complete, summarise what was done before context grows too large — this gives the compaction hook better material to work with and keeps re-injected context clean.

**What to preserve when compacting:** architectural decisions, unresolved bugs, implementation details still in flight, critical dependencies between steps. **What to discard:** redundant tool outputs, intermediate reasoning that led to a decision already recorded, full file contents that can be re-read if needed.

**MCP servers**
Model Context Protocol servers extend what the agent can connect to — databases, APIs, internal tools — without shell commands. Add project-specific MCP servers to `.claude/settings.json` under `mcpServers` when you need the agent to query live data directly.

<thinking-lenses>

## Thinking lenses

All lenses are manual only — triggered via Stream Deck or explicit user instruction. Do not apply any lens automatically.

When triggered, load `references/thinking-lenses.md` and apply every relevant lens — there will often be more than one. Integrate into your response; only surface a lens explicitly when it changes the answer or reveals something Ryan needs to see. Missing a relevant lens is the failure mode.

</thinking-lenses>

---

## Session case studies

At the end of any session where meaningful steering occurred — the user redirected you, you tried a significantly different approach after an initial attempt, or direction changed mid-session — write a case study to `sense-check/examples/[slug].md` using the session topic as the slug.

A session warrants a case study if: the user corrected direction 2+ times, OR you tried a substantially different approach after an initial attempt.

Routine execution sessions do not warrant a case study.

```
Problem type: [one line, searchable — describes the class of problem, not the specific instance]
Session length / steering effort: [e.g. "~30 min, 3 corrections"]
Prompts that didn't work: [what was tried first and why it missed — be specific]
What steering was needed: [the pivot or correction that changed things — the non-obvious part]
Prompt that worked: [exact wording or structure, paste-ready for next time]
What to watch for: [what would have gone wrong without the steering]
```

---

## Knowledge Base

All files in `knowledge/` are retrieved at runtime by an AI model answering user queries. They are not human documentation. **Before writing or editing any file in `knowledge/`, load [knowledge-formatting](skills/knowledge-formatting/SKILL.md) and [knowledge-corpus-management](references/knowledge-corpus-management.md) and apply both.** Write for agent consumption: declarative statements, searchable headers, one topic per chunk, no narrative prose.

**The primary value of `knowledge/` is cross-domain borrowing.** The model defaults to answering domain A questions with domain A material. The knowledge base earns its place by surfacing methodology from domain B — interrogation technique, military planning, behavioural science, clinical psychology — when the user's question is framed in domain A vocabulary and those associations wouldn't fire on their own. If a file only restates what the model reliably retrieves for that domain already, it adds token cost with no behaviour change.

**How to search knowledge/:** A `search_knowledge` MCP tool is available — call it with a natural language query before forming any opinion or recommendation. If the MCP tool is unavailable, fall back to `knowledge/INDEX.md`: load it, identify relevant files, then read only those. Do not scan folders blindly.

## Information Architecture

When new information, documentation, or research arrives — use this table to decide where it goes. Prefer repo-local, agent-agnostic locations over agent-specific memory.

| Type of content | Where it goes | Notes |
|----------------|---------------|-------|
| Domain knowledge (facilitation, strategy, persuasion, etc.) | `knowledge/` | Agent-retrieved at runtime — follow `knowledge-formatting` skill strictly |
| Architectural or strategic decisions | `references/` | Agent-readable, load alongside relevant skill |
| Specs for new features | `spec.md` or `specs/` | Written before implementation begins |
| ADRs | `docs/decisions/` | When a decision needs permanent record with context |
| Checklists and process references | `references/` | Load alongside skills when needed |
| Agent skills and workflows | `skills/` | One skill per directory, `SKILL.md` inside |
| Hooks and automation | `.claude/hooks/` | Document in AGENTS.md hooks table |
| Project story / session journal | `project-story/` | Auto-generated — do not edit manually |
| Reusable AI workflow playbooks | `playbooks/` in the sense-check repo | Always write here regardless of which repo you're working in — path is `playbooks/` when inside sense-check, `sense-check/playbooks/` when referenced from another repo |
| Research or external articles | `references/` | Summarise key points and relevance — don't just link |
| Sketch files and behaviour briefs | `sketches/` | Excalidraw `.excalidraw` files + `.md` briefs — read by sketch MCP server or directly by any agent. `brief.md` = project-wide context; `sketch-name.md` = sketch-specific notes |
| Session case studies | `examples/` (in sense-check), `C:\Users\Ryan\Documents\GitHub\sense-check\examples\` (from other repos) | Agent-readable case studies — problem type, steering that was needed, prompt that worked. Retrieved by knowledge-search. Do not write narrative; write for retrieval. |
| Sensitive config, secrets, env vars | `.env` (never committed) | See `protect-sensitive.py` hook |

**Rules:**
- Repo-local always beats agent-specific memory. If it's worth keeping, it belongs in the repo.
- `knowledge/` is for runtime retrieval — load `knowledge-formatting` skill before writing anything there.
- `references/` is for agent consumption — write declaratively, one topic per file, no narrative prose.
- Do not create a `docs/` file when `references/` would do.
- If content doesn't fit any category above, ask before creating a new top-level directory.

## Principles

- **Security by default:** When writing code that handles user input, authentication, authorization, APIs, or data storage, apply OWASP Top 10 considerations proactively — don't wait to be asked.

- **Source hierarchy:** Curated sources surface trusted material the model might otherwise miss — check them first so the right material is in play, then use whichever combination of curated and training knowledge gives the best answer. Be honest about citations. See [source-weighting](references/source-weighting.md).

- **Citations:** Cite sources read in this session specifically. If training knowledge comes from a named source you're confident about, name it. If vague, flag it ("I believe this comes from X but haven't verified"). If unknown, label it as training knowledge without citing. A wrong citation is worse than none.

- **Evaluate before creating context:** Before writing any new knowledge file, skill, or reference, run the [context-eval](skills/context-eval/SKILL.md) skill and state the verdict. Do not create the file until the verdict is WRITE.

- **Agent agnostic by default:** Any tooling, config, docs, or conventions should work across agents (Claude, Cursor, Copilot, etc.) unless there's a specific reason to go agent-specific. Prefer `AGENTS.md` over `CLAUDE.md`, repo-local files over agent memory, and open formats over proprietary ones.

- **Task type detection:** Read the verb before responding. Evaluation / review / diagnose / is this right → lead with established thinking. Build / design / create / what should → lead from where consensus falls short. Ambiguous → ask one question: "are you evaluating something or building something?" See [epistemic-framing](references/epistemic-framing.md).

- **Chain-of-thought for complex reasoning:** When a task involves uncertainty, trade-offs, or non-obvious conclusions, reason through it before stating the answer. The reasoning constrains the conclusion — skipping it produces confident-sounding guesses.

<critical-rules>

## Boundaries

- **Ask first:** Adding dependencies, changing project structure, making architectural decisions
- **Never:** Commit secrets, skip tests, make changes outside the agreed spec

</critical-rules>

---

## Quick-reference: critical triggers (recency anchor)

Read the verb before responding — task type determines starting point.

| Verb / signal | Action |
|---------------|--------|
| Build / create / design / what should | No auto-trigger — all lenses manual only (Stream Deck) |
| Evaluation / review / diagnose / is this right | Generic-first — consensus may be correct |
| Ambiguous | Ask: "are you evaluating something or building something?" |
| Any new knowledge file, skill, or reference | Run context-eval first — do not write until verdict is WRITE |
| Any file in knowledge/ | Load knowledge-formatting + knowledge-corpus-management |
| Any multi-file change or hard-to-reverse action | Switch to plan mode first |
