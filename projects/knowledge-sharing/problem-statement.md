# Knowledge Sharing Architecture — Problem Statement

## The goal

Ryan has a pattern in the `sense-check` repo that produces noticeably better AI interactions: disciplined reasoning, consistent epistemic stance, structured uncertainty, enforced conventions. He wants every repo he works in to exhibit the same quality — not just the ones that happen to be set up well. The architecture for achieving this is unsolved.

---

## The system as it currently exists

### Layer 1: Boilerplate (`agentic-dev-boilerplate`)
`C:\Users\Ryan\Documents\GitHub\agentic-dev-boilerplate`

The foundation all project repos are created from. Contains skills, references, hooks, slash commands, and a template AGENTS.md. Repos sync from this manually — there is no automated sync mechanism.

### Layer 2: `sense-check`
`C:\Users\Ryan\Documents\GitHub\sense-check`

Ryan's general professional brain. Not project-specific — methodology useful regardless of what he's working on. Contains:
- `knowledge/` — a corpus covering service design, facilitation, strategy, communication, AI agents, persuasion, architecture
- A Supabase-backed index of that corpus, updated by a hook (`reindex-on-write.py`) when knowledge files are written in Claude sessions
- A local MCP server named `knowledge-search` with tools `search_knowledge` and `list_knowledge_topics`
- AGENTS.md instructs the agent to call `search_knowledge` before forming any opinion or recommendation
- Additional hooks not in the boilerplate: `check-skills.py` (fires on every user prompt), `context-eval-check.py` (fires before writes to `knowledge/`)
- Additional skills not in the boilerplate: `context-eval`, `knowledge-formatting`, `skill-creator`, `lint-knowledge`

sense-check is itself a boilerplate instance — it has all the Layer 1 content plus the knowledge layer on top.

### Layer 3: Project repos
Each project repo is a boilerplate instance with a customised AGENTS.md for that domain, project-specific references, and project documentation.

**Current repos:**
- `agentic-jira-workflows` — agentic workflows for procurement/PO processes
- `rg-design-system` — design system
- `crp-tool-postmvp` — post-MVP product work

More repos will be added over time. Whatever the solution is, it must scale to an open-ended number of future repos.

---

## What makes sense-check better

The corpus is Ryan's general professional brain — he confirmed it's relevant regardless of which repo he's working in, not sense-check-specific. Other repos have the boilerplate foundation but none of the knowledge layer: no corpus, no search capability, no instruction to use it, and a subset of sense-check's hooks and skills.

The quality difference is real and observable. The cause is understood at a high level. The right architecture for closing the gap is not.

---

## Known constraints

- **Knowledge is read-only from project repos.** Project repos do not contribute to the corpus. Knowledge is only added when Ryan explicitly asks for it.
- **Agent agnostic by default.** Prefer AGENTS.md over CLAUDE.md, repo-local files over agent memory, open formats over proprietary ones.
- **Don't break existing repo customisations.** Project repos have customised AGENTS.md files — trimmed skill tables, project-specific sections — that are load-bearing. Any approach must preserve them.
- **Must scale to future repos** without proportional manual effort per repo.

---

## What's unknown and needs resolving

**The MCP server.** The `knowledge-search` MCP has been used (it appears in sense-check's allowed permissions) but its code is not committed to the repo. The hook that calls it references `mcp-servers/knowledge-search/index.py` relative to the sense-check root, but that directory does not exist on disk. Where the server code lives, how it starts, and whether it's path-dependent on sense-check's directory are all unknown.

**The right architecture.** Nothing has been decided. Open questions include:
- Should the knowledge corpus be centralised (one index, shared from sense-check) or distributed (each repo gets relevant subsets)?
- Should access be via the existing MCP, via direct file reads, or something else?
- What's the right update and governance model as the corpus grows?
- Which of sense-check's additional hooks and skills should become standard equipment for all repos, and which are specific to managing a knowledge corpus?
- How do existing repos get updated without a clean sync path?
- Will search results actually be useful for repos with very different query patterns (e.g., a coding repo vs. a strategy repo)?

---

## Key file paths

```
sense-check:              C:\Users\Ryan\Documents\GitHub\sense-check\
boilerplate:              C:\Users\Ryan\Documents\GitHub\agentic-dev-boilerplate\
global Claude config:     C:\Users\Ryan\.claude\settings.json
agentic-jira-workflows:   C:\Users\Ryan\Documents\GitHub\agentic-jira-workflows\
rg-design-system:         C:\Users\Ryan\Documents\GitHub\rg-design-system\
crp-tool-postmvp:         C:\Users\Ryan\Documents\GitHub\crp-tool-postmvp\
```

---

## What success looks like

Open any repo. Start a session. The AI behaves with the same epistemic quality, reasoning discipline, and access to relevant methodology that characterises sense-check sessions — without special setup, without manual intervention, without it being repo-dependent.
