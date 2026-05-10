#!/usr/bin/env python3
"""MCP server: semantic search over sense-check knowledge/.

Exposes three tools:
  search_knowledge(query, top_k=5) — returns top matching chunks from knowledge/ only
  search_examples(query, top_k=5)  — returns top matching chunks from examples/ only
  list_knowledge_topics()          — returns knowledge/INDEX.md

Requires: VOYAGE_API_KEY, SUPABASE_URL, SUPABASE_KEY in .env
Run index.py first to populate the database.
"""

import os
import sys
import time
from pathlib import Path

import anyio
import voyageai
from supabase import create_client

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
load_dotenv(REPO_ROOT / ".env")

mcp = FastMCP("knowledge-search")

_vo = voyageai.Client(api_key=os.environ["VOYAGE_API_KEY"])
_sb = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_KEY"])


def _log(msg: str):
    print(f"[knowledge-search] {msg}", file=sys.stderr, flush=True)


def _do_search(query: str, top_k: int, path_prefix: str | None = None) -> str:
    _log(f"search called: {query!r} prefix={path_prefix!r}")
    t1 = time.monotonic()
    result = _vo.embed([query], model="voyage-3-lite", input_type="query")
    embedding = result.embeddings[0]
    t_embed = time.monotonic() - t1

    # Fetch extra rows to compensate for client-side prefix filtering
    fetch_count = top_k * 3 if path_prefix else top_k
    t2 = time.monotonic()
    response = _sb.rpc(
        "match_knowledge_chunks",
        {"query_embedding": embedding, "match_count": fetch_count},
    ).execute()
    t_rpc = time.monotonic() - t2

    rows = response.data
    if path_prefix:
        rows = [r for r in rows if r["file_path"].startswith(path_prefix)]
    rows = rows[:top_k]

    if not rows:
        return f"No results found. (embed:{t_embed:.2f}s rpc:{t_rpc:.2f}s)"

    output = []
    for row in rows:
        score = round(row["score"], 3)
        output.append(
            f"**{row['file_path']} — {row['section']}** (score: {score})\n\n{row['content']}"
        )

    chunk_count = len(rows)
    header = f"*{chunk_count} chunk(s) retrieved — embed:{t_embed:.2f}s rpc:{t_rpc:.2f}s*\n\n"
    return header + "\n\n---\n\n".join(output)


@mcp.tool()
async def search_knowledge(query: str, top_k: int = 5) -> str:
    """Search the knowledge base for content relevant to a query.

    Returns the top matching chunks from knowledge/ only, with their source
    file path and section heading. Use this before forming any opinion or
    recommendation — it surfaces cross-domain material that wouldn't fire
    from training knowledge alone.
    """
    return await anyio.to_thread.run_sync(_do_search, query, top_k, "knowledge/")


@mcp.tool()
async def search_examples(query: str, top_k: int = 5) -> str:
    """Search session examples and case studies for a query.

    Returns matching chunks from examples/ — past sessions, feedback logs,
    and case studies. Use this when looking for how a problem was previously
    approached or what steering was needed.
    """
    return await anyio.to_thread.run_sync(_do_search, query, top_k, "examples/")


@mcp.tool()
def list_knowledge_topics() -> str:
    """List all knowledge topics and files available for search.

    Returns the contents of knowledge/INDEX.md — a one-line description per
    file grouped by domain. Use this to understand what's in the knowledge
    base before running search_knowledge.
    """
    index_path = REPO_ROOT / "knowledge" / "INDEX.md"
    if not index_path.exists():
        return "knowledge/INDEX.md not found."
    return index_path.read_text(encoding="utf-8")


if __name__ == "__main__":
    mcp.run()
