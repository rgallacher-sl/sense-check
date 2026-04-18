-- Run this in the Supabase SQL editor before indexing.

CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS knowledge_chunks (
  id          TEXT PRIMARY KEY,          -- file_path#section
  file_path   TEXT NOT NULL,
  section     TEXT NOT NULL,
  file_name   TEXT NOT NULL,
  content     TEXT NOT NULL,
  embedding   vector(512),               -- voyage-3-lite dimension
  indexed_at  TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX IF NOT EXISTS knowledge_chunks_embedding_idx
  ON knowledge_chunks USING ivfflat (embedding vector_cosine_ops);

-- Block anonymous access. The MCP server uses the service role key, which
-- bypasses RLS — no policies needed. Anon key holders are denied all access.
ALTER TABLE knowledge_chunks ENABLE ROW LEVEL SECURITY;

-- Similarity search function called by the MCP server.
CREATE OR REPLACE FUNCTION match_knowledge_chunks(
  query_embedding vector(512),
  match_count     int DEFAULT 5
)
RETURNS TABLE (
  id        text,
  file_path text,
  section   text,
  file_name text,
  content   text,
  score     float
)
LANGUAGE sql STABLE
AS $$
  SELECT
    id,
    file_path,
    section,
    file_name,
    content,
    1 - (embedding <=> query_embedding) AS score
  FROM knowledge_chunks
  ORDER BY embedding <=> query_embedding
  LIMIT match_count;
$$;
