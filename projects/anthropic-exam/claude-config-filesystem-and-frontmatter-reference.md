# Claude config: filesystem layout & frontmatter reference

**Source:** Robert Pilling's CCA-F exam prep notes (shared 2026-06-22). Only the parts *not* already covered by the existing corpus are kept here — the domain 1–5 content is covered (more sharply) by [course-tips-and-gotchas.md](course-tips-and-gotchas.md), [cheat-sheet.md](cheat-sheet.md), and [domain-1](domain-1-agentic-architecture.md)–[domain-5](domain-5-context-management.md). This file captures the **technical reference** bits worth memorising for the exam.

---

## `.claude` filesystem layout

Local/personal preferences live in `~`; repo/project preferences live in the repo (same mental model as git or unix dotfiles).

```
~/
    .claude.json            # app state & UI prefs (personal MCP servers, /config, etc.)
    .claude/
        CLAUDE.md           # global instructions, loaded always
        settings.json       # personal settings (perms, hooks, env, etc.)
        keybindings.json    # /keybindings
        themes/*            # colourschemes
        projects/
            $project/memory/
                MEMORY.md   # toggle with /memory. Indexed and loaded each session.
                            #   First 200 lines OR 25KB (whichever comes first) is loaded.
                            #   Claude writes it itself.
                $topic.md   # read on demand; split out from MEMORY.md
        rules/              # see global docs
        skills/
            $skill/SKILL.md # invoked with /$skill
        commands/
            $command/COMMAND.md   # like skills but no supporting files
        output-styles/
        agents/
        workflows/
        agent-memory/
        plugins/            # cloned marketplaces, plugins, etc.

project/
    CLAUDE.md               # project instructions (can exist at any level of the hierarchy)
    .mcp.json               # [project only] project-scoped MCP servers; ${ENV_VAR} expanded
    .worktreeinclude        # [project only] gitignore'd files to copy into new worktrees (e.g. .env)
    .claude/
        settings.json       # permissions, hooks, statusLine, model, env, outputStyle
        settings.local.json # [project only] personal, local — DO NOT COMMIT
        rules/
            $rule.md        # loaded when its `paths:` frontmatter matches
        skills/
            $skill/
                SKILL.md    # invocable by Claude or user (/$skill $args)
                checklist.md
        commands/
            $command.md     # single-file skill ($ARGUMENTS / $0 / $1 ...); skills override
        output-styles/
            $topic.md       # /config → outputStyle := $topic
        agents/
            $agent.md       # fresh context window; `tools:` frontmatter; selectable with @
        workflows/
            $workflow.js    # called by Claude; spawns and coordinates subagents
        agent-memory/
            $agent/MEMORY.md
```

Key facts:
- `MEMORY.md`: first **200 lines or 25KB** (whichever first) is loaded each session; Claude maintains it.
- `.mcp.json` is **project-only and committed**; personal MCP servers go in `~/.claude.json`. `${ENV_VAR}` is expanded.
- `settings.local.json` is personal/local — never commit.
- Project config takes precedence over `~` config for skills/commands of the same name.

---

## Skill frontmatter (full field list)

```yaml
---
name: ...
description: ...
when_to_use: ...
argument-hint: <branch-or-path>   # shown during /-autocomplete
parallel: true
arguments: [a b c]                # $0 → $a, $1 → $b, ... (substituted in the markdown)
disable-model-invocation: true    # Claude can't auto-invoke; user-only
user-invocable: true              # set false to hide from the /-menu
allowed-tools: ...
disallowed-tools: ...
model: ...
effort: ...
context: fork                     # `fork` runs the skill in an isolated subagent
hooks: ...                        # scope hooks to this skill's lifecycle
paths: ...                        # limit when this skill activates
shell: sh                         # interpreter for !`command` and ```!...``` blocks
---
```

Invocation: `/abc "hi there" you` runs `abc/SKILL.md` (project takes precedence over `~`), with `$ARGUMENTS = ["hi there", "you"]` (shell-style parsing).

## Agent frontmatter

```yaml
---
name: xyz
description: ...
tools: Read, Grep, Glob
memory: project     # dedicated dir in .claude/agent-memory/
memory: local       # → .claude/agent-memory-local/
---
```

---

## Other technical points worth memorising

- **Tool differences:** Glob matches files **by name/path** (`*`, `**/`); Grep matches **file contents** (regex). Traverse a codebase Grep → Read (read only the hits, not the whole tree); Grep for a function's exported name, then Grep usages.
- **CLI args to know:** `-p` / `--print` (headless/non-interactive), `--append-system-prompt` vs `--system-prompt`, `--output-format json`, `--json-schema <path>`, `--allowedTools`.
- **Cache:** know how cache breakpoints and expiration interact with overnight batch jobs.
- **Possible exam topics not always in domain notes:** model families (Haiku/Sonnet/Opus tradeoffs, context windows, pricing tiers); Constitutional AI (*Constitutional AI: Harmlessness from AI Feedback* — was NOT on the 2026-05 sitting); JSON schema for tool definitions and how Claude decides when to call a tool; prompt-engineering anti-patterns and how they cause poor output.
