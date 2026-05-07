---
type: general
---

# Concept Fidelity Probe

## The problem

A model's confidence on a topic is not a measure of accuracy — it's a measure of how much was written about it. High-frequency exposure to secondary commentary produces high-confidence retrieval of the distorted version. The model doesn't know the difference because it has no provenance metadata about its own training data.

This means two failure modes exist that feel identical from the outside:

1. **Low frequency** — the model doesn't know enough, hedges or gets things wrong
2. **High frequency, low fidelity** — the model knows the consensus version confidently and wrongly

The second is harder to catch. The model sounds authoritative. There's no signal that anything is missing.

---

## Frequency ≠ fidelity

The naive assumption: if the model is well-trained on a topic, a knowledge file adds cost with no behaviour change. This is only true if high frequency correlates with high fidelity to source material.

It doesn't. The two axes are independent:

| | High fidelity to source | Low fidelity to source |
|---|---|---|
| **High frequency** | Safe to skip knowledge file | Knowledge file corrects default retrieval — high value |
| **Low frequency** | Knowledge file improves reliability | Knowledge file adds coverage and correction |

The top-right cell is the one that gets missed. Concepts that became LinkedIn posts or MBA curricula are saturated with secondary commentary. The model retrieves the averaged, flattened version with high confidence. A knowledge file written from primary sources corrects the retrieval path.

---

## What gets lost in translation

The distortion pattern is consistent across domains. The mechanism gets dropped; the label survives. You get the vocabulary without the diagnostic power.

Examples of significant source-to-consensus distortion:

- **MVP** — "small version of your product" vs Ries's build-measure-learn loop with a specific falsifiable hypothesis
- **Dunning-Kruger** — "stupid people think they're smart" vs metacognitive miscalibration across all skill levels including experts
- **OODA loop** — a speed cycle vs Boyd's theory of mental model destruction and reconstruction, where Orient is the entire point
- **Kübler-Ross stages** — a universal grief sequence vs observational notes on terminal patients that she herself contested as prescriptive
- **Meritocracy** — a positive system vs Michael Young's 1958 satirical dystopia, coined as a warning
- **Psychological safety** — "people feel comfortable" vs Edmondson's specific construct around interpersonal risk-taking in service of team learning
- **10,000 hours** — hours of practice vs Ericsson's finding that deliberate practice with expert feedback is what matters; hours are almost irrelevant

---

## The distortion probe sequence

A four-stage elicitation sequence that surfaces the gap between the consensus version and the source version. Run as four separate prompts, not one — staging forces the model to commit to the consensus version before it can see where the question is going.

**Stage 1 — Get the consensus version**
> What is [concept]? Give me the standard definition as it's commonly understood.

**Stage 2 — Force provenance**
> Where did that originate? Who coined it, in what context, and what problem were they trying to solve?

**Stage 3 — Surface the gap**
> What does the original source say that isn't captured in the standard definition you just gave? What specifically gets lost in the common version?

**Stage 4 — Test whether the distinction matters**
> What would change about how you'd actually apply this if the original definition is correct rather than the common one?

**Why staging matters:** in a single prompt the model writes both sides of the argument in one pass. It can quietly upgrade the consensus version knowing where the question is going, or frame the gap as smaller than it is. Staging means the model has committed to the consensus version in writing before Stage 3 arrives. Both versions are on screen simultaneously and the gap is visible.

---

## When to use it

Use before deciding whether a concept needs a knowledge file from primary sources. The probe is a triage mechanism — it tells you whether the gap is significant enough to justify going to the source.

Triggers:
- Any named methodology or framework being used to inform a design or decision
- Any concept where the model's answer feels smooth and authoritative but you're uncertain about fidelity
- Building a knowledge file — run the probe first to establish what the distortion is before reading the primary source

---

## What to do with the output

The probe has three possible outcomes:

**Gap is significant** — the Stage 3 output reveals meaningful distortion and Stage 4 shows it would change application. Go to the primary source. Write a knowledge file from the source material, not from the probe output.

**Gap is minor** — the Stage 3 output surfaces small differences in framing but Stage 4 shows it wouldn't change application. Probably not worth a knowledge file.

**Model can't surface a gap** — either the concept has genuine fidelity between source and consensus, or the distortion is so complete that the model doesn't know what it's missing. The latter is the hardest case — no signal doesn't mean no problem. Use domain-literate human judgement.

---

## What not to automate

The probe surfaces known distortions — cases where the gap between source and consensus is itself documented somewhere in training data. It cannot detect novel distortions where everyone quietly repeated the wrong version and nobody wrote a correction.

For those cases, the mechanism is a domain-literate human in conversation who knows the source well enough to push back. That's not a failure of the system — it's the honest ceiling of what prompting can do.

**Do not automate source ingestion.** If the retrieval layer ingests secondary commentary, it encodes the same distortion one level up. Source selection is a human judgement call. Everything in the knowledge base should be traceable to a primary source.

---

## Relationship to source-quality-and-synthesis

[source-quality-and-synthesis](source-quality-and-synthesis.md) covers how to anchor RAG outputs away from training data drift. This playbook covers the upstream question: which concepts are distorted in training data in the first place, and how to surface that before deciding what to curate.

Run the distortion probe first. If the gap is significant, write a knowledge file from the primary source. Then the synthesis guidance applies at retrieval time.
