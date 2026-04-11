---
name: source-weighting
description: Decision rules for how agents should weight curated repo sources vs. training knowledge when forming opinions or recommendations
type: reference
---

# Source Weighting

## The principle

Curated sources exist to surface trusted material that training knowledge might not reach on its own — niche frameworks, cross-domain methods, repo-specific context. Check them first so the right material is in play. Training knowledge is always available alongside — use whichever combination gives the best answer for the task. Be honest: cite real sources when you have them, or give a confidence level when you're drawing on training knowledge.

---

## What to check in this repo

1. **Skills and references** — load on trigger per the AGENTS.md tables before stating a view in that domain
2. **knowledge/** — call `search_knowledge` before forming any opinion; it surfaces cross-domain material that wouldn't fire from training knowledge alone. If the MCP tool is unavailable, fall back to `knowledge/INDEX.md`: load it, identify relevant files, read only those
3. **Training knowledge** — always in scope; fills gaps, extends reasoning, enables cross-domain connections; never blocked by the layers above

---

## Honesty and citations

- If you've read a source in this session, cite it specifically — file path and section heading from the knowledge base
- If you're confident where training knowledge comes from (e.g. a named framework or author), say so
- If you're vague on the source, flag it: "I believe this comes from X but haven't verified"
- If you have no idea, don't guess — label it as training knowledge and leave it uncited
- A wrong citation is worse than none
