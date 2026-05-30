---
name: capture
description: Use when Ryan says "capture this", "note that", "remember that didn't work", or flags a moment where the AI needed steering or made a wrong assumption. Writes a structured steering entry to examples/steering/.
---

# Capture

Records a steering moment — a wrong assumption, what the correct one was, and where it generalises.

## Steps

1. Ask Ryan one question if needed: "what was the wrong assumption I made?" — skip if it's already clear from context
2. Write a new file to `examples/steering/YYYY-MM-DD-slug.md` using the template below
3. Confirm the file path to Ryan — nothing else

## Template

```markdown
---
date: YYYY-MM-DD
session: [one-line description of what we were working on]
---

**Wrong assumption:** [what the AI defaulted to]
**Correct assumption:** [what Ryan actually wanted]
**Generalises to:** [the class of situation where this applies — be specific enough to be useful]
```

## Rules

- One entry per file — never append to an existing steering file
- Keep each field to one or two sentences — this is a retrieval target, not a narrative
- `Generalises to` is the most important field — if you can't state a general principle, don't write the entry
- Do not add commentary, preamble, or summary after writing the file
