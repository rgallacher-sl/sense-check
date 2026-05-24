---
name: delivery-mechanisms-communication
description: Which communication and discovery channels to use for a digital service — web portal, mobile app, email, SMS, push, QR, NFC, rich messaging, calendar, post — when-to-use, pitfalls, scalability, and infrastructure maturity. Load at channel selection stage, after the delivery need is defined — not during problem diagnosis.
type: knowledge
last_verified: 2026-05-24
---

# Delivery Mechanisms — Communication & Discovery

Reference table for selecting communication and discovery channels. One row per mechanism. Ratings reflect May 2026 maturity. Curated reference — supplement with model knowledge; not exhaustive.

See also: [administrative-burden-reduction.md](administrative-burden-reduction.md) — proactive notification patterns map directly to the push, SMS, and email rows below.

---

| Mechanism | When to use | Advantages | Pitfalls | Scalability | Auditability | Infra / Maturity | Rating · Alt · Complements |
|-----------|-------------|------------|----------|-------------|--------------|------------------|---------------------------|
| **Web Portal / Website** | Central hub for information and transactions | Broad reach; SEO discoverability; flexible content | Content sprawl; accessibility debt; editorial ops needed | High | Excellent | CMS, hosting, HTTPS, analytics · ✅ Mature | ⭐⭐⭐⭐ · Alt: Mobile app · Complements: SEO, QR, email |
| **Mobile App** | Frequent users or offline-capable features | Persistent presence; push; device APIs | High dev and maintenance cost; app-store friction | High | Excellent | API layer, app stores, CI/CD · ✅ Stable | ⭐⭐⭐⭐ · Alt: PWA · Complements: Wallet, NFC |
| **Email** | Receipts, confirmations, legal notices | Archiveable; rich content; searchable | Deliverability/SPF issues; delayed reads; phishing risk | High | Excellent | SMTP/provider, DKIM/SPF/DMARC · ✅ Mature | ⭐⭐⭐⭐ · Alt: SMS · Complements: portal links |
| **SMS / Text Message** | Urgent alerts, OTPs, low-tech users | Immediate delivery; high open rates | Carrier costs; spoofing; short content; RCS superseding plain SMS | Medium | Moderate | SMS gateway, consent store · ✅ Mature | ⭐⭐⭐ · Alt: Push · Complements: email fallback |
| **Rich Messaging (WhatsApp / RCS)** | Transactional updates, appointment reminders, interactive confirmations; high engagement audiences | Higher open rates than email; read receipts; supports buttons and media; RCS is now default on Android and iOS 18+ | Platform dependency (WhatsApp = Meta); consent and opt-out obligations; template approval required for WhatsApp Business | High | Moderate | WhatsApp Business API or RCS gateway, consent log · ✅ Mature | ⭐⭐⭐⭐ · Alt: SMS · Complements: portal links, email |
| **Push Notification** | Re-engage app users | Instant; free to send to app users | Requires app install; easy to spam; platform fragmentation | High (for app users) | Moderate | Push service, device tokens · ✅ Stable | ⭐⭐⭐ · Alt: SMS · Complements: deep links |
| **QR Code** | Print-to-phone handoff; quick links | Cheap; universal camera support; dynamic short-URL | Spoof/replacement risk; needs user to scan; lighting issues | High | Moderate | Short-URL, landing page, HTTPS · ✅ Mature | ⭐⭐⭐⭐ · Alt: NFC · Complements: signage |
| **NFC Tap** | Tap-to-trigger flows; in-person handoff | Fast and frictionless; can be signed | Requires NFC-capable devices; less visible affordance | Medium | Excellent | NFC tags/readers, provisioning · ✅ Stable | ⭐⭐⭐⭐ · Alt: QR · Complements: app |
| **Calendar Invite / ICS** | Appointment confirmations; scheduled service reminders | Works across all calendar clients; reduces no-shows; passive reminder | No delivery confirmation; link staleness if rescheduled | High | Moderate | ICS generation, email/messaging delivery · ✅ Mature | ⭐⭐⭐ · Alt: SMS reminder · Complements: email confirmation |
| **Search / Ads** | Drive discovery and acquisition | Measurable ROI; high reach | Requires budget and optimisation; competitive | High | Moderate | Analytics, landing pages · ✅ Mature | ⭐⭐⭐ · Alt: Social · Complements: SEO |
| **Physical Post / Leaflet** | Reach offline audiences; legal notices | Tangible; reaches non-digital users | Slow; costly; creates parallel manual flows | Low | Excellent | Print/mail vendor, address validation · ✅ Mature | ⭐⭐⭐ · Alt: Email · Complements: QR/URL printed |
