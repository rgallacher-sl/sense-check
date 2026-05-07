---
type: personal
---

# Playbook: Multi-repo boilerplate sync

Use this when you have multiple project repos that should all share the same agent tooling — hooks, skills, commands, references. One canonical boilerplate, all projects stay in sync.

**Time to set up:** ~30 minutes first time, ~5 minutes per new project after that
**What you get:** any update to hooks, skills, or references in the boilerplate propagates to all projects with one command

---

## The pattern

One boilerplate repo holds the canonical versions of shared files. A sync script copies them into each project repo on demand. Projects can add their own skills and references alongside the boilerplate ones — they just can't modify the boilerplate ones (they'll be overwritten on next sync).

---

## Step 1 — Set up the boilerplate repo

The boilerplate needs:
- `.claude/hooks/` — hook scripts that run automatically
- `.claude/commands/` — slash commands
- `.claude/settings.json` — hook registrations (not permissions — those stay per-project)
- `skills/` — agent skill files
- `references/` — shared checklists and reference docs
- `sync.sh` — the sync script
- `sync-targets.txt` — list of project repos to sync to

If starting from scratch, use `agentic-dev-boilerplate` as the template.

---

## Step 2 — Add a new project to the sync

- [ ] Add the project folder name to `sync-targets.txt` (one name per line, relative to the parent folder)
- [ ] Run `./sync.sh` (dry run) to see what will be copied
- [ ] Run `./sync.sh --apply` to apply

That's it. The project now has all the boilerplate hooks, skills, and references.

---

## Step 3 — What gets synced vs what doesn't

| Gets synced | Never synced |
|-------------|-------------|
| `.claude/hooks/` | `knowledge/` (project-specific) |
| `.claude/commands/` (except `setup.md`) | Project's own `skills/` additions |
| `settings.json` hooks section only | Project permissions in `settings.json` |
| `skills/` (all, recursively) | `AGENTS.md` (each project has its own) |
| `references/*.md` | Anything in `.gitignore` |

---

## Step 4 — Adding project-specific skills

Projects should never modify boilerplate skills — they'll be overwritten. Instead:

- [ ] Create a new skill folder with a distinct name: `skills/my-project-thing/SKILL.md`
- [ ] It sits alongside the boilerplate skills and won't be touched by sync

---

## Step 5 — Keeping projects up to date

Whenever you update hooks, skills, or references in the boilerplate:

- [ ] Run `./sync.sh` from the boilerplate repo to preview changes
- [ ] Run `./sync.sh --apply` to push to all projects
- [ ] To update a single project only: `./sync.sh --apply path/to/project`

---

## Troubleshooting

**Sync shows everything as changed**
Usually means line endings differ (Windows vs Unix). The sync uses `diff -q` so any byte difference triggers it. Check that `.gitattributes` is consistent.

**A project has customised a boilerplate file**
Those changes will be overwritten on next sync. Move the customisation into a new file with a distinct name before running sync.

**New hook not firing in a project**
The hook script gets copied by sync but the registration in `settings.json` also needs to match. Check `.claude/settings.json` in the project — the hooks section is synced but confirm it merged correctly.

---

## For a client project

Same steps. The client project gets its own entry in `sync-targets.txt`. Their project-specific config (permissions, knowledge, custom skills) won't be touched.
