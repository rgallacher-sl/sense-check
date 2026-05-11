---
name: automation-spectrum
description: Ordered spectrum of intervention approaches from most to least streamlined — use when evaluating how each step in a workflow should be handled in automation or agentic AI projects
type: playbook
---

# Automation Spectrum

**When to load:** When mapping a workflow and deciding what each step should become. Load this when evaluating automation candidates, designing agentic systems, or producing a service blueprint for a process improvement engagement.

---

## The spectrum

Ordered from most streamlined (least human labour) to least streamlined (most human labour).

| # | Level | Description |
|---|-------|-------------|
| 1 | **Prevent / design out** | Design the upstream so the step never needs to occur |
| 2 | **Eliminate** | Remove a step that exists but doesn't need to |
| 3 | **Ignore** | Consciously decide a step isn't worth the effort to change |
| 4 | **Fully autonomous orchestration** | Zero ongoing human labour; humans only at escalation |
| 5 | **Agent with supervised autonomy** | Agents handle routine cases; humans handle exceptions |
| 6 | **Rules-based automation** | Zero human labour per instance; fully deterministic; narrow scope |
| 7 | **Agent with bounded autonomy** | Automated reasoning; human approves output before anything consequential happens |
| 8 | **Structured data enrichment** | Automatic collection and surfacing; human interprets and acts |
| 9 | **AI-assisted augmentation** | Automatic analysis and advice; human makes the decision |
| 10 | **Delegate** | Human labour shifted to a more appropriate person or team |
| 11 | **Structured manual** | Guided human labour via template, framework, or tool — consistent but still labour |
| 12 | **Ad hoc, single person** | Unguided, inconsistent, high cognitive load |
| 13 | **Ad hoc, multiple people** | Highest labour, least coordination, most error-prone |

---

## How to apply

- Apply per step — the right level is the minimum intervention that handles the step reliably, not the most sophisticated available
- Steps that belong at level 11 should stay there; over-engineering adds cost and fragility
- Levels 1–3 require a governance or policy decision, not just a design decision
- Levels 4–6 have zero ongoing human labour per instance but differ in capability and scope
- **Ignore (3)** is a conscious design decision, not a step that has never been evaluated
- **Rules-based (6)** is more streamlined than agent levels for steps it can handle, but cannot handle ambiguity or incomplete information
- Genuine agentic opportunity sits at levels 4–7 — steps involving cross-system reasoning, ambiguity, or incomplete information that rules engines and templates cannot resolve

---

## As-is vs to-be

Use this spectrum in two passes:

1. **As-is:** classify each step as it currently exists — this surfaces where the most labour-intensive states are and where steps are being ignored by default rather than by design
2. **To-be:** assign each step its target level — the service design story is the movement from as-is to to-be across the whole workflow, not a single automation win
