#!/usr/bin/env python3
"""Index knowledge/ files into Supabase pgvector via Voyage AI embeddings.

Usage:
    python index.py                   — re-index all knowledge/ files
    python index.py knowledge/foo.md  — re-index a single file

Requires: VOYAGE_API_KEY, SUPABASE_URL, SUPABASE_KEY in .env
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
KNOWLEDGE_DIR = REPO_ROOT / "knowledge"
EXAMPLES_DIR = REPO_ROOT / "examples"

load_dotenv(REPO_ROOT / ".env")


def _clients():
    import voyageai
    from supabase import create_client

    vo = voyageai.Client(api_key=os.environ["VOYAGE_API_KEY"])
    sb = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_KEY"])
    return vo, sb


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


def index_file(file_path: Path, vo, sb) -> int:
    rel_path = str(file_path.relative_to(REPO_ROOT)).replace("\\", "/")
    content = file_path.read_text(encoding="utf-8")
    chunks = _chunk_markdown(content)

    if not chunks:
        return 0

    # Prepend source context to each chunk so it's self-describing when retrieved
    texts = [
        f"[{rel_path} — {heading}]\n\n{text}"
        for heading, text in chunks
    ]

    result = vo.embed(texts, model="voyage-3-lite", input_type="document")

    rows = []
    seen_ids: dict[str, int] = {}
    for i, (heading, text) in enumerate(chunks):
        base_id = _doc_id(rel_path, heading)
        if base_id in seen_ids:
            seen_ids[base_id] += 1
            chunk_id = f"{base_id}_{seen_ids[base_id]}"
        else:
            seen_ids[base_id] = 0
            chunk_id = base_id
        rows.append({
            "id": chunk_id,
            "file_path": rel_path,
            "section": heading,
            "file_name": file_path.name,
            "content": text,
            "embedding": result.embeddings[i],
        })

    sb.table("knowledge_chunks").upsert(rows).execute()
    return len(rows)


def prune_deleted(sb, live_paths: set[str]):
    """Remove Supabase rows whose file_path no longer exists on disk."""
    response = sb.table("knowledge_chunks").select("file_path").execute()
    indexed_paths = {row["file_path"] for row in response.data}
    stale = indexed_paths - live_paths
    for path in stale:
        sb.table("knowledge_chunks").delete().eq("file_path", path).execute()
        print(f"  pruned: {path}")
    return len(stale)


def index_all():
    vo, sb = _clients()

    knowledge_files = sorted(KNOWLEDGE_DIR.rglob("*.md"))
    knowledge_files = [f for f in knowledge_files if f.name != "INDEX.md"]

    examples_files = sorted(EXAMPLES_DIR.rglob("*.md")) if EXAMPLES_DIR.exists() else []

    files = knowledge_files + examples_files
    live_paths = {
        str(f.relative_to(REPO_ROOT)).replace("\\", "/") for f in files
    }

    total_chunks = 0
    for f in files:
        n = index_file(f, vo, sb)
        rel = str(f.relative_to(REPO_ROOT)).replace("\\", "/")
        print(f"  {rel}: {n} chunks")
        total_chunks += n

    pruned = prune_deleted(sb, live_paths)
    print(f"\nDone: {len(files)} files, {total_chunks} chunks indexed, {pruned} stale file(s) pruned.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
        if not path.is_absolute():
            path = REPO_ROOT / path
        vo, sb = _clients()
        n = index_file(path, vo, sb)
        print(f"Indexed {n} chunks from {path.relative_to(REPO_ROOT)}")
    else:
        index_all()
