---
name: channel-and-touchpoint-architecture
description: Channel taxonomy with Three-Facet Analysis (interaction/information/context), touchpoint definition and four dimensions, and the Featured/Bridge/Repair role taxonomy. Load when categorising channels, defining touchpoints, or assigning touchpoint roles in a service architecture.
type: reference
---

# Channel and Touchpoint Architecture

---

## Channel Definition

A channel is a medium of interaction sitting atop a foundation of people, processes, and technologies.

In the legacy view: channels are isolated destinations, each owned by a department.
In the orchestrated view: channels are role players enabling a unified customer path.

---

## Three-Facet Channel Analysis

Use this when channel definitions are muddy, teams are overwhelmed by proliferation, or ownership is disputed.

| Facet | Definition | Examples |
|-------|------------|---------|
| **Interaction** | The physical or digital means of user engagement | Voice, touch, mouse/keyboard, keypad, IVR, wayfinding robots |
| **Information** | The nature and type of content exchanged | Social media, data displays, messaging, signage, digital marketing |
| **Context** | The environmental or emotional state of the user | Physical retail, mobile/on-the-go, kiosks, home, emergency rooms |

**Step-by-step:**
1. Identify the Interaction — how does the user engage?
2. Identify the Information — what content is exchanged?
3. Identify the Context — what is the environment and materiality (sensors, portability, screen constraints)?

**Output:** A codified, granular channel list (e.g. "Mobile Main Website" vs "Native App" — not just "Digital").

**Common mistakes:** Defining channels too broadly; ignoring older media like call centres and print.

---

## The Granularity Principle

Never stop at a broad category. Sub-divide until the specific technological affordance is clear.

**Bad:** "Mobile"
**Good:** "Mobile Native App (iOS)" / "Mobile Web" / "SMS Notification"

Example: State Farm operates multiple native apps ("Pocket Agent," "Steer Clear") to support distinct user contexts and technical affordances — not one monolithic "mobile" channel.

---

## Channel Proliferation Pattern

Organisations add channels rather than replace them. Lowe's added wayfinding robots (LoweBot) and iPad magazines — the physical storefront remained. This increases system complexity and makes vertical ownership (optimising each channel independently) progressively more damaging.

---

## Touchpoint Definition

A touchpoint is a facilitator of interaction between a person and the service system.

Four mandatory dimensions:

| Dimension | What it means |
|-----------|--------------|
| **Clear intent** | Serves an identified customer need |
| **Moment creation** | Generates a specific moment (alone or combined with others) |
| **Specific role** | Fulfils a designated architectural function |
| **Measurability** | Can be evaluated for efficacy (abandonment rates, usage rates, click-throughs) |

**Ambiguity trap:** Product managers, marketers, and service designers routinely use "touchpoint" to mean a feature, a role, or an entire channel. These are not interchangeable.

---

## Intent vs Execution

The intent of a touchpoint is evergreen. The execution is channel-specific.

Example — "Asking a Librarian":
- **Intent:** Knowledge acquisition (constant)
- **Execution:** Face-to-face in a branch / chat on a website / phone call (varies by channel)

Design the intent first. Design the execution per channel second. Never start with the execution.

**Domain gap:** In Marketing, a "touch" is often a volume metric for brand awareness. In service architecture, a touchpoint is a functional structural unit that enables a journey. Prioritising volume over function produces systemic dissonance.

---

## Touchpoint Role Taxonomy

Assign every touchpoint a role before building or measuring it.

| Role | Purpose | Example |
|------|---------|---------|
| **Featured** | Delivers "Signature Moments" that differentiate the brand | USAA mobile check deposit, Zappos easy returns, Amazon Dash button |
| **Bridge** | Enables handoffs between moments or channels | PDF concert ticket in email → scanned at physical gate |
| **Repair / Recovery** | Returns the user to the happy path after failure or error | "Forgot Password" flow, error state recovery, re-authentication |

**Featured touchpoints** create high-barrier-to-copy competitive moats. Identify them deliberately; do not cut them in efficiency reviews.

**Bridge touchpoints** require interoperability between separate teams (e.g. Digital and Operations). Failure at the bridge causes journey abandonment even when both endpoint channels work well.

**Repair touchpoints** activate during high emotional friction. Design them as empathetic sequential safety nets, not afterthoughts.
