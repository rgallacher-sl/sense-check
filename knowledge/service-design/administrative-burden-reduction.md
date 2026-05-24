---
name: administrative-burden-reduction
description: Three types of administrative burden in public services, four reduction patterns (once-only, proactive, real-time, notifications), and failure modes from Universal Credit — load when designing services to reduce citizen effort
type: knowledge
---

## Administrative burden cost types

Administrative burden has three distinct cost categories.

**Learning costs** — effort to discover a service exists and to determine eligibility.

**Compliance costs** — physical and temporal effort of following rules: filling forms, providing evidence, attending appointments.

**Psychological costs** — emotional toll: feelings of unfairness, humiliation, or distress from reporting sensitive information (bereavement, financial hardship).

Compliance costs are the most commonly addressed. Psychological costs are the most commonly overlooked.

---

## Burden reduction patterns

Four patterns move services from active, transactional interactions to passive, real-time ones.

### Once-Only Principle
Data entered once is available to all relevant services. Citizens are not asked to provide information the state already holds. Estonia bans services from requesting data already held by government.

### Proactive services
Services anticipate needs by combining held data with eligibility rules — no citizen application required. Ukraine's eAid social security service: 8 million citizens received support without completing application forms.

### Real-time services
Eligibility is determined automatically and credentials issued immediately — replacing: manual back-office check → letter sent → citizen waits. Failure to automate eligibility checks is a policy choice, not a technical constraint.

### Proactive notifications
Data-driven nudges alert users to upcoming obligations or cascading changes. India's Aadhaar: updating an address credential prompts the user to sync the change to their driving licence.

---

## Transactional vs passive service model

**Transactional (legacy):** Nothing happens until a user submits a validated application. The user bears the burden of initiating, evidencing, and tracking. Assumes the user is "in the wrong" until they prove otherwise.

**Passive:** The service monitors eligibility conditions and acts without user initiation — analogous to a spam filter. The state holds the burden of proof.

---

## Universal Credit: burden from policy, not technology

Universal Credit (UK) demonstrates that digital transformation can simultaneously reduce and create administrative burden.

**Burden reduced:** UC automatically sources earnings data from employer income tax records, eliminating manual income reporting for most claimants.

**Burden created (policy-driven, not technical):**
- Monthly payment cycles assumed regularised employment; did not match claimants' actual income patterns.
- Shared household finance assumptions did not match how couples managed money.
- "Spare room" penalty assumptions were embedded in eligibility logic.

**Design implication:** Most burden in digital services originates from policy assumptions baked into code, not from interface failures. Service teams must interrogate the assumptions underlying eligibility rules, not just the UX of the form.

---

## See also

- [delivery-mechanisms-communication.md](delivery-mechanisms-communication.md) — channel selection for proactive notifications and once-only data delivery
- [delivery-mechanisms-automation.md](delivery-mechanisms-automation.md) — automation patterns for proactive and real-time services
