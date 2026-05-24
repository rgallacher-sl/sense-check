---
name: delivery-mechanisms-identity
description: Which identity and access mechanisms to use — local login, SSO, passkeys, MFA options, biometrics, digital wallets, vouching, identity proofing — when-to-use, pitfalls, and infrastructure maturity. Load at mechanism selection stage, after the identity requirement is defined — not during problem diagnosis.
type: knowledge
last_verified: 2026-05-24
---

# Delivery Mechanisms — Identity & Access

Reference table for selecting identity and authentication mechanisms. One row per mechanism. Ratings reflect May 2026 maturity. Curated reference — supplement with model knowledge; not exhaustive.

See also: [hosting-and-security.md](../architecture/hosting-and-security.md) — auth implementation decisions, encryption, and data residency considerations that must be resolved early.

---

| Mechanism | When to use | Advantages | Pitfalls | Scalability | Auditability | Infra / Maturity | Rating · Alt · Complements |
|-----------|-------------|------------|----------|-------------|--------------|------------------|---------------------------|
| **Local Login / Password** | Small or legacy systems | Simple to implement | Weak security; password reuse and reset burden | Low | Moderate | Auth DB, password policy · ✅ Mature | ⭐⭐⭐ · Alt: SSO · Complements: MFA |
| **SSO / Federated Login** | Multi-system access across partners | Reduces friction; centralises auth | Dependency on IdP uptime; attribute mapping issues | High | Excellent | OIDC/SAML, IdP infra · ✅ Mature | ⭐⭐⭐⭐ · Alt: Local login · Complements: MFA |
| **Digital Wallet / ID Credential** | Portable verified claims across services | Privacy-preserving; user control | Ecosystem fragmentation; device binding challenges; EU eIDAS 2.0 rollout progressing but incomplete | Medium | Excellent | VC/DID infra, issuers · ⚙️ Stable | ⭐⭐⭐⭐ · Alt: Physical ID · Complements: QR/NFC |
| **MFA – SMS** | Broad second-factor for many users | No setup; wide device coverage | Phishable; SIM-swap vulnerabilities; not high assurance; superseded by passkeys for most use cases | Medium | Moderate | SMS gateway, consent log · ✅ Mature | ⭐⭐⭐ · Alt: Auth app · Complements: SSO |
| **MFA – Authenticator App (TOTP/Push)** | Higher-assurance factor for logins | Works offline; push improves UX | Setup friction; device loss recovery required | High | Excellent | Auth SDK, token validation · ✅ Mature | ⭐⭐⭐⭐ · Alt: Hardware key · Complements: SSO |
| **Passkeys (WebAuthn)** | Consumer-facing services where password reset burden is high and hardware key distribution is impractical; replacing passwords entirely | Phishing-resistant; device-bound; no distribution cost; native support on Apple, Google, and Microsoft since 2023–24; better UX than TOTP | Recovery flow if device lost requires design; enterprise rollout still uneven; cross-device sync varies by platform | High | Excellent | WebAuthn server, platform authenticator · ✅ Mature (consumer) / ⚙️ Stable (enterprise) | ⭐⭐⭐⭐⭐ · Alt: MFA – Auth App · Complements: SSO |
| **MFA – Hardware Key (FIDO2/U2F)** | Critical accounts; enterprise admin access | Phishing-resistant; strong crypto | Cost and distribution; user onboarding challenges | High | Excellent | FIDO server, provisioning · ⚙️ Stable | ⭐⭐⭐⭐⭐ · Alt: Auth app · Complements: SSO |
| **Biometric Auth (Local)** | Fast app unlock and local auth | Seamless, convenient | Privacy/regulatory concerns; device variability; bias risks | Medium | Moderate | Device secure enclave · ⚙️ Stable | ⭐⭐⭐⭐ · Alt: PIN · Complements: Wallet |
| **Vouching / Proxy Access** | Caregiver or agent acting for user | Enables inclusion where ID is missing | Complex consent flows; revocation and abuse risk | Low to Medium | Moderate | Delegation registry, audit logs · ⚙️ Stable | ⭐⭐⭐⭐ · Alt: Shared account · Complements: audit trail |
| **Identity Proofing / Verification** | Onboarding when legal identity required | Meets compliance and KYC needs | Cost; false negatives; privacy concerns | Medium | Excellent | IDV vendor, liveness checks · ✅ Mature | ⭐⭐⭐⭐ · Alt: In-person check · Complements: evidence store |
