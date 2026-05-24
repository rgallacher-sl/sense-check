---
name: delivery-mechanisms-automation
description: Which automation and integration mechanisms to use — workflow engines, RPA, webhooks, iPaaS, AI-assisted automation, document upload, third-party API integration — when-to-use, pitfalls, and infrastructure maturity. Load at mechanism selection stage, after the automation opportunity is identified — not during problem diagnosis.
type: knowledge
last_verified: 2026-05-24
---

# Delivery Mechanisms — Automation & Integration

Reference table for selecting automation and integration patterns. One row per mechanism. Ratings reflect May 2026 maturity. Curated reference — supplement with model knowledge; not exhaustive.

See also: [automation-vs-ai-opportunity.md](../../playbooks/automation-vs-ai-opportunity.md) — rules-based vs LLM classifier vs genuine agent decision table. Load before choosing the AI-Assisted Automation row.
See also: [automation-candidate-discovery.md](../../playbooks/automation-candidate-discovery.md) — 20-dimension scoring for identifying which processes to target.
See also: [administrative-burden-reduction.md](administrative-burden-reduction.md) — proactive and real-time service patterns that depend on automation mechanisms below.

---

| Mechanism | When to use | Advantages | Pitfalls | Scalability | Auditability | Infra / Maturity | Rating · Alt · Complements |
|-----------|-------------|------------|----------|-------------|--------------|------------------|---------------------------|
| **Process Automation (Workflow Engine)** | Cross-team approvals, compliance workflows | Traceable, auditable, supports human tasks | High design and change-control cost; rigid if over-modelled | Medium to High | Excellent | BPMN engine, orchestration · ✅ Mature | ⭐⭐⭐⭐ · Alt: Event automation |
| **Task Automation (RPA / Script)** | Legacy screens, quick wins on repetitive UI tasks | Rapid lift on manual effort; no API changes needed | Brittle to UI changes; creates tech debt; not suited to judgment tasks | Low to Medium | Moderate | RPA platform, bot ops · ⚙️ Stable | ⭐⭐⭐ · Alt: API integration |
| **Event / API Automation (Webhooks)** | Real-time reactions between services | Highly scalable; decouples systems; low latency | Requires robust monitoring and idempotency handling | High | Excellent | Event bus, API gateway, retry logic · ✅ Mature | ⭐⭐⭐⭐⭐ · Alt: Batch workflows |
| **Integration Middleware / iPaaS** | Multiple systems and partners to integrate | Centralises connectors and mappings | Vendor lock-in risk; cost at high volume | High | Excellent | iPaaS, integration patterns · ⚙️ Stable | ⭐⭐⭐⭐ · Alt: Custom integrations |
| **AI-Assisted Automation (triage, extract, route)** | High-volume document triage, routing, extraction, recommendations where inputs are unstructured or judgment-driven | Reduces human load; scales decisioning; handles unstructured inputs rules-based automation cannot | Hallucination and overconfidence at low-confidence thresholds; behaviour drift on model updates; human-in-the-loop required for edge cases and regulated decisions; see playbook to distinguish from rules-based automation | High | Moderate | Model ops, feedback loop, eval pipeline · ✅ Stable | ⭐⭐⭐⭐ · Alt: Rules engine · Complements: queued manual verification |
| **Document Store / Upload** | Services requiring evidence submission, document-based eligibility, audit trails | Async; decouples submission from review; reduces postal burden | Virus scanning required; file size and format validation; accessibility of upload UX; storage and retention compliance | High | Excellent | Object storage, virus scan, retention policy · ✅ Mature | ⭐⭐⭐⭐ · Alt: Physical post · Complements: queued manual verification, email confirmation |
| **Third-Party API Integration** | Consuming external reference data as part of a service flow — address lookup, Companies House, OS Maps, identity verification providers, payment processors | Avoids duplicating reference data; real-time accuracy; reduces data maintenance burden | Dependency on third-party uptime; rate limits; breaking changes without notice; cost per call at scale | High | Moderate (depends on provider logging) | API client, error handling, caching layer · ✅ Mature | ⭐⭐⭐⭐ · Alt: Manual lookup · Complements: Integration Middleware / iPaaS |
