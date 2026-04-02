#!/usr/bin/env python3
"""
PostToolUse hook (Write matcher)
Re-indexes a knowledge/ file into ChromaDB when it is written.
Runs silently — failures do not block the write.
"""

import json
import subprocess
import sys
from pathlib import Path

data = json.load(sys.stdin)
tool_input = data.get("tool_input", {})
file_path = tool_input.get("file_path", "")

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
INDEX_SCRIPT = REPO_ROOT / "mcp-servers" / "knowledge-search" / "index.py"
DB_PATH = REPO_ROOT / "mcp-servers" / "knowledge-search" / ".chroma"

norm = file_path.replace("\\", "/")
is_knowledge_file = (
    "/knowledge/" in norm
    and norm.endswith(".md")
    and not norm.endswith("INDEX.md")
)
index_ready = INDEX_SCRIPT.exists() and DB_PATH.exists()

if is_knowledge_file and index_ready:
    subprocess.run(
        [sys.executable, str(INDEX_SCRIPT), file_path],
        capture_output=True,
        cwd=str(REPO_ROOT),
    )

sys.exit(0)
