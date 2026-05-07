#!/usr/bin/env python3
"""
PreToolUse hook (Write|Edit matcher)
Fires before any write to knowledge/. Injects a system message requiring
the agent to state its context-eval verdict before the write proceeds.
Skips silently for INDEX.md and non-knowledge files.
"""
import json
import sys

data = json.load(sys.stdin)
tool_input = data.get("tool_input", {})
file_path = (tool_input.get("file_path") or tool_input.get("path") or "").replace("\\", "/")

is_knowledge_file = (
    "/knowledge/" in file_path
    and file_path.endswith(".md")
    and not file_path.endswith("INDEX.md")
)

if not is_knowledge_file:
    sys.exit(0)

print(json.dumps({
    "systemMessage": (
        "[context-eval-check] You are writing to knowledge/. "
        "State your context-eval verdict (WRITE / SKIP / HARMFUL) and the step(s) that justify it "
        "before this write proceeds. If you have not run context-eval yet, run it now."
    )
}))

sys.exit(0)
