#!/usr/bin/env python3
"""
Stop hook
Appends a session entry to project-story/YYYY-MM-DD.md after each
Claude session. Over time this builds a narrative journal of the project
— raw material for case studies, post-mortems, and portfolio write-ups.

Each entry captures:
  - What the user asked Claude to do (the "why")
  - Key decisions and tradeoffs Claude reasoned through (the "thinking")
  - Which files changed (the "what")
  - Complications or pivots (surprises, corrections, direction changes)

Also writes a quality-inference entry to examples/feedback/ for every
session with 3+ turns — used by sense-check to learn what's working.
"""
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

# Keywords that flag a sentence as a decision or tradeoff worth preserving
DECISION_SIGNALS = re.compile(
    r"\b(because|instead|tradeoff|trade-off|approach|decided|rather than|"
    r"chose|choosing|option|alternative|avoid|avoids|the reason|this means|"
    r"downside|upside|simpler|safer|faster|cleaner|more|less|better|worse)\b",
    re.IGNORECASE,
)

# Keywords that flag a pivot or complication
PIVOT_SIGNALS = re.compile(
    r"\b(actually|wait|however|but|problem|issue|wrong|mistake|fix|broken|"
    r"doesn't work|won't work|instead let|let me reconsider|scratch that|"
    r"correction|adjust|rethink)\b",
    re.IGNORECASE,
)

# Patterns that indicate a measured result (before/after numbers, scores, percentages)
METRIC_SIGNALS = re.compile(
    r"(\d+\s*(?:ms|s|kb|mb|gb|%|x|fps|req/s|rps)|\b(?:lcp|fid|cls|inp|ttfb|p\d{2,3})\b"
    r"|\bscore[d]?\b|\b(?:from|down|up)\s+\d|\bimproved?\b|\breduced?\b|\bfaster\b|\bslower\b"
    r"|\bbefore[:\s]|\bafter[:\s]|\bbaseline\b|\bbenchmark\b)",
    re.IGNORECASE,
)

# User saying the agent got it wrong — each match is a steering correction
CORRECTION_SIGNALS = re.compile(
    r"\b(no,|no —|no\.|wrong|not that|not what|don't do|stop|actually,|"
    r"i meant|i mean|more like|rather,|you misunderstood|that's not|"
    r"that isn't|not quite|close but|not exactly|reread|re-read|"
    r"missed the point|that's wrong|incorrect|not right|try again|"
    r"not what i|that doesn't|that won't)\b",
    re.IGNORECASE,
)

# Explicit feedback — user prefixes with "feedback:" to flag something for capture
EXPLICIT_FEEDBACK = re.compile(r"^\s*feedback:\s*(.+)", re.IGNORECASE | re.MULTILINE)

# Named frameworks/methodologies in assistant responses — specificity signal
METHODOLOGY_SIGNALS = re.compile(
    r"\b(jobs.to.be.done|JTBD|double diamond|five whys?|SWOT|RICE|MoSCoW|Kano|"
    r"HEART|AARRR|SPIN|MECE|Porter'?s|BCG matrix|Wardley map|OODA|cynefin|"
    r"pre.mortem|second.order thinking|inversion|first.principles|mental model|"
    r"Thinkertoys|de Bono|six hats|SCAMPER|Value Proposition Canvas|"
    r"Business Model Canvas|OKR|assumption map|impact.effort|effort.impact|"
    r"priority matrix|stakeholder map|empathy map|journey map|service blueprint|"
    r"lean canvas|north star metric|activation funnel|Eisenhower|"
    r"opportunity solution tree|outcome.driven innovation)\b",
    re.IGNORECASE,
)

# User signalling satisfaction or acceptance
ACCEPTANCE_SIGNALS = re.compile(
    r"\b(perfect|exactly|great|good|yes,|yes\.|thanks|that's it|that works|"
    r"love it|brilliant|nailed it|spot on|correct|right,|agreed|"
    r"that's right|makes sense|useful|helpful|nice|solid|good call|"
    r"that's the one|keep going|carry on|go ahead|sounds right)\b",
    re.IGNORECASE,
)


def load_transcript(path):
    messages = []
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        messages.append(json.loads(line))
                    except json.JSONDecodeError:
                        continue
    except (FileNotFoundError, TypeError):
        pass
    return messages


def extract_text_blocks(content):
    """Return list of plain text strings from a content field."""
    if isinstance(content, str):
        return [content.strip()] if content.strip() else []
    if isinstance(content, list):
        blocks = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                t = block.get("text", "").strip()
                if t:
                    blocks.append(t)
        return blocks
    return []


def extract_decision_sentences(text):
    """Pull sentences that contain decision/tradeoff language."""
    sentences = re.split(r"(?<=[.!?])\s+", text)
    return [s.strip() for s in sentences if len(s) > 30 and DECISION_SIGNALS.search(s)]


def extract_pivot_sentences(text):
    """Pull sentences that signal a complication or change of direction."""
    sentences = re.split(r"(?<=[.!?])\s+", text)
    return [s.strip() for s in sentences if len(s) > 30 and PIVOT_SIGNALS.search(s)]


def extract_metric_sentences(text):
    """Pull sentences that contain measurable results (numbers with units, before/after)."""
    sentences = re.split(r"(?<=[.!?])\s+", text)
    return [s.strip() for s in sentences if len(s) > 20 and METRIC_SIGNALS.search(s)]


def parse_transcript(messages):
    user_prompts = []
    decisions = []
    pivots = []
    metrics = []
    files_changed = set()
    commands_run = []
    correction_messages = []
    correction_turn_indices = []
    explicit_feedback = []
    acceptance_count = 0
    late_acceptance_count = 0
    user_turn_count = 0
    methodology_hits = 0
    followup_lengths = []

    for i, msg in enumerate(messages):
        inner = msg.get("message", msg)
        role = inner.get("role") or msg.get("type")
        content = inner.get("content", "")

        if role == "user":
            user_turn_count += 1
            for text in extract_text_blocks(content):
                if len(text) > 10 and not text.startswith("[Context was compacted"):
                    user_prompts.append(text)
                    metrics.extend(extract_metric_sentences(text))
                    if CORRECTION_SIGNALS.search(text):
                        correction_messages.append(text)
                        correction_turn_indices.append(user_turn_count)
                    if user_turn_count > 1:
                        followup_lengths.append(len(text))
                    for match in EXPLICIT_FEEDBACK.finditer(text):
                        explicit_feedback.append(match.group(1).strip())
                    if ACCEPTANCE_SIGNALS.search(text):
                        acceptance_count += 1
                        # Weight acceptances in the final third of the session more heavily
                        if i > len(messages) * 0.66:
                            late_acceptance_count += 1

        elif role == "assistant":
            if isinstance(content, list):
                for block in content:
                    if not isinstance(block, dict):
                        continue

                    if block.get("type") == "text":
                        text = block.get("text", "").strip()
                        if text:
                            decisions.extend(extract_decision_sentences(text))
                            pivots.extend(extract_pivot_sentences(text))
                            metrics.extend(extract_metric_sentences(text))
                            if METHODOLOGY_SIGNALS.search(text):
                                methodology_hits += 1

                    elif block.get("type") == "tool_use":
                        tool = block.get("name", "")
                        inp = block.get("input", {})
                        if tool in ("Write", "Edit", "MultiEdit") and "file_path" in inp:
                            files_changed.add(inp["file_path"])
                        elif tool == "Bash":
                            cmd = inp.get("command", "").strip()
                            if cmd and not re.match(
                                r"^(cat|ls|echo|pwd|which|type|git status|git log|git diff)\b",
                                cmd,
                            ):
                                commands_run.append(cmd[:120])

    def dedup(items):
        seen = set()
        result = []
        for item in items:
            key = item[:60]
            if key not in seen:
                seen.add(key)
                result.append(item)
        return result

    return (
        user_prompts,
        dedup(decisions),
        dedup(pivots),
        dedup(metrics),
        sorted(files_changed),
        commands_run,
        correction_messages,
        explicit_feedback,
        acceptance_count,
        late_acceptance_count,
        user_turn_count,
        correction_turn_indices,
        methodology_hits,
        followup_lengths,
    )


def infer_session_quality(correction_messages, acceptance_count, late_acceptance_count, pivots,
                          user_turn_count, correction_turn_indices, methodology_hits, followup_lengths):
    """Infer steering effort and outcome from signal counts.

    Uses correction rate (corrections/turns) rather than absolute count so that
    long sessions on genuinely hard problems aren't penalised. Requires both a
    minimum rate AND a minimum absolute count to reach "high", reducing noise on
    very short sessions.

    Also infers whether corrections were front-loaded (early calibration) vs
    scattered (persistent misalignment) — a meaningful distinction.
    """
    n_corrections = len(correction_messages)
    rate = n_corrections / max(user_turn_count, 1)

    if n_corrections == 0:
        steering = "low"
    elif rate > 0.15 and n_corrections >= 2:
        steering = "high"
    elif n_corrections >= 1:
        steering = "medium"
    else:
        steering = "low"

    # Correction clustering: are corrections front-loaded or spread throughout?
    # Front-loaded = calibration; scattered = persistent misalignment
    clustering = "n/a"
    if n_corrections >= 2 and user_turn_count >= 4:
        # Treat correction_messages index as a rough proxy for position in session
        # (they're appended in order). Front half = calibration, otherwise scattered.
        midpoint = user_turn_count / 2
        early = sum(1 for i, _ in enumerate(correction_messages) if i < midpoint)
        clustering = "front-loaded" if early >= n_corrections * 0.7 else "scattered"

    if late_acceptance_count >= 1 and n_corrections <= 2:
        outcome = "resolved"
    elif late_acceptance_count == 0 and n_corrections >= 2:
        outcome = "unresolved"
    else:
        outcome = "partial"

    # Session convergence: corrections front-loaded = calibration; spread = persistent misalignment
    convergence = "n/a"
    if len(correction_turn_indices) >= 2 and user_turn_count >= 4:
        midpoint = user_turn_count / 2
        early = sum(1 for t in correction_turn_indices if t <= midpoint)
        convergence = "converging" if early >= len(correction_turn_indices) * 0.7 else "flat"
    elif len(correction_turn_indices) == 0 and user_turn_count >= 3:
        convergence = "no corrections"

    methodology = methodology_hits  # raw count — interpretation depends on task type

    # Follow-on depth: short follow-ups (<80 chars) signal reactive engagement
    followon_depth = "n/a"
    if followup_lengths:
        short = sum(1 for length in followup_lengths if length < 80)
        ratio = short / len(followup_lengths)
        if ratio >= 0.4:
            followon_depth = "deep"
        elif len(followup_lengths) >= 3:
            followon_depth = "moderate"
        else:
            followon_depth = "shallow"

    return steering, outcome, clustering, rate, convergence, methodology, followon_depth


def truncate(text, length=220):
    text = text.replace("\n", " ")
    return text[:length] + "…" if len(text) > length else text


def build_feedback_entry(session_id, user_prompts, correction_messages, explicit_feedback,
                          acceptance_count, late_acceptance_count, pivots, user_turn_count, files_changed,
                          correction_turn_indices, methodology_hits, followup_lengths):
    now = datetime.now()
    steering, outcome, clustering, rate, convergence, methodology, followon_depth = infer_session_quality(
        correction_messages, acceptance_count, late_acceptance_count, pivots, user_turn_count,
        correction_turn_indices, methodology_hits, followup_lengths,
    )

    session_type = "mixed" if files_changed else "conversational"
    problem_type = truncate(user_prompts[0], 180) if user_prompts else "unknown"
    correction_detail = (
        f"{len(correction_messages)} correction(s), "
        f"rate {rate:.0%} over {user_turn_count} turns"
        + (f", {clustering}" if clustering != "n/a" else "")
    )

    lines = [
        f"**Session date:** {now.strftime('%Y-%m-%d %H:%M')}",
        f"**Session ID:** `{session_id[:8]}`",
        f"**Session type:** {session_type}",
        f"**Turns:** {user_turn_count}",
        "",
        f"**Problem type:** {problem_type}",
        "",
        f"**Steering effort:** {steering} ({correction_detail})",
        f"**Outcome:** {outcome}",
        f"**Convergence:** {convergence}",
        f"**Named frameworks invoked:** {methodology}",
        f"**Follow-on depth:** {followon_depth}",
        "",
    ]

    if explicit_feedback:
        lines.append("**Explicit feedback:**")
        for note in explicit_feedback:
            lines.append(f"- {note}")
        lines.append("")

    if correction_messages:
        lines.append("**What needed correction:**")
        for msg in correction_messages[:4]:
            lines.append(f"- {truncate(msg, 180)}")
        lines.append("")

    if steering == "low" and outcome == "resolved":
        lines.append("**What worked:** Initial approach landed without significant correction.")
        lines.append("")
    elif outcome == "resolved" and correction_messages:
        lines.append("**What worked:** Session resolved after corrections — the adjusted approach landed.")
        lines.append("")
    elif outcome == "unresolved":
        lines.append("**What worked:** Unclear — session ended without strong resolution signal.")
        lines.append("")

    if files_changed:
        lines.append("**Files changed:**")
        for f in sorted(files_changed):
            lines.append(f"- `{f}`")
        lines.append("")

    return "\n".join(lines)


def build_entry(session_id, user_prompts, decisions, pivots, metrics, files_changed, commands_run):
    now = datetime.now()
    lines = [
        f"## {now.strftime('%H:%M')} — session `{session_id[:8]}`",
        "",
    ]

    if user_prompts:
        lines.append("**Problem / task:**")
        for prompt in user_prompts[:5]:
            lines.append(f"- {truncate(prompt)}")
        lines.append("")

    if decisions:
        lines.append("**Key decisions & reasoning:**")
        for d in decisions[:6]:
            lines.append(f"- {truncate(d)}")
        lines.append("")

    if metrics:
        lines.append("**Measured results:**")
        for m in metrics[:6]:
            lines.append(f"- {truncate(m)}")
        lines.append("")

    if pivots:
        lines.append("**Complications / pivots:**")
        for p in pivots[:4]:
            lines.append(f"- {truncate(p)}")
        lines.append("")

    if files_changed:
        lines.append("**Files changed:**")
        for f in files_changed:
            lines.append(f"- `{f}`")
        lines.append("")

    if commands_run:
        lines.append("**Key commands:**")
        for cmd in commands_run[:6]:
            lines.append(f"- `{cmd}`")
        lines.append("")

    lines.append("---")
    lines.append("")
    return "\n".join(lines)


def main():
    data = json.load(sys.stdin)
    transcript_path = data.get("transcript_path", "")
    cwd = data.get("cwd", ".")
    session_id = data.get("session_id", "unknown")

    messages = load_transcript(transcript_path)
    (
        user_prompts,
        decisions,
        pivots,
        metrics,
        files_changed,
        commands_run,
        correction_messages,
        explicit_feedback,
        acceptance_count,
        late_acceptance_count,
        user_turn_count,
        correction_turn_indices,
        methodology_hits,
        followup_lengths,
    ) = parse_transcript(messages)

    repo_root = Path(cwd)
    index_script = repo_root / "mcp-servers" / "knowledge-search" / "index.py"
    env_file = repo_root / ".env"

    # Write session-quality feedback for any session with enough turns
    if user_turn_count >= 3:
        feedback_dir = repo_root / "examples" / "feedback"
        feedback_dir.mkdir(parents=True, exist_ok=True)

        slug = datetime.now().strftime("%Y-%m-%d-%H%M")
        feedback_path = feedback_dir / f"{slug}-{session_id[:6]}.md"

        feedback = build_feedback_entry(
            session_id, user_prompts, correction_messages, explicit_feedback,
            acceptance_count, late_acceptance_count, pivots,
            user_turn_count, files_changed,
            correction_turn_indices, methodology_hits, followup_lengths,
        )

        with open(feedback_path, "w", encoding="utf-8") as f:
            f.write(feedback)

        # Append one structured record to the running metrics log
        steering, outcome, clustering, rate, convergence, methodology, followon_depth = infer_session_quality(
            correction_messages, acceptance_count, late_acceptance_count, pivots,
            user_turn_count, correction_turn_indices, methodology_hits, followup_lengths,
        )
        metrics_path = feedback_dir / "metrics.jsonl"
        record = {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H:%M"),
            "session_id": session_id[:8],
            "turns": user_turn_count,
            "steering": steering,
            "correction_rate": round(rate, 3),
            "correction_count": len(correction_messages),
            "correction_clustering": clustering,
            "outcome": outcome,
            "convergence": convergence,
            "frameworks_invoked": methodology_hits,
            "followon_depth": followon_depth,
            "session_type": "mixed" if files_changed else "conversational",
        }
        with open(metrics_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")

        # Index into knowledge search if infrastructure is available
        if index_script.exists() and env_file.exists():
            subprocess.run(
                [sys.executable, str(index_script), str(feedback_path)],
                capture_output=True,
                cwd=str(repo_root),
            )

    # Write project-story journal only when files were changed
    if not files_changed:
        sys.exit(0)

    story_dir = repo_root / "project-story"
    story_dir.mkdir(parents=True, exist_ok=True)

    today = datetime.now().strftime("%Y-%m-%d")
    journal_path = story_dir / f"{today}.md"

    if not journal_path.exists():
        with open(journal_path, "w", encoding="utf-8") as f:
            f.write(f"# {today}\n\n")

    entry = build_entry(session_id, user_prompts, decisions, pivots, metrics, files_changed, commands_run)

    with open(journal_path, "a", encoding="utf-8") as f:
        f.write(entry)

    sys.exit(0)


if __name__ == "__main__":
    main()
