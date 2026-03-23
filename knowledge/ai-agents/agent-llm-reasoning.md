---
name: agent-llm-reasoning
description: How LLMs work as reasoning engines, context window mechanics, temperature and sampling, how agents use the context window across multi-step tasks, token budgeting — load when designing agent architecture or debugging reasoning failures
type: reference
---

## LLMs as reasoning engines

LLMs are next-token predictors trained on large text corpora. The emergent capabilities from this training include natural language understanding, multi-step reasoning, planning, code generation, tool selection, and summarization.

LLMs cannot access real-time data, guarantee mathematical correctness, persist memory across calls, or act without tools. Agents compensate: tools provide actions and live data; orchestration provides memory and loop control.

## Tokens

The atomic unit of LLM input/output is a token — a chunk of text the model learned to recognize during training.

| Text | Approximate tokens |
|------|--------------------|
| Single common word | 1 |
| "Hello, world!" | 3 |
| 20-line code function | 100–300 |
| One page of English prose | 500–700 |

Token count determines billing (input + output), generation latency, and whether content fits in the context window.

## Context window

The context window is the total number of tokens the model can process in a single call — its entire working memory for that call.

| Model | Context window |
|-------|---------------|
| Gemini 2.5 Pro | 1,000,000 tokens |
| Gemini 2.0 Flash | 1,000,000 tokens |
| Claude 3.5 Sonnet | 200,000 tokens |
| GPT-4o | 128,000 tokens |

What occupies the context window during an agent call:

- System instructions: ~200–500 tokens
- Tool definitions: ~500–2,000 tokens
- Conversation history: variable
- Prior tool calls and results: variable (grows fast)
- Current user message: variable

## Context window growth across multi-step tasks

Each step in an agent loop appends tool calls and results to the context. A 5-step workflow can accumulate thousands of tokens. If the context window is exhausted mid-task, earlier information is lost.

Strategies to manage context across steps:

- Summarize intermediate results rather than retaining raw tool output
- Truncate long tool responses to the relevant portion
- Use models with large context windows for complex multi-step tasks
- Implement a sliding window that drops older, lower-relevance context

## Attention and prompt placement

The attention mechanism assigns different weights to different parts of the context when deciding what token to generate next. Models attend more strongly to the beginning and end of the context.

Critical instructions belong in the system prompt (beginning) or adjacent to the user query (end). Instructions buried in the middle are less reliably followed.

## Temperature

Temperature controls the randomness of token sampling from the model's probability distribution.

| Temperature | Behavior |
|-------------|----------|
| 0 | Near-deterministic — always selects highest-probability token |
| 0.1–0.3 | Focused, consistent, low variance |
| 0.5–0.7 | Moderate variation |
| 0.7–1.0 | Creative, more varied output |
| > 1.0 | Increasingly unpredictable |

## Temperature by agent task type

| Task | Recommended range | Reason |
|------|-------------------|--------|
| Tool selection | 0–0.2 | Must be deterministic and correct |
| Data extraction | 0 | Exact output, no creativity needed |
| Code generation | 0–0.3 | Correctness over variety |
| Planning | 0.2–0.5 | Some flexibility aids exploration |
| Creative writing | 0.7–1.0 | Variety and originality valued |
| Brainstorming | 0.8–1.0 | Diverse ideas required |

Default for production agents: 0–0.3. High temperature causes inconsistent tool selection and unpredictable control flow.

## Top-K and Top-P sampling

Top-K: restricts sampling to the K most probable tokens. Top-P (nucleus sampling): restricts sampling to the smallest set of tokens whose cumulative probability reaches P.

These parameters are secondary levers. Temperature is the primary control for agent behavior. Model defaults for Top-K and Top-P are usually acceptable; temperature requires deliberate tuning per task type.

## Token budgeting

Token budget = context window size minus fixed overhead (system prompt + tool definitions). The remaining budget is available for conversation history, tool results, and the current message.

Token budget discipline:
- Keep tool descriptions concise — verbose schemas consume budget on every call
- Summarize rather than accumulate tool results
- Monitor total context size in agentic loops; truncate or summarize when approaching limits
- Use lighter models for high-frequency steps to reduce per-call cost

## System prompt ordering rule

Place content in this order for maximum reliability:

1. Most critical rules (identity, safety constraints) — beginning
2. Tool usage guidelines
3. Output format
4. Examples
5. Edge case handling
6. Restatement of most critical rules — end

This structure exploits primacy and recency effects in attention.
