---
name: redaction
description: Use when removing sensitive, personal, proprietary, or identifying information from text or documents before storing, sharing, or processing. Triggers on "redact", "remove sensitive data", "anonymise", "scrub PII", "clean this before storing", "strip confidential info".
---

# Redaction

Remove sensitive data from content before it enters the knowledge base, gets shared, or is processed by an agent. Redaction is destructive and irreversible — confirm scope with the user before proceeding if uncertain.

---

## What to Redact by Default

Unless the user specifies otherwise, redact the following:

**Personal Identifiable Information (PII)**
- Full names (real people — not fictional or placeholder names)
- Email addresses
- Phone numbers
- Physical addresses
- Dates of birth
- National ID / passport / driving licence numbers
- IP addresses
- Device identifiers

**Financial**
- Account numbers, card numbers, sort codes
- Specific revenue, salary, or valuation figures (unless the user confirms these are public or intentionally included)
- Invoice or contract numbers

**Credentials & Secrets**
- Passwords, PINs, API keys, tokens, secrets
- Private URLs with embedded auth parameters

**Organisational / Proprietary**
- Client or company names (unless user confirms they should remain)
- Internal project codenames
- Unreleased product names or features
- Specific pricing or commercial terms

**Legal**
- Case numbers, legal entity references
- Confidential settlement terms

---

## What Not to Redact

- Generic role titles ("the CEO", "a product manager")
- Public figures referenced in their public capacity
- Publicly available data (published statistics, public company names used factually)
- Placeholder or example data clearly marked as such

---

## Redaction Format

Replace redacted content with a bracketed label indicating the category:

| Original | Redacted |
|----------|---------|
| `ryan@example.com` | `[EMAIL]` |
| `Ryan Johnson` | `[NAME]` |
| `Acme Corp` | `[COMPANY]` |
| `£2.4M ARR` | `[REVENUE_FIGURE]` |
| `sk-ant-abc123...` | `[API_KEY]` |
| `07700 900123` | `[PHONE]` |
| `Project Nightingale` | `[PROJECT_CODENAME]` |

**Be consistent:** If the same value appears multiple times, use the same label each time (e.g. all instances of the same name become `[NAME_1]`, a second distinct name becomes `[NAME_2]`).

---

## Workflow

1. **Identify** — scan the full content for redaction candidates before making any changes
2. **Clarify if uncertain** — if the sensitivity of a value is ambiguous (e.g. a company name that may be public context), ask before redacting
3. **Redact** — replace with bracketed labels, consistently
4. **Summarise** — tell the user what was redacted and why, in a brief list. Do not repeat the original values.
5. **Confirm** — ask if anything was missed or if any redactions should be reversed

---

## Checklist

- [ ] Full content scanned before any redaction applied
- [ ] Ambiguous values clarified with user before redacting
- [ ] Consistent labels used for repeated values
- [ ] Summary provided without repeating original sensitive values
- [ ] User given opportunity to review before content is stored or shared
