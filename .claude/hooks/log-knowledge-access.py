#!/usr/bin/env python3
"""
PostToolUse hook (mcp__knowledge-search__search_knowledge matcher)
Logs every search_knowledge call to examples/access-log.jsonl.
Captures query, files returned, and relevance scores for corpus health analysis.
Runs silently — failures do not block the tool call.
"""

import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
LOG_PATH = REPO_ROOT / "examples" / "access-log.jsonl"

data = json.load(sys.stdin)
tool_input = data.get("tool_input", {})
raw_response = data.get("tool_response") or data.get("tool_result") or ""

query = tool_input.get("query", "")
if not query:
    sys.exit(0)

# tool_response is a JSON string wrapping {"result": "..."} — unwrap it
tool_response = raw_response
if isinstance(tool_response, str):
    try:
        parsed = json.loads(tool_response)
        if isinstance(parsed, dict):
            tool_response = parsed.get("result", "") or str(parsed)
    except (json.JSONDecodeError, TypeError):
        pass

# Em-dash (U+2014) is transmitted as CP1252 mojibake â€" — normalise before matching
tool_response = str(tool_response).replace("â€”", "—")

# Extract file paths and scores from response string
# Format: **knowledge/path/file.md — Section** (score: 0.xxx)
file_pattern = re.compile(r'\*\*([^\*]+\.md) — [^\*]+\*\* \(score: ([0-9.]+)\)')
matches = file_pattern.findall(tool_response)
files = [{"path": m[0], "score": float(m[1])} for m in matches]

session_id = os.environ.get("CLAUDE_SESSION_ID", "unknown")[:8]
now = datetime.now()

entry = {
    "date": now.strftime("%Y-%m-%d"),
    "time": now.strftime("%H:%M"),
    "session_id": session_id,
    "query": query,
    "files": files,
}

LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
with LOG_PATH.open("a", encoding="utf-8") as f:
    f.write(json.dumps(entry) + "\n")

sys.exit(0)
