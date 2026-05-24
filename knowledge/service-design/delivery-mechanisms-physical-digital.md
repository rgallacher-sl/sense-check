---
name: delivery-mechanisms-physical-digital
description: Physical-digital convergence mechanisms — contactless tap access, self-service kiosks, smart lockers, digital keys, vending and ticket machines — when-to-use, pitfalls, and infrastructure maturity. Load at mechanism selection stage, after the physical touchpoint need is defined — not during problem diagnosis.
type: knowledge
last_verified: 2026-05-24
---

# Delivery Mechanisms — Physical–Digital Convergence

Reference table for mechanisms that bridge physical presence and digital services. One row per mechanism. Ratings reflect May 2026 maturity. Curated reference — supplement with model knowledge; not exhaustive.

---

| Mechanism | When to use | Advantages | Pitfalls | Scalability | Auditability | Infra / Maturity | Rating · Alt · Complements |
|-----------|-------------|------------|----------|-------------|--------------|------------------|---------------------------|
| **Contactless / Tap Access (Card/Wallet)** | Transit, building entry, events where frictionless access is needed | Instant tap-and-go; high user familiarity; good audit logs | High infra cost; requires standards and partner co-operation; fallback needed for unbanked users | High | Excellent | EMV contactless, readers, settlement backend · ✅ Mature | ⭐⭐⭐⭐⭐ · Alt: QR ticket · Complements: journey history, app |
| **Self-Service Kiosk / Terminal** | Retail, ticketing, food ordering where throughput matters | Removes queues; consistent UX; integrates payments | Hardware maintenance, vandalism, accessibility support required | High | Excellent | Kiosk hardware, POS integration, network · ✅ Mature | ⭐⭐⭐⭐ · Alt: Mobile ordering · Complements: staff fallback |
| **Smart Locker / Digital Key** | Parcel pickup, rentals, unattended returns | Enables 24/7 pickup; reduces staffing; clear audit trail | Hardware failures, theft, code sharing, physical jams | Medium | Excellent | Locker hardware, provisioning, support ops · ⚙️ Stable | ⭐⭐⭐⭐ · Alt: Counter pickup · Complements: SMS code, CCTV |
| **Digital Key (QR/NFC unlock)** | Short-term access for rooms, deliveries, shared spaces | Easy guest flows; audit trail of access events | Phone dependency; link/code sharing risks; battery issues | Medium | Excellent | Short URL/NFC tags, auth backend · ⚙️ Stable | ⭐⭐⭐ · Alt: Physical key · Complements: app, support |
| **Self-Service Machine (vending, ticket)** | Small purchases, transit tickets, vending | Quick transactions; cashless options; low staff needs | Cash handling if supported; restocking and maintenance | Medium | Good | Vending hardware, payment terminal · ✅ Mature | ⭐⭐⭐⭐ · Alt: Mobile pay · Complements: POS analytics |
