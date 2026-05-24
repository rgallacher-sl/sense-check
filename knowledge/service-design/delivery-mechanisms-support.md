---
name: delivery-mechanisms-support
description: Which assistance and support mechanisms to use — chatbot, IVR, live agent, phone call, video assist, co-browsing, community forum — when-to-use, pitfalls, and infrastructure maturity. Load at channel selection stage, after the support need is defined — not during problem diagnosis.
type: knowledge
last_verified: 2026-05-24
---

# Delivery Mechanisms — Assistance & Support

Reference table for selecting support and assistance channels. One row per mechanism. Ratings reflect May 2026 maturity. Curated reference — supplement with model knowledge; not exhaustive.

**Chatbot note:** Rule-based chatbots (intent classification, decision trees) and LLM-powered assistants are distinct products with different failure modes. The row below covers both — the pitfalls differ significantly.

---

| Mechanism | When to use | Advantages | Pitfalls | Scalability | Auditability | Infra / Maturity | Rating · Alt · Complements |
|-----------|-------------|------------|----------|-------------|--------------|------------------|---------------------------|
| **Chatbot / Voice IVR** | Triage high-volume queries; first-line deflection | Scalable; reduces simple workloads; available 24/7 | Rule-based: poor edge cases, brittle maintenance. LLM-based: hallucination risk, overconfidence, policy drift on model updates | High | Moderate | NLP engine or LLM API, conversation logs · ✅ Mature | ⭐⭐⭐ · Alt: FAQ · Complements: live handoff |
| **Live Agent / Call Centre** | Complex, sensitive, or escalated cases | Human judgement and empathy | Expensive; scaling staff is hard; variable quality | Medium | Excellent | Telephony, CRM, WFM · ✅ Mature | ⭐⭐⭐⭐ · Alt: Callback · Complements: chatbot triage |
| **Phone Call (Inbound / Outbound)** | Scheduled callbacks, complex case follow-up, users who cannot use digital channels | Familiar to all user groups; high trust; suitable for sensitive or distressing conversations | High staffing cost; scheduling overhead; no async flexibility; difficult to scale at peak | Medium | Good | Telephony, call recording with consent, CRM · ✅ Mature | ⭐⭐⭐⭐ · Alt: Video call · Complements: case management, SMS confirmation |
| **Remote Video Assist** | Complex form completion support; identity verification; accessible support for users who cannot travel | Visual context improves support quality; reduces travel burden; familiar to users post-2020 | Requires device with camera; bandwidth dependency; scheduling overhead; platform choice (Teams, Zoom, etc.) interchangeable | Medium | Moderate | Video platform, consent capture, scheduling tool · ✅ Mature | ⭐⭐⭐ · Alt: Phone call · Complements: co-browsing, chat intake |
| **Co-Browsing / Screen Assist** | Help users complete complex forms in real time | Reduces errors; increases completion rates | Privacy concerns; technical complexity; session security | Low to Medium | Moderate | Co-browse tool, consent capture · ✅ Stable | ⭐⭐⭐ · Alt: Video assist · Complements: chat intake |
| **Community Forum / FAQ** | Peer support and knowledge base | Low-cost support; builds community; evergreen content | Moderation overhead; variable answer quality | High | Moderate | Forum platform, moderation tooling · ✅ Mature | ⭐⭐⭐ · Alt: Chatbot · Complements: portal search |
