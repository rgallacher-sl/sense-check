#!/usr/bin/env python3
"""MCP server: semantic search over sense-check knowledge/.

Exposes two tools:
  search_knowledge(query, top_k=5) — returns top matching chunks
  list_knowledge_topics()          — returns knowledge/INDEX.md

Requires: OPENAI_API_KEY in environment.
Run index.py first to build the vector database.
"""

import os
from pathlib import Path

from mcp.server.fastmcp import FastMCP
import chromadb
from chromadb.utils.embedding_functions import OllamaEmbeddingFunction

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
DB_PATH = Path(__file__).resolve().parent / ".chroma"

mcp = FastMCP("knowledge-search")


def _collection():
    client = chromadb.PersistentClient(path=str(DB_PATH))
    ef = OllamaEmbeddingFunction(
        model_name="nomic-embed-text",
        url="http://localhost:11434/api/embeddings",
    )
    return client.get_or_create_collection(name="knowledge", embedding_function=ef)


@mcp.tool()
def search_knowledge(query: str, top_k: int = 5) -> str:
    """Search the knowledge base for content relevant to a query.

    Returns the top matching chunks with their source file path and section
    heading. Use this before forming any opinion or recommendation — it surfaces
    cross-domain material that wouldn't fire from training knowledge alone.
    """
    if not DB_PATH.exists():
        return (
            "Knowledge index not built yet. "
            "Run: python mcp-servers/knowledge-search/index.py"
        )

    col = _collection()
    results = col.query(query_texts=[query], n_results=top_k)

    if not results["documents"] or not results["documents"][0]:
        return "No results found."

    docs = results["documents"][0]
    metas = results["metadatas"][0]
    distances = results["distances"][0]

    output = []
    for doc, meta, dist in zip(docs, metas, distances):
        score = round(1 - dist, 3)
        output.append(
            f"**{meta['file_path']} — {meta['section']}** (score: {score})\n\n{doc}"
        )

    return "\n\n---\n\n".join(output)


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
