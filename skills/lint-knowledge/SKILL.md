---
name: lint-knowledge
description: Use when auditing the health of the knowledge/ corpus — checking for stale content, duplicate topic coverage, structural violations, and corpus size thresholds. Triggers on "lint knowledge", "audit knowledge base", "check knowledge health", "clean up knowledge", or "knowledge corpus review".
metadata:
  author: rg
  version: "1.0"
---

# Lint Knowledge

Audit the `knowledge/` corpus for quality and coherence issues. Run periodically — stale or duplicate content degrades retrieval silently.

Work through the five checks in order. Produce a single structured report at the end.

---

## Check 1: Staleness

Files where `last_verified` is missing or older than 12 months are retrieval liabilities — they score as highly as current content but may be wrong.

1. Run `git log --follow --format="%ad %s" --date=short -- knowledge/**/*.md` to get last-modified dates for all knowledge files.
2. Read the frontmatter of any file modified more than 12 months ago — check for `last_verified` field.
3. Flag: files with no `last_verified`, and files where `last_verified` is older than 12 months from today's date.
4. Note which domains are most affected — fast-moving domains (AI, software) carry more staleness risk than slow-moving ones (persuasion, facilitation).

---

## Check 2: Duplicate and overlap

Overlapping chunks compete at retrieval time — both score partially, neither scores decisively. The right answer gets split across two files and retrieval degrades.

1. Read `knowledge/INDEX.md` (if it exists) to get a map of topic coverage, or use `Glob` to list all files in `knowledge/`.
2. Group files by domain folder. Within each folder, read the headings (first 30 lines) of each file.
3. Identify pairs of files where headings suggest the same topic is covered twice. Do not read entire files — headings are enough for a first pass.
4. For suspected overlaps, read the relevant sections of both files and confirm whether they are: (a) genuinely redundant — same claims, same depth; (b) complementary — different angles on the same topic; (c) false positive — similar names, different content.
5. Flag genuinely redundant pairs for consolidation. Leave complementary pairs.

---

## Check 3: Structural violations

Files that violate knowledge-formatting conventions degrade retrieval — narrative prose doesn't chunk cleanly, missing headers reduce search precision.

Spot-check 10% of files (sample from different domain folders). For each:

- Does it have a clear H2 heading per topic section?
- Are statements declarative (not narrative or instructional)?
- Is there a frontmatter block with at least `description` and `last_verified`?
- Is it under ~500 tokens per section (roughly 400 words)?

Flag files with multiple violations. Single minor violations are not worth flagging unless the file is due for a content update anyway.

---

## Check 4: Corpus size

The operating target is ~100 sources. Approaching or exceeding this without freshness scoring in place degrades precision.

1. Count total files in `knowledge/` using `Glob knowledge/**/*.md`.
2. If count is 80–100: note it — approaching the threshold.
3. If count exceeds 100: flag it. Before adding further sources, source-aware ranking should be in place (see `references/knowledge-corpus-management.md`).
4. Report count by domain folder so it's clear where growth is concentrated.

---

## Check 5: Orphaned or low-density files

A file that would never be the right answer to a realistic query is noise that degrades all retrievals.

For each file flagged in Check 3 (structural violations) or any file with very few headings and short length: ask — "Is there a realistic query to this tool that would retrieve this and benefit from it?" If no, flag for removal or consolidation.

Do not apply this check to every file — only to files already flagged by other checks. Do not remove files during the lint — only flag them.

---

## Report format

Produce a single report under these headings. Omit sections with no findings.

```
## Lint Report — knowledge/ — [date]

### Stale files ([count])
- path/to/file.md — last_verified: [date or MISSING] — domain: [fast/slow-moving]

### Duplicate / overlap candidates ([count])
- path/to/file-a.md ↔ path/to/file-b.md — [one sentence on the overlap]

### Structural violations ([count])
- path/to/file.md — [specific issue: missing headers / narrative prose / no frontmatter]

### Corpus size
- Total files: [n] — [status: healthy / approaching limit / over limit]
- By domain: [folder: n, folder: n, ...]

### Low-density / orphaned ([count])
- path/to/file.md — [one sentence on why it may not earn its place]

### Recommended actions
[Prioritised list — consolidations first, removals second, structural fixes third]
```

---

## Gotchas

- Do not remove or edit any file during the lint. Flag only — Ryan decides what to act on.
- Staleness risk is domain-dependent. A 14-month-old file on Cialdini's persuasion principles is probably fine. A 14-month-old file on AI agent tooling is probably stale.
- Complementary files covering the same topic from different angles are not duplicates — they are intentional. Only flag genuine redundancy.
- The `last_verified` date is set by humans, not by the agent — do not update it during a lint pass.
