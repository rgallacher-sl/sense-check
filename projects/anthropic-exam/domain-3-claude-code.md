# Domain 3: Claude Code Configuration & Workflows

**Weight: 20% of exam.**

---

## Task 3.1 — CLAUDE.md hierarchy

**Know the three levels:**

| Level | Location | Scope |
|---|---|---|
| User | `~/.claude/CLAUDE.md` | This user only — NOT version controlled |
| Project | `.claude/CLAUDE.md` or root `CLAUDE.md` | All team members via version control |
| Directory | Subdirectory `CLAUDE.md` files | Files in that directory and below |

- `@import` syntax: reference external files to keep CLAUDE.md modular (e.g., import specific standards files per package)
- `.claude/rules/` directory: organise topic-specific rule files as alternative to monolithic CLAUDE.md
- `/memory` command: verify which memory files are loaded; diagnose inconsistent behaviour across sessions

**Skills:**
- Diagnose config hierarchy issues (e.g., new team member not getting instructions because they're in user-level `~/.claude/CLAUDE.md` instead of project-level)
- Use `@import` to include relevant standards per package
- Split large CLAUDE.md into focused files: `testing.md`, `api-conventions.md`, `deployment.md` in `.claude/rules/`

---

## Task 3.2 — Custom slash commands and skills

**Know:**

| Type | Location | Scope |
|---|---|---|
| Project commands | `.claude/commands/` | All developers via version control |
| Personal commands | `~/.claude/commands/` | This user only |
| Project skills | `.claude/skills/<name>/SKILL.md` | All developers via version control |
| Personal skills | `~/.claude/skills/` | This user only |

**SKILL.md frontmatter options:**
- `context: fork` — runs skill in isolated sub-agent context, preventing skill output from polluting main conversation
- `allowed-tools` — restricts tool access during skill execution
- `argument-hint` — prompts developer for required parameters when invoked without arguments

**Difference: skills vs CLAUDE.md:**
- **Skills**: on-demand invocation for task-specific workflows
- **CLAUDE.md**: always-loaded universal standards

**Skills:**
- Create project-scoped slash commands in `.claude/commands/` for team-wide availability
- Use `context: fork` for verbose skills (codebase analysis, brainstorming alternatives) to avoid polluting main session
- `allowed-tools` restricts e.g., to file write operations only, preventing destructive actions
- `argument-hint` ensures developers are prompted for required parameters
- Personal variants: `~/.claude/skills/` with different names to avoid affecting teammates

---

## Task 3.3 — Path-specific rules

**Know:**
- `.claude/rules/` files with YAML frontmatter `paths` field containing glob patterns
- Path-scoped rules load **only** when editing matching files → reduces irrelevant context and token usage
- Advantage over directory-level CLAUDE.md: works for files spread across multiple directories (e.g., test files throughout codebase)

**Skills:**
- Create `.claude/rules/` files with frontmatter:
  ```yaml
  paths: ["terraform/**/*"]
  ```
- Use glob patterns for file-type conventions regardless of location:
  ```yaml
  paths: ["**/*.test.tsx"]
  ```
- Choose path-specific rules over subdirectory CLAUDE.md when conventions must apply to files spread across the codebase

---

## Task 3.4 — Plan mode vs direct execution

**Know:**
- **Plan mode**: complex tasks with large-scale changes, multiple valid approaches, architectural decisions, multi-file modifications
- **Direct execution**: simple, well-scoped changes (single file, clear scope)
- Plan mode = safe exploration before committing to changes, preventing costly rework
- **Explore subagent**: isolates verbose discovery output, returns summaries to preserve main conversation context

**Skills:**

| Use plan mode for | Use direct execution for |
|---|---|
| Microservice restructuring | Single-file bug fix with clear stack trace |
| Library migrations affecting 45+ files | Adding a date validation conditional |
| Choosing between integration approaches with different infrastructure requirements | Small well-understood changes |

- Use Explore subagent for verbose discovery phases to prevent context window exhaustion
- Combine: plan mode for investigation, direct execution for implementation

---

## Task 3.5 — Iterative refinement

**Know:**
- Concrete input/output examples: most effective way to communicate expected transformations when prose descriptions produce inconsistent results
- Test-driven iteration: write tests first → share test failures to guide progressive improvement
- Interview pattern: have Claude ask questions to surface considerations before implementing
- When multiple issues interact: provide all in one message. When independent: fix sequentially

**Skills:**
- Provide 2-3 concrete input/output examples when natural language produces inconsistent results
- Write test suites covering behaviour, edge cases, and performance before implementation
- Use interview pattern to surface design considerations (cache invalidation strategies, failure modes) before implementing in unfamiliar domains
- Provide specific test cases with example input + expected output for edge case handling
- Interacting issues → single detailed message; independent issues → sequential iteration

---

## Task 3.6 — CI/CD integration

**Know:**
- `-p` / `--print` flag: runs Claude Code in **non-interactive mode** (required in automated pipelines)
- `--output-format json` + `--json-schema`: structured output for CI contexts
- CLAUDE.md provides project context (testing standards, fixture conventions, review criteria) to CI-invoked Claude Code
- **Session context isolation**: the same Claude session that generated code is less effective at reviewing its own changes — use an independent review instance

**Skills:**
- Run Claude Code in CI with `-p` flag to prevent interactive input hangs
- Use `--output-format json` + `--json-schema` to produce machine-parseable findings for automated posting as inline PR comments
- Include prior review findings in context when re-running after new commits; instruct Claude to report only new or still-unaddressed issues (avoid duplicate comments)
- Provide existing test files in context so test generation doesn't suggest duplicate scenarios
- Document testing standards, valuable test criteria, and available fixtures in CLAUDE.md

---

## Key decision rules

| Situation | Answer |
|---|---|
| Team instructions not reaching new developer | Check if instructions are in user-level vs project-level CLAUDE.md |
| Conventions for test files spread throughout codebase | `.claude/rules/` with glob pattern, not subdirectory CLAUDE.md |
| Skill produces verbose output | `context: fork` to isolate from main session |
| Running Claude Code in CI | `-p` flag |
| Structured output from CI | `--output-format json --json-schema` |
| Complex architectural task | Plan mode |
| Simple single-file change | Direct execution |
| Commands shared with whole team | `.claude/commands/` in repo |
| Personal commands only | `~/.claude/commands/` |
