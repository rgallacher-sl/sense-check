---
name: hosting-and-security
description: Risk-to-design mapping for sense-check hosting, auth, encryption, and data handling. Load when designing system architecture, choosing infrastructure, making auth decisions, or planning the ingestion pipeline. Contains decisions that must be made early — they are hard to reverse.
tags: [architecture, hosting, security, auth, privacy, gdpr, encryption, ingestion]
---

# Hosting & Security Design

Decisions in this file are **early and sticky** — wrong choices here are expensive to fix later. Resolve before writing a tech spec.

---

## Risk-to-Design Mapping

| Risk | Design implication | Decision required |
|------|--------------------|-------------------|
| Data transmission to external AI APIs | Local-first redaction before any content leaves the device | Redaction pipeline architecture |
| Documents stored on third-party infra | Encryption at rest, EU/UK data residency | Hosting region + encryption strategy |
| Third-party PII in uploaded documents | UK GDPR compliance, right to erasure | Hosting region + deletion design |
| Prompt injection via document content | Sanitise/isolate document content from system prompt | Ingestion pipeline isolation layer |
| Unauthorised access to stored documents | Auth on every API endpoint from day one | Auth model |
| No deletion path for sensitive documents | First-class deletion feature covering docs, chunks, embeddings | Data model + deletion API |

---

## Hosting Model Options

| Model | Privacy | Capability | Ops burden | Verdict |
|-------|---------|------------|------------|---------|
| Fully managed cloud (Vercel + Supabase) | Low — data on third-party infra | High | Low | Acceptable if EU region + encryption |
| Self-hosted VPS (Fly.io, Railway, own server) | Medium — you control infra | High | Medium | Better for sensitive data, more work |
| Local-only (local model + local storage) | Maximum | Lower — no frontier model | High | Too limiting for MVP |
| **Hybrid: local redaction + cloud storage + external AI API** | **Medium-high** | **High** | **Medium** | **Working assumption** |

**Hybrid model flow:**
1. Document received locally
2. Local pattern-matching redaction runs — PII stripped, user reviews
3. Cleaned content transmitted to embedding API + stored in cloud DB
4. Queries hit the AI API with retrieved chunks only — no raw documents

---

## Hosting Region

**Requirement:** EU/UK region for all storage.

**Why:** UK GDPR applies when uploaded documents contain third-party personal data (names, contact details of others). US-only hosting introduces transfer compliance complexity.

**Practical:** Supabase has EU region. Vercel edge functions can be region-locked. Decide at provisioning — migrating data residency later is painful.

---

## Encryption

**Encrypt at rest:**
- Uploaded documents (raw)
- Extracted text chunks
- Embeddings (lower sensitivity but consistent policy is simpler)
- Session history and conversation context

**Encrypt in transit:** TLS everywhere — non-negotiable, enforced by default on managed platforms.

**Key management:** If self-hosted, this is an explicit responsibility. On managed platforms (Supabase), verify their encryption-at-rest policy before assuming it's covered.

---

## Deletion

Must be a first-class feature — not retrofitted after launch.

**Scope of deletion:** When a user deletes a document, all derived data must also be deleted:
- Raw document
- Extracted text chunks
- Embeddings
- Any index references

**UK GDPR right to erasure:** If third-party PII was present in a document, deletion must be complete and verifiable.

**Design constraint:** Data model must track the provenance of every chunk and embedding back to its source document so cascading deletion is possible.

---

## Auth Model

**Context:** API-first, single user (Ryan), multiple client surfaces (web, potentially voice/watch/automations).

| Option | Pros | Cons |
|--------|------|------|
| API key per client | Simple, works for all client types including automations | Less granular, harder to rotate per-session |
| OAuth + session tokens (web) + API keys (non-browser) | Right tool per surface | Two auth patterns to maintain |
| OAuth only | Clean | Doesn't work for watch/automation clients without browser |

**Working assumption:** OAuth + session tokens for web client; long-lived API keys for non-browser clients (voice, watch, automations). Auth required on every endpoint from day one — not added later.

---

## Prompt Injection Protection

Document content passed raw into a system prompt can be crafted to override agent instructions.

**Required:** Ingestion pipeline must isolate document content from system instructions. Retrieved chunks should be passed as clearly delimited user-context data, not injected into the system prompt directly.

**Implementation note:** This is a pipeline architecture decision — must be designed before the ingestion pipeline is built, not patched afterwards.

---

## Decisions Checklist (resolve before tech spec)

- [ ] Hosting model confirmed (hybrid assumed — validate)
- [ ] Hosting region confirmed — EU/UK required
- [ ] Encryption at rest strategy decided and provider verified
- [ ] Deletion scope defined and data model designed to support it
- [ ] Auth model decided for web vs non-browser clients
- [ ] Prompt injection isolation designed into ingestion pipeline architecture
