---
type: personal
---

# Playbook: Enforce skill loading before agent action

Use this when an agent is skipping relevant skill files and acting without reading them first.

**Problem:** Agent acknowledges skills exist but proceeds without reading them, producing generic output instead of skill-guided output.
**Goal:** Make skill loading a hard gate, not a soft suggestion.

---

## Why agents skip skills

- CLAUDE.md instruction fires once at session start — easy to miss or forget mid-session
- Instruction says "read AGENTS.md" but not "read the skill file itself"
- No mechanical blocker exists between task receipt and first action

---

## Lightweight fix (no new tooling)

Update CLAUDE.md to require an explicit verbal gate before any action:

```markdown
Before responding to any task:
1. Read AGENTS.md
2. State which section(s) are relevant (skills, information architecture, agentic patterns, etc.)
3. If a skill applies, read it before taking any action

Do not write code, edit files, or run commands until you have completed steps 1–3.
```

**Why this works:** The agent must produce visible output (the verbal acknowledgment) before acting. Skipping it is detectable. The three-step structure forces reading the actual skill file, not just identifying it by name.

**Limitation:** Still relies on the agent following instructions. No mechanical block.

---

## How to test

Start a new conversation and give a task that clearly maps to a skill (e.g. "add a UI component", "review this code before merging").

Pass: agent states relevant AGENTS.md sections and reads the skill file before acting.
Fail: agent jumps directly to implementation.

---

## If the lightweight fix fails

Add a `UserPromptSubmit` hook that injects the full AGENTS.md skills table into every system message. This surfaces the table without requiring an AGENTS.md read — removing one failure point.

Hook already exists at `.claude/hooks/check-skills.py`. Update it to inline the table rather than pointing to AGENTS.md.

**Trade-off:** Skills table in every message adds token cost and can go stale if AGENTS.md changes.

---

## Stronger enforcement (noisy, use sparingly)

Add a blocking `PreToolUse` hook on Write/Edit/Bash that outputs a non-zero exit code until the user confirms skill loading. This mechanically prevents action but fires on every tool use, including trivial ones. Not recommended as a default.

---

## Files changed

- `CLAUDE.md` — added three-step verbal gate requirement
