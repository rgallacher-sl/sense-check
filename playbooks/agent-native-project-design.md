---
name: agent-native-project-design
description: How to design projects where an AI agent is the only developer and consumer — language selection, stack choices, conventions to drop, and what actually matters
type: playbook
---

# Agent-Native Project Design

## The core argument

Most software conventions exist to manage human cognitive load — not to make code correct. When an AI agent is the only entity writing and navigating the codebase, the entire rationale for most conventions collapses.

This playbook applies when:
- A personal project has no human co-developers
- The agent writes, reads, and modifies all code
- No human onboarding, code review, or navigation is required

It does **not** apply when:
- The artifact is consumed by human developers (e.g. a design system, a library, an API)
- Humans review or deploy the code
- The team is larger than one

---

## Language selection

For agent-only development, the selection criteria shift:

| Priority | Human dev | Agent-only dev |
|----------|-----------|---------------|
| 1 | Readability | Tool/ecosystem coverage |
| 2 | Team conventions | Fast feedback loop |
| 3 | Framework support | Minimal config overhead |
| 4 | Hiring pool | Correctness guarantees |

**Recommended stack for personal agent projects:** Python + SQLite + shell

- Python: AI/tool ecosystem is unmatched (Anthropic SDK, LangChain, LlamaIndex, DSPy, Playwright, etc.)
- SQLite: single file, zero config, handles 95% of persistence needs
- Shell: for glue — don't abstract what the OS already does

**TypeScript (Bun)** is the right choice when the project needs browser interaction, HTTP APIs, or integrates with web infrastructure.

**Go** if runtime reliability and concurrent agent coordination are the primary concern — but accept a thinner ecosystem.

---

## Conventions to drop

These exist for human cognitive load. An agent does not need them.

| Convention | Why it exists | Drop it? |
|-----------|---------------|---------|
| Meaningful variable names | Human memory | Yes — agents don't forget |
| Folder structure for navigation | Human orientation | Yes — agents use grep/glob |
| Separation of concerns | Human navigability | Yes — unless enforced by the runtime |
| Framework scaffolding | Codifying patterns humans forget | Yes — agents don't forget |
| Inline documentation / comments | Human explanation | Yes — unless logic is non-obvious to the runtime |
| Config files for dev ergonomics | Developer experience | Yes — minimise to what the runtime requires |

**Keep:**
- Conventions that affect runtime behavior (Next.js `app/` routing, test globs, module resolution)
- Safety abstractions (input validation, SQL parameterisation, auth) — these prevent failures, not confusion
- Anything required by the tooling to run

---

## Folder structure

Folder structure is irrelevant for agent navigation. An agent finds things by:

- **Grep** — search for a symbol, string, or pattern
- **Glob** — pattern match on file extensions or names
- **Context** — if the agent knows a type or function name, it can locate the file instantly

`src/components/atoms/Button/Button.tsx` vs `components/Button.tsx` makes zero difference to an agent.

**Exception:** Structure that affects what runs still matters.

| Structure type | Relevant to agent? |
|---------------|-------------------|
| Affects runtime execution (routing, test globs, module resolution) | Yes |
| Affects human navigation ("where would I expect this?") | No |
| Encodes team conventions | No |

**Rule:** Only create folders that the runtime requires or that organise execution — not navigation.

---

## What actually matters for agent-only projects

| Property | Why |
|----------|-----|
| Correctness | Does it run and produce the right output |
| Testability | Can the agent verify its own output |
| Minimal surface area | Fewer files, fewer dependencies, fewer things to hallucinate about |
| Fast feedback loops | The agent needs to know quickly when something broke |

**Optimise for agent loop speed, not human comprehension.**

The ideal agent loop:
1. Read the whole file (fits in context)
2. Make a change
3. Run it
4. Observe output
5. Repeat

Single-file scripts support this better than multi-file projects.

---

## Optimal project shape

```
project.py          # All logic — one file where possible
data.db             # SQLite — single file, no config
run.sh              # Shell entrypoint
requirements.txt    # Only what is needed, nothing speculative
```

Pull in exactly what the problem requires. Nothing anticipatory. No framework unless the task genuinely needs one.

**When to deviate:**
- HTTP API needed → add FastAPI, nothing else
- Browser interaction needed → Playwright, nothing else
- Multi-agent coordination needed → Python + SQLite task queue or a simple DB table

---

## Agent config and skill IA

The information architecture that matters for agent config is not location — it is **when the information appears in the context window**.

| Layer | Examples | Loaded |
|-------|---------|--------|
| Always-in | AGENTS.md, CLAUDE.md, MEMORY.md index | Automatically, every session |
| Load-on-demand | Skills, references | Agent reads on trigger — named retrieval |
| Retrieve-on-demand | knowledge/ base | Query at runtime via RAG |
| External | DBs, APIs, live data | Tool call / MCP |

**Naming matters; location mostly doesn't.** Skills are resolved by name in a registry, not by where they live in the folder tree. The agent matches intent to skill name — the path is irrelevant unless the harness uses path-based loading.

**The real IA question:** Is this information always needed, sometimes needed, or rarely needed?
- Always needed → load automatically (minimise — context is finite)
- Sometimes needed → name it, index it, fetch on demand
- Rarely needed → external retrieval or ignore

---

## The exception: when the artifact is human-facing

The conventions above apply to the development process, not the output.

If the output is a library, a design system, a CLI tool, or any artifact consumed by human developers, the stack must serve the end consumer — not the agent that built it.

- A design system must use React/TS because human developers integrate it
- A published API must follow conventions because humans call it
- An npm package must be structured correctly because build tools consume it

**Rule:** The stack choice is driven by what consumes the output, not by what writes it. When the agent is the only consumer of its own work, optimise for the agent. When humans consume the output, optimise for them.

---

## Summary

| Question | Answer |
|----------|--------|
| Best language for agent-only projects? | Python (ecosystem), TypeScript/Bun (web) |
| Should I use a framework? | Only if the task requires it |
| Does folder structure matter? | Only if it affects runtime behavior |
| Does naming matter? | For skills/config yes (resolution); for source code no |
| What conventions to keep? | Runtime-affecting structure, safety abstractions |
| What to optimise for? | Agent loop speed — correctness, testability, minimal surface area, fast feedback |
