---
name: delivery-mechanisms-payments
description: Which payment mechanisms to use — PSP gateway, POS terminal, contactless wallet, subscriptions, bank transfer and open banking — when-to-use, pitfalls, and infrastructure maturity. Load at mechanism selection stage, after the payment requirement is defined — not during problem diagnosis.
type: knowledge
last_verified: 2026-05-24
---

# Delivery Mechanisms — Transactions & Payments

Reference table for selecting payment and transaction mechanisms. One row per mechanism. Ratings reflect May 2026 maturity. Curated reference — supplement with model knowledge; not exhaustive.

---

| Mechanism | When to use | Advantages | Pitfalls | Scalability | Auditability | Infra / Maturity | Rating · Alt · Complements |
|-----------|-------------|------------|----------|-------------|--------------|------------------|---------------------------|
| **Online Payment Gateway (PSP)** | E-commerce, bookings, donations | Fast integration; reduces PCI scope via tokenisation | Fees; chargebacks; fraud risk for card-not-present transactions | High | Excellent | PSP account, API, webhook handling · ✅ Mature | ⭐⭐⭐⭐ · Alt: Bank transfer · Complements: 3DS |
| **POS / Chip & PIN Terminal** | In-person retail and hospitality | Widely accepted; low card-present fraud | Hardware costs; PCI considerations if not tokenised | High | Excellent | Acquirer/terminal, P2PE possible · ✅ Mature | ⭐⭐⭐⭐ · Alt: Contactless · Complements: receipts |
| **Contactless / Mobile Wallet Pay** | Fast checkout, transit, quick purchases | High throughput; tokenisation reduces data exposure | Device dependency; limits in some regions | High | Excellent | NFC-enabled POS, token service · ✅ Mature | ⭐⭐⭐⭐ · Alt: Chip & PIN · Complements: loyalty |
| **Subscription / Recurring Billing** | Memberships, SaaS, utilities billing | Predictable revenue; smoother UX | Churn; dunning; changing payment methods complexity | High | Excellent | Billing system, tokenisation · ✅ Mature | ⭐⭐⭐⭐ · Alt: Pay-per-use · Complements: card-on-file |
| **Invoice / Bank Transfer / Open Banking** | B2B, high-value transfers, public sector payments | Lower fees; strong authentication via bank | Slower settlement; reconciliation complexity | Medium | Excellent | Bank integration, reconciliation · ✅ Mature (region-dependent) | ⭐⭐⭐ · Alt: PSP · Complements: remittance advices |
