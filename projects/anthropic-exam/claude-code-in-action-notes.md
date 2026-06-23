# Claude Code in Action — Course Notes

---

## What is a Coding Assistant?

A coding assistant uses a language model to write code and complete development tasks. The core loop: receive a task → gather context (read files, understand codebase) → formulate a plan → take action (edit files, run tests).

Language models only process text — they can't directly read files or run commands. **Tool use** bridges this gap: the model outputs a formatted action request, the assistant executes it, and results are sent back.

Claude's advantage: superior tool use — better at understanding what tools do and combining them for complex tasks, without sending your codebase to external servers.

---

## Adding Context

**`/init`** — analyzes your codebase and creates a `CLAUDE.md` file included in every request.

Three `CLAUDE.md` scopes:

| Scope | Description |
|---|---|
| **Project level** | Shared with team, committed to source control |
| **Local level** | Personal instructions, not committed |
| **Machine level** | Global, applies to all projects |

- **`#` symbol** — edits `CLAUDE.md` intelligently with natural language (memory mode)
- **`@` symbol** — mention specific files to include targeted context instead of letting Claude search

Rule: provide just enough relevant context. Too much irrelevant info degrades performance.

---

## Making Changes

- **Screenshot paste** — `Control-V` (not `Cmd-V`) pastes screenshots so Claude can see UI context
- **Plan Mode** — `Shift+Tab` twice. Claude researches more files and creates a detailed plan before acting. Best for **breadth** — multi-step tasks spanning the codebase.
- **Thinking Mode** — triggered by phrases like "Ultra think". Gives Claude an extended reasoning budget. Best for **depth** — tricky logic or debugging specific issues.
- Both modes consume additional tokens. They can be combined for complex tasks.

---

## Controlling Context

| Tool | What it does |
|------|-------------|
| **Escape** | Stops Claude mid-response to redirect |
| **Escape + `#`** | Stop Claude, add a memory to prevent repeated mistakes |
| **Double Escape** | Rewinds the conversation — jump back to an earlier message |
| **`/compact`** | Summarizes conversation history while preserving Claude's learned task knowledge |
| **`/clear`** | Deletes entire conversation history for a fresh start |

---

## Custom Commands

Commands live in `.claude/commands/`. The filename becomes the command name — `audit.md` creates `/audit`. Restart Claude Code after creating a command.

- Commands are markdown files with instructions for Claude to execute
- Use `$arguments` as a placeholder for runtime parameters
- Activated with `/commandname [optional args]`
- Can be project-scoped (`.claude/commands/`) or personal (`~/.claude/commands/`)

---

## Extending with MCP Servers

MCP servers add capabilities beyond code editing (e.g., browser control via Playwright).

```
claude mcp add [name] [start-command]
```

Auto-approve tool use by adding `MCP__[servername]` to `settings.local.json` allow array.

Practical example: Claude used Playwright to navigate localhost:3000, analyse styling, then automatically update generation prompts based on visual feedback — automated prompt refinement loop.

---

## GitHub Integration

Run `/install GitHub app` to set up. Two default actions are added:

1. **Mention support** — tag `@Claude` in issues/PRs to assign tasks
2. **PR review** — automatic code review on new pull requests

Actions are customizable via `.github/workflows/`. MCP servers can be integrated. All permissions must be explicitly listed — no shortcuts.

Example: integrated Playwright MCP server, dev server spun up before Claude runs, Claude visits app in browser, tests functionality, creates checklists.

---

## Hooks

Hooks run commands before or after Claude executes tools.

| Type | When | Can block? |
|------|------|-----------|
| **Pre-tool use** | Before tool execution | Yes (exit code 2) |
| **Post-tool use** | After tool execution | No |

**Hook data:** Hooks receive a JSON object via stdin with `tool_name` and input parameters.

**Exit codes:**
- `0` — allow the tool call
- `2` — block it (pre-tool use only); stderr output becomes feedback to Claude

**Config location:** Claude settings file (global/project/personal), with a matcher and a command.

### Implementing a hook (example: block `.env` reads)

Config in `.claude/settings.local.json`:
```json
{
  "preToolUse": [
    {
      "matcher": "read|grep",
      "command": "node ./hooks/read_hook.js"
    }
  ]
}
```

Hook script receives JSON via stdin: `session_id`, `tool_name`, `tool_input` (with `path`).

```js
// read_hook.js
const data = JSON.parse(await readStdin());
if (data.tool_input?.path?.includes('.env')) {
  console.error('Blocked: cannot read .env file');
  process.exit(2);
}
process.exit(0);
```

Must restart Claude Code after hook changes.

### Two high-value hooks

**TypeScript type checker (post-tool-use)**
- Runs `tsc --no-emit` after TS file edits
- Claude receives type errors and fixes call sites automatically
- Works for any typed language; use tests for untyped languages

**Duplicate code prevention (post-tool-use)**
- Monitors a watched directory (e.g., `queries/`)
- Launches a separate Claude SDK instance to compare new code against existing code
- Exits with code 2 + feedback if a duplicate is found
- Trade-off: extra time/cost vs. a cleaner codebase
- Recommendation: only watch critical directories

---

## The Claude Code SDK

Programmatic interface (CLI, TypeScript, Python) for integrating Claude Code into larger pipelines.

- Same tools as the terminal version
- **Default permissions: read-only** (files, directories, grep)
- **Write permissions** must be explicitly enabled via `options.allowTools` (e.g., `"edit"`)
- Output is the raw message-by-message conversation; the final message is Claude's response

Best suited for: helper commands, scripts, and hooks within existing projects. Shows raw conversation between local Claude Code and the language model.

---

## Key principles

- Claude Code is extensible — tool use quality directly impacts effectiveness
- Context management is critical — too much irrelevant info decreases performance
- Hooks create automated feedback loops that catch Claude Code weaknesses (type errors, code duplication)
- MCP servers enable complex multi-step workflows involving external systems
- Plan Mode = breadth; Thinking Mode = depth; combine for complex tasks
