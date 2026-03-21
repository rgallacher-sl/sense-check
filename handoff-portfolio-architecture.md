# Portfolio Architecture Handoff

## Context

Ryan has a design system repo (`rg-design-system`) that uses a `session-story.py` hook to automatically journal every Claude session into `project-story/YYYY-MM-DD.md`. Each entry captures: what was asked, key decisions and reasoning, measurable results, complications/pivots, and files changed.

The goal is to build an architecture that connects this (and other project repos) to a portfolio site (`ryan-gallacher-portfolio`, not yet created), where each project has a curated story that can be staged before going public.

---

## Architecture Overview

### Two-layer model

**Layer 1 — Raw capture (already exists)**
Each project repo has a `project-story/` directory. The `session-story.py` hook appends a structured entry after every session where files were changed. This is raw material — unfiltered, auto-generated, not meant for public consumption.

**Layer 2 — Portfolio brief (to be built)**
Each project repo gets a `portfolio-brief.md` — a curated, human-edited file with a fixed schema. This is the interface between the project and the portfolio. AI can draft it from `project-story/`, human has final say on what goes in.

---

## portfolio-brief.md Schema

Lives at the root of each project repo. Fixed frontmatter + fixed section headings — the portfolio project reads against this contract.

```markdown
---
title: rg-design-system
description: A one-line summary for cards/previews
status: in-progress | complete
visibility: draft | staging | live
tags: [design-system, react, tokens]
started: 2026-01
---

## The Problem
What was the core challenge or need that prompted this project?

## My Role
What Ryan owned, scope, constraints, team context if any.

## Approach
Key decisions and reasoning — pulled selectively from project-story/.
Not exhaustive — just what shaped the outcome.

## Results
Measurable or qualitative outcomes. Numbers where possible.

## What I'd Do Differently
Honest reflection. Optional but valuable.
```

**Visibility field controls the staging gate:**
- `draft` — exists in project repo only, never synced to portfolio
- `staging` — synced to portfolio, visible on preview/staging URL only
- `live` — visible on production

Ryan edits this one field to promote a piece through the pipeline.

---

## Portfolio Repo Structure

```
ryan-gallacher-portfolio/
  content/
    rg-design-system.md       ← synced copy of portfolio-brief.md
    sense-check.md
    crp-tool.md
  scripts/
    sync-briefs.js            ← pulls briefs from each project repo
  src/                        ← site code (Next.js / Astro / TBD)
```

`content/` receives copies of each project's brief. The portfolio build filters on `visibility`. The project repo is always the source of truth — edits happen there, then synced.

---

## Sync Script

A script in the portfolio repo that:
1. Has a config list of project repo paths and their names
2. Reads each `portfolio-brief.md`
3. Skips `visibility: draft`
4. Copies the rest into `content/<project-name>.md`

Run manually before a deploy, or as a pre-build step.

---

## Staging Gate (Vercel/Netlify)

- Production build → renders only `visibility: live`
- Preview build → renders `visibility: staging` and `live`
- Controlled by a single env var e.g. `SHOW_STAGING=true`

---

## Synthesis Workflow (AI-assisted drafting)

When a project has accumulated enough session journals, an agent task (not a hook — this is intentional, not automatic) should:

1. Read all `project-story/*.md` entries
2. Extract: early user prompts → **The Problem**, decisions → **Approach**, metric sentences → **Results**
3. Write a draft `portfolio-brief.md` with `visibility: draft`
4. Ryan reviews, trims, edits, then promotes visibility when ready

This is the bridge between the raw audit trail and the curated portfolio piece.

---

## End-to-End Workflow

```
1. Build the project (sessions auto-journal to project-story/)
2. When ready to write up: run agent task to draft portfolio-brief.md
3. Review and edit the brief — trim decisions, sharpen results, write reflection
4. Set visibility: staging
5. Run sync script → brief appears in portfolio content/
6. Review on preview URL
7. Set visibility: live → sync again → ships to production
```

---

## What Doesn't Exist Yet

- `portfolio-brief.md` files in each project repo
- `ryan-gallacher-portfolio` repo (not yet created)
- Sync script
- Agent task for drafting briefs from session journals
- Portfolio site itself (tech stack TBD)

---

## Open Questions

- Portfolio tech stack: Next.js, Astro, something else?
- Should the sync script be in the portfolio repo or a shared script?
- Should `content/` be committed to the portfolio repo or gitignored and always regenerated?
- Does Ryan want a single `portfolio-brief.md` per project, or could a project have multiple case study angles?
