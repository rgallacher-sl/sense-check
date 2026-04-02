#!/usr/bin/env python3
"""Index knowledge/ files into ChromaDB for semantic search.

Usage:
    python index.py                   — re-index all knowledge/ files
    python index.py knowledge/foo.md  — re-index a single file

Requires: OPENAI_API_KEY in environment.
"""

import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
KNOWLEDGE_DIR = REPO_ROOT / "knowledge"
DB_PATH = Path(__file__).resolve().parent / ".chroma"


def _collection():
    import chromadb
    from chromadb.utils.embedding_functions import OllamaEmbeddingFunction

    client = chromadb.PersistentClient(path=str(DB_PATH))
    ef = OllamaEmbeddingFunction(
        model_name="nomic-embed-text",
        url="http://localhost:11434/api/embeddings",
    )
    return client.get_or_create_collection(name="knowledge", embedding_function=ef)


def _chunk_markdown(content: str):
    """Split markdown into chunks by H2/H3 headers. Returns [(heading, text)]."""
    chunks = []
    current_heading = "Overview"
    current_lines = []

    for line in content.splitlines():
        if line.startswith("## ") or line.startswith("### "):
            text = "\n".join(current_lines).strip()
            if text:
                chunks.append((current_heading, text))
            current_heading = line.lstrip("#").strip()
            current_lines = [line]
        else:
            current_lines.append(line)

    text = "\n".join(current_lines).strip()
    if text:
        chunks.append((current_heading, text))

    return chunks


def _doc_id(rel_path: str, heading: str) -> str:
    return (rel_path + "#" + heading).replace("\\", "/").replace(" ", "_")


def index_file(file_path: Path, collection) -> int:
    rel_path = str(file_path.relative_to(REPO_ROOT)).replace("\\", "/")
    content = file_path.read_text(encoding="utf-8")
    chunks = _chunk_markdown(content)

    if not chunks:
        return 0

    ids = [_doc_id(rel_path, heading) for heading, _ in chunks]
    documents = [text for _, text in chunks]
    metadatas = [
        {"file_path": rel_path, "section": heading, "file_name": file_path.name}
        for heading, _ in chunks
    ]

    collection.upsert(ids=ids, documents=documents, metadatas=metadatas)
    return len(chunks)


def index_all():
    col = _collection()
    files = sorted(KNOWLEDGE_DIR.rglob("*.md"))
    files = [f for f in files if f.name != "INDEX.md"]

    total_chunks = 0
    for f in files:
        n = index_file(f, col)
        rel = str(f.relative_to(REPO_ROOT)).replace("\\", "/")
        print(f"  {rel}: {n} chunks")
        total_chunks += n

    print(f"\nDone: {len(files)} files, {total_chunks} chunks indexed.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
        if not path.is_absolute():
            path = REPO_ROOT / path
        col = _collection()
        n = index_file(path, col)
        print(f"Indexed {n} chunks from {path.relative_to(REPO_ROOT)}")
    else:
        index_all()
