---
type: personal
---

# Playbook: Set up portfolio case study capture for a project

Use this when starting a new project (or retrofitting an existing one) so that work gets captured automatically and can be turned into a portfolio case study later.

**Time to set up:** ~15 minutes
**What you get:** automatic session journals as you work, plus a `/case-study` command to draft a case study when you're ready

---

## Prerequisites

- [ ] The project repo exists and is set up from the boilerplate template (i.e. `sync.sh` has been run on it)
- [ ] `ryan-gallacher-portfolio` is checked out locally (the `/case-study` command lives there)
- [ ] You have Claude Code open in the project repo

---

## Step 1 — Confirm session journals are being captured

The `session-story.py` hook runs automatically at the end of every session where files were changed. Check it's working:

- [ ] Open the project in Claude Code and do some work (edit any file)
- [ ] End the session
- [ ] Check that a new file appeared in `project-story/` in the project root

If `project-story/` doesn't exist or is empty after a session where files changed, the hook isn't running — run `./sync.sh --apply` from the boilerplate repo to fix it.

---

## Step 2 — Fill in `voice.md` in `ryan-gallacher-portfolio`

This is what tells the agent how to write in your tone. Without it, the case study will sound generic.

- [ ] Open `C:/Users/Ryan/Documents/GitHub/ai-practice/voice.md`
- [ ] Fill in your tone, phrases you like, phrases to avoid, and structural preferences
- [ ] Add a few sentences or paragraphs from past writing that felt right

You only need to do this once. It applies to all projects.

---

## Step 3 — Add a reference pointer in the project's `references/` folder

This tells the agent working in that project where to find your voice and case study template.

- [ ] Copy `sense-check/references/voice-and-content-standards.md` into the new project's `references/` folder
- [ ] Update the file paths inside if needed (they should already point to the portfolio repo)

---

## Step 4 — Work on the project as normal

Nothing to do here. The hook captures sessions automatically as you go.

Journals accumulate in `project-story/`. Each file is one session — key decisions, pivots, metrics, files changed.

---

## Step 5 — When you're ready to write up the project

- [ ] Open Claude Code in `ryan-gallacher-portfolio`
- [ ] Run `/case-study C:/Users/Ryan/Documents/GitHub/[project-name]`
- [ ] The agent will read the session journals AND the project's git log — journals give the why (decisions, pivots), git gives the what (what was actually built, in what order)
- [ ] First draft saved at `[project]/case-study-draft.md`
- [ ] Review the draft — it will flag any sections that need manual input
- [ ] Edit and rewrite before using it anywhere public

---

## Troubleshooting

**No files in `project-story/`**
The hook only fires when files were changed in a session. Pure planning conversations won't be captured. Run `./sync.sh --apply` from the boilerplate to make sure the hook is installed.

**Case study draft is thin or generic**
Either `voice.md` is empty (Step 2) or the project journals don't have much signal yet. The more sessions with real work, the better the draft.

**`/case-study` command not found**
Make sure you're running it from `ryan-gallacher-portfolio`, not from the project repo.

---

## For a client project

Same steps, but:
- The client project needs to be added to `sync-targets.txt` in the boilerplate and `sync.sh --apply` run
- The case study output belongs in the client's project folder, not your portfolio (until you're ready to adapt it)
- `voice.md` is yours — don't share it with the client
