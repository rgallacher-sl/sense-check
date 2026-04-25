---
name: instruction-persistence-across-turns
description: How AI instruction-following actually works across a long conversation — why early instructions decay, and when to reprompt vs rely on context
type: playbook
---

# Instruction Persistence Across Turns

## The mechanism

The model doesn't store instructions the way a human does. Every time you send a message, the model receives the full conversation history as a single flat token sequence — your original instruction, every exchange since, and your new message. It re-reads everything, every turn.

So technically, the instruction is always present. But "present in context" is not the same as "actively applied."

---

## Why early instructions decay

**Attention decay.** As the conversation grows longer, earlier instructions compete with everything that came after them. An instruction buried 20 messages ago gets weaker attention than what you just said. This is the "lost in the middle" effect — documented behaviour, not a quirk.

The model will answer your new question in the most direct, obvious way unless something actively triggers the earlier frame. It won't spontaneously re-apply a creative method, a thinking lens, or a particular reasoning mode just because you used it earlier.

---

## What triggers re-application

| Signal | Effect |
|--------|--------|
| New message explicitly echoes the frame | Reliable — "same creative approach as before" reactivates it |
| Instruction placed in system prompt | High weight, processed before user input — most persistent location |
| Critical instruction restated at start AND end of system prompt | Exploits primacy + recency simultaneously |
| Short conversation (under ~8K tokens) | Less decay — earlier content still in strong attention range |

## What doesn't trigger it reliably

| Assumption | Why it fails |
|------------|--------------|
| "We said that earlier so it'll persist" | Attention decays with distance — no guarantee |
| Feeding in new requirements without re-invoking the frame | Model answers directly; early framing is competing against everything else |
| Long conversation, instruction mid-thread | May land in the attention dead zone — treated as settled background, not active directive |

---

## The practical rule

**If a thinking mode matters, either:**
1. Put it in the system prompt (persistent, high weight), or
2. Re-invoke it explicitly when the context shifts

Reprompting isn't a failure — it's how the mechanism actually works. Treat each major new input as a potential reset unless you carry the frame forward explicitly.

---

## Applied example

> "Apply thinking lenses to this problem." → several exchanges → "Here are the requirements."

What the model does: answers the requirements question directly, probably without re-running the lens pass. The earlier instruction is visible in context but no longer the recency anchor.

What to do instead: "Here are the requirements — apply the same thinking lenses as before and give me a creativity pass."

Or, if this pattern repeats across a whole session: put the instruction in the system prompt so it governs every response without re-prompting.

---

## Related playbooks

- [prompt-quality-mechanics.md](prompt-quality-mechanics.md) — primacy/recency effects, "lost in the middle," system prompt weighting
- [communicating-intent-to-ai.md](communicating-intent-to-ai.md) — how to frame instructions so they're followed
