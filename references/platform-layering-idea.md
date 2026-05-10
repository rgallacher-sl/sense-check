---
status: idea — not a decision, revisit when ready
---

# Platform Layering Model (idea)

## The problem

Project repos (e.g. agentic-jira-workflows) need:
- Project-specific context without polluting sense-check
- Access to sense-check's knowledge, skills, and methodology
- The nuanced conditional behaviour in sense-check's AGENTS.md — not a dumbed-down copy

Current model: every repo is a standalone island. Skills are copied from the boilerplate, knowledge is not accessible cross-repo, and instructions cannot be inherited.

## What the right model looks like

**Knowledge layer** — solvable now. The search_knowledge MCP tool, registered in each project repo's settings, lets the agent query sense-check's knowledge base at runtime. No duplication, no drift.

**Skills layer** — partially solvable. Symlink or reference by path rather than copy. Boilerplate already provides the source.

**Instructions and behaviour layer** — the hard part. Agents have no inheritance. Nuanced conditionals in AGENTS.md cannot be shared without copy (drift risk) or reference (nuance lost). Options: accept that full methodology behaviour is sense-check-only; or design a minimal shared instruction layer that project repos can safely embed.

## The framing

Sense-check wants to be a **platform** — shared knowledge, shared skills, shared methodology — that project repos sit on top of. The current tooling (AGENTS.md per repo, no cross-repo context protocol) does not support this cleanly.

## What this would require to solve properly

- A decision on the layering model (what is shared vs project-specific)
- A mechanism for shared knowledge access (MCP — likely already exists)
- A minimal canonical instruction set safe to embed in any project repo without the full sense-check nuance
- A convention for project repos to declare their dependency on sense-check

## Status

Open idea. Not designed, not decided. Raised during agentic-jira-workflows strategic rethink (2026-05-08).
