#!/usr/bin/env python3
"""MCP server: semantic search over sense-check knowledge/.

Exposes two tools:
  search_knowledge(query, top_k=5) — returns top matching chunks with scores
  list_knowledge_topics()          — returns knowledge/INDEX.md

Requires: VOYAGE_API_KEY, SUPABASE_URL, SUPABASE_KEY in .env
Run index.py first to populate the database.
"""

import asyncio
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
load_dotenv(REPO_ROOT / ".env")

mcp = FastMCP("knowledge-search")

_vo = None
_sb = None


def _init_clients():
    global _vo, _sb
    if _vo is None or _sb is None:
        import voyageai
        from supabase import create_client

        _vo = voyageai.Client(api_key=os.environ["VOYAGE_API_KEY"])
        _sb = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_KEY"])
    return _vo, _sb


def _do_search(query: str, top_k: int) -> str:
    t0 = time.monotonic()
    vo, sb = _init_clients()
    t_clients = time.monotonic() - t0

    t1 = time.monotonic()
    result = vo.embed([query], model="voyage-3-lite", input_type="query")
    embedding = result.embeddings[0]
    t_embed = time.monotonic() - t1

    t2 = time.monotonic()
    response = sb.rpc(
        "match_knowledge_chunks",
        {"query_embedding": embedding, "match_count": top_k},
    ).execute()
    t_rpc = time.monotonic() - t2

    rows = response.data
    if not rows:
        return f"No results found. (clients:{t_clients:.2f}s embed:{t_embed:.2f}s rpc:{t_rpc:.2f}s)"

    output = []
    for row in rows:
        score = round(row["score"], 3)
        output.append(
            f"**{row['file_path']} — {row['section']}** (score: {score})\n\n{row['content']}"
        )

    chunk_count = len(rows)
    header = f"*{chunk_count} chunk(s) retrieved — clients:{t_clients:.2f}s embed:{t_embed:.2f}s rpc:{t_rpc:.2f}s*\n\n"
    return header + "\n\n---\n\n".join(output)


@mcp.tool()
async def search_knowledge(query: str, top_k: int = 5) -> str:
    """Search the knowledge base for content relevant to a query.

    Returns the top matching chunks with their source file path and section
    heading. Use this before forming any opinion or recommendation — it surfaces
    cross-domain material that wouldn't fire from training knowledge alone.
    """
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(None, _do_search, query, top_k)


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
