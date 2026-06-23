# CCA-F Cheat Sheet
*Source: preporato.com/blog/claude-certified-architect-cheat-sheet-2026 — captured 2026-06-11*

## Core Exam Structure
- **Duration:** 120 minutes for 60 multiple-choice questions
- **Passing Score:** 720/1000
- **Scenario Format:** Choose 4 of 6 scenario-based sections
- **Exam Fee:** $99 USD with proctoring

## The Golden Rule
**Programmatic enforcement > prompt-based guidance.**

Solutions using hooks, gates, and schema validation consistently outrank those relying on prompts alone. This principle underlies the majority of correct answers across all five domains.

---

## Domain Breakdown & Weights

### Domain 1: Agentic Architecture (27%)
- Agentic loops terminate on `stop_reason = "end_turn"`, continue on `"tool_use"`
- Hub-and-spoke isolates subagent contexts; coordinators explicitly pass relevant findings
- Escalate on ambiguity or policy conflicts — never on frustration or low confidence scores
- Token budgets require programmatic hard stops at 100%, not self-termination

### Domain 2: Tool Design & MCP (18%)
- Tool descriptions (not names) drive selection accuracy
- Optimal range: 4–5 tools per agent; 18+ tools degrades performance significantly
- `tool_choice` with specific schema enforces structured output; `"auto"` allows flexibility
- Environment variables in `.mcp.json` prevent secret exposure

### Domain 3: Claude Code Configuration (20%)
- `.claude/CLAUDE.md` is project-level and version-controlled; `~/.claude/CLAUDE.md` is personal only
- Hooks in `settings.json` programmatically enforce compliance (`preToolUse`, `postToolUse`, `preCommit`)
- `-p` flag enables CI/CD headless mode; `--output-format json` for machine parsing
- Skills use `context: fork` for isolated execution

### Domain 4: Prompt Engineering (20%)
- Explicit criteria outperform vague guidance; testable thresholds replace sentiment-based decisions
- Few-shot examples teach format and reasoning — not tool ordering (requires programmatic gates)
- Schemas with nullable fields and `"unclear"` enums handle missing/ambiguous data gracefully
- Batch API provides 50% savings but no SLA; use for overnight processing, not user-blocking workflows

### Domain 5: Context Management (15%)
- Lost-in-the-middle effect requires extracting key facts to prompt beginning or splitting into focused passes
- Structured error responses enable recovery; silent empty results prevent retry attempts
- Stratified sampling by document type and field catches per-category failures masked by aggregate metrics
- Crash recovery uses manifest files with checkpoint state for resumption

---

## 7 Critical Anti-Patterns

| Anti-Pattern | Problem | Solution |
|---|---|---|
| Few-shot for tool ordering | Probabilistic, not enforced | Hooks or workflow gates |
| Confidence scores for escalation | Poorly calibrated | Deterministic policy thresholds |
| Batch API for user-facing workflows | No SLA (up to 24h delay) | Real-time API with streaming |
| Bigger context window | Doesn't fix lost-in-the-middle | Per-file focused passes |
| Silent empty results | Blocks recovery attempts | Structured error context + alternatives |
| All tools to all agents | 18+ tools degrade accuracy | Scope 4–5 tools per agent |
| Prompt-only JSON enforcement | Syntax errors still occur | Schema validation + retry loops |

---

## 5 Mental Models for Answer Evaluation

1. **Determinism Test:** Does this fail silently? → Needs programmatic enforcement.
2. **Isolation Principle:** Does every subagent need all this context? → Scope it down.
3. **Recovery Question:** Can the system self-recover at 3 AM? → Add error context and checkpoints.
4. **Attention Budget:** Is critical info buried in the middle? → Extract to beginning or split passes.
5. **Calibration Check:** Relying on Claude's self-assessment? → Replace with external validation.

---

## Configuration Quick Reference

### CLAUDE.md Hierarchy
| Level | Location | Scope |
|---|---|---|
| User-level | `~/.claude/CLAUDE.md` | Personal, not shared |
| Project-level | `.claude/CLAUDE.md` | Team standards, version-controlled |
| Directory-level | `subdirectory/CLAUDE.md` | Scoped rules for specific folders |

### Hooks (deterministic enforcement)
```
preToolUse:  Block dangerous operations before execution
postToolUse: Run linters or validation after tools complete
preCommit:   Enforce tests or secret scanning before git commits
```

---

## Critical Distinctions

| Concept A | Concept B | Differentiator |
|---|---|---|
| `stop_reason: end_turn` | `stop_reason: tool_use` | Done vs. continue loop |
| `tool_choice: any` | `tool_choice: auto` | Must call tool vs. may return text |
| Syntax errors | Semantic errors | Schema fixes first; human reviews second |
| Batch API | Real-time API | 50% cheaper, 24h vs. instant SLA |
| Hooks | CLAUDE.md | Deterministic vs. probabilistic |
| Stratified sampling | Random sampling | Per-type performance vs. aggregate masking |

---

## Exam Day Strategy

- **Minutes 0–10:** Review all 6 scenarios; choose your 4 strongest
- **Minutes 10–90:** Work scenarios (≤20 minutes each)
- **Minutes 90–110:** Standalone questions
- **Minutes 110–120:** Flag review only

**Watch for traps:** "Update the system prompt" answers, "increase context window" solutions, and confidence-score-based escalations are typically wrong when alternatives exist.
