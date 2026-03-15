---
name: document-analysis-use-case
description: Intent and tradeoffs for using sense-check to analyse personal documents with dense legal, financial, or technical jargon. Load when designing the document ingestion pipeline, redaction workflow, or reasoning about privacy/security tradeoffs.
tags: [use-case, documents, legal, privacy, security, ingestion]
---

# Use Case: Personal Document Analysis

**Intent:** Help the user understand documents written in professional jargon (legal, financial, technical) that they would otherwise struggle to interpret — e.g. disputes with a factor, mortgage terms, contracts, technical reports.

**Why this matters:** This is a high-value, recurring need. Professionals write documents for other professionals. The person the document most affects often can't parse it.

---

## What "Safe and Secure" Means in Practice

| Scenario | Reality |
|----------|---------|
| Any external AI tool today | Document transmitted to and processed on external servers. Data leaves the device regardless of provider privacy policies. |
| sense-check with local redaction pipeline | PII screened and stripped locally before transmission. Content (the jargon) still reaches the AI API — but anonymised. Significantly better. |
| Truly air-gapped | Local model only, zero external transmission. Maximum privacy, reduced capability. |

**Practical middle ground:** Strip identifying information locally (account numbers, names, specific figures) before transmission. The remaining document is essentially anonymised jargon — the part the AI actually needs to analyse.

---

## Legal Position

- Analysing your own documents with a personal tool is legal
- "Confidential" labels on third-party documents (e.g. from a factor) restrict sharing with third parties — not personal analysis tools
- AI analysis is not legal advice — cannot be relied upon if a dispute escalates to formal proceedings
- Suitable for: understanding what something means, identifying what to challenge, preparing informed questions for a professional

---

## Risks

### Data transmission
- Even with local redaction, document content reaches an external AI API — provider data retention and training policies apply
- Redaction is not perfect: pattern matching misses contextual PII (names embedded in narrative, implicit identifiers). User review is a safety net, not a guarantee
- A false sense of security is its own risk — users may upload more sensitive material over time as trust in the system normalises

### AI interpretation
- AI can misinterpret legal or technical clauses, particularly jurisdiction-specific language, and do so confidently
- User acts on a wrong interpretation without realising it is wrong
- Nuance that would matter to a professional (e.g. which governing law applies, what "reasonable" means in context) may be flattened or missed

### Third-party data
- Documents often contain personal data of others — factor employees, other account holders, referenced third parties
- Processing third-party personal data in an AI pipeline has GDPR implications even for personal use tools
- Redaction must catch third-party PII, not just the user's own

### Prompt injection
- A malicious or poorly formatted document could contain text designed to manipulate the agent's behaviour if document content is passed directly to the model
- Ingestion pipeline must sanitise or isolate document content from system instructions

### Stored documents
- Documents stored in the knowledge base persist — sense-check itself becomes a sensitive data store
- Access controls, encryption at rest, and a clear deletion path are required
- Risk compounds as more documents accumulate over time

### Reliance in formal contexts
- If a dispute escalates to formal proceedings, analysis produced by an AI tool is not admissible as expert interpretation
- User may have acted on AI analysis in ways that are hard to unwind (e.g. sent a formal response based on a misread clause)

---

## Design Requirements This Implies

1. **Local-first redaction** — PII must be stripped before any content reaches an external API (see SPEC.md open question 2)
2. **User review gate** — user confirms redactions before upload; nothing transmits without explicit approval
3. **Clear output framing** — agent must frame analysis as interpretation, not legal/financial advice
4. **Document type handling** — factors, mortgage terms, contracts, technical reports are all expected input formats

---

## What sense-check Should Be Good At

- Translating clause-level jargon into plain language
- Identifying what the user's obligations and rights are
- Flagging unusual, one-sided, or potentially unfair terms
- Helping the user formulate informed questions for a human professional
- Tracking which parts of a document the user has already reviewed or disputed (project context)
