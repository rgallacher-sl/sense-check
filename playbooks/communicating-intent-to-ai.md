---
type: general
---

# Communicating Intent to AI

How to communicate with AI models effectively. Complements [prompting-workflow.md](prompting-workflow.md), which covers prompt mechanics. This covers the underlying principles of why some inputs work and others don't.

---

## The Fundamental Mismatch

**Humans naturally communicate through:** stories, conversation, and pictures.

**AI consumes and understands best:** words and code.

**The overlap is:** words.

That's the whole problem. Every failure to communicate intent to an AI traces back to this mismatch — most often to pictures (reaching for a diagram instead of stating what it means) or to implication (relying on the model to infer what was never said).

**The compression/expansion asymmetry:** humans compress meaning into visuals and implications; AI expands prompts into outputs. A small ambiguity in input produces large variation in output. This is why vague briefs produce inconsistent results — it's not randomness, it's the model filling underspecified space with training defaults.

---

## The Communication Hierarchy

**For most tasks:** words and examples.

**For technical tasks:** code and examples.

Examples stay constant across both. They're the one format that works everywhere — showing one concrete instance of what you want removes the translation problem entirely, for both human and model.

Everything else is a more structured form of words or a more explicit form of examples:

| Format | What it actually is |
|--------|-------------------|
| Schema / typed output | Words made formally structured |
| Tool definitions | Words made formally structured |
| ADR | Words with explicit reasoning structure |
| Few-shot examples | Examples made explicit |
| Type signatures | Code examples made formal |
| System prompt | Words with persistent scope |

None of these replace words and examples. They're refinements for when words alone are too ambiguous and the cost of misinterpretation is high.

---

## The Core Decision: How Much Precision Do You Need

**Rough input is fine when the output is cheap to correct.**

A rough sketch gets you to a testable prototype in minutes. Wrong assumptions surface when you run it — and a working piece of software is a more precise input than any brief. The iteration is the process.

Precise input matters when wrong assumptions are expensive — they compound, aren't visible until late, or require significant rework.

| Situation | Optimise for |
|-----------|-------------|
| Testable output exists (prototype, draft) | Speed of input — get to the output fast, correct from there |
| Output isn't testable until complete | Precision of input — wrong assumptions won't surface until it's too late |
| Autonomous agent acting without review | Precision — mistakes compound without a correction loop |

---

## Where Visuals Fit

Visuals are valid inputs. How useful they are depends on what the model can read from them.

**Structure hierarchy — most to least parseable:**

| Level | Example | What the model reads |
|-------|---------|---------------------|
| Semantic markup | Mermaid, PlantUML, OpenAPI | Text directly — no inference |
| Named elements | Excalidraw JSON, Figma layers | Component names and relationships |
| Vector without labels | Unlabelled SVG | Shapes exist but nothing to read |
| Raster with legible text | Clean Figma screenshot | Labels via vision — spatial precision lost |
| Raster without labels | Hand-drawn sketch, whiteboard photo | Model infers everything |

**For prototyping and ideation:** rough sketches are valid. The model fills UI gaps with reasonable defaults — patterns it's seen in training. Wrong assumptions get caught when you run the output. Speed of input beats precision of input here.

**For architecture and system design:** visuals are primarily thinking tools. Drawing forces decisions. The output of that thinking — the decisions themselves — is what you send the model, stated as words.

**Prose effectiveness by task type:**

| Task | Prose effectiveness |
|------|-------------------|
| Define goal or intent | High |
| Define content | High |
| Define constraints | High |
| Define layout concept | Medium |
| Define exact layout | Low |
| Refine a design | Very low |

Prose works for the semantic layer (what, why, constraints). It breaks at the spatial layer (where, how big, relative to what). For anything in the bottom half of this table, use a visual input and annotate it — don't describe it.

**The transfer step:** when converting a picture to words, describe what the picture *decided*, not what it *shows*.

```
Bad: "There's a user connected by an arrow to an API gateway,
      which connects to three services."

Good: "All requests route through a single API gateway.
       The gateway handles auth — services do not.
       Services cannot call each other directly."
```

Or: hand the picture to the model and ask it to extract the decisions, then verify and correct. The model is good at that step.

---

## The Design Process → Model Input

Sketches and Figma aren't competing formats — they belong to different stages of the same process. Each stage produces a better model input than the last.

| Stage | Purpose | Best model input |
|-------|---------|-----------------|
| Ideation / as-is mapping | Work out what you think | Rough sketch + behavioural brief |
| Lo-fi wireframe | Structure defined | Figma lo-fi export + behavioural annotations |
| Hi-fi design | Visual decisions made | Figma hi-fi with labelled components + constraints |
| Build handoff | Implementation-ready | Code Connect export + brief |

Getting sketches into the model fast matters — friction here means the step gets skipped. Use whatever gets the sketch into the model with least resistance.

---

## How to Upgrade a Rough Sketch

When the prototype keeps missing the mark, more annotation pays off before the next iteration.

**1. Label everything**
Every box gets a component name. Every arrow gets a verb. If you don't know what to call something, that's a signal you haven't decided what it is yet.

**2. Annotate behaviour and constraints, not appearance**
Write next to components what they do, what they must not do, edge cases:
- "Validates on blur, not on submit"
- "No inline errors — summary only at top"
- "Empty state if no results"
- "This updates that in real time"

Skip annotations about colour or style — those belong in a separate style reference.

**3. Number sequences**
If the sketch shows multiple states or screens, number them and write one sentence per step on what triggers the transition. Spatial layout doesn't communicate sequence — a numbered annotation does.

**The tool upgrade:** use anything that outputs labelled, structured markup rather than a raster image — Excalidraw, Whimsical, Figma wireframe kit. Structure survives as text, not just pixels.

---

## Ranking by Task

The optimal input depends on the task, the stage, and how expensive wrong assumptions are.

| Task | 1st | 2nd | 3rd | Avoid |
|------|-----|-----|-----|-------|
| UI prototype | Sketch + behavioural brief | Examples of target UI | Conversational brief | Semantic markup — overkill |
| UI production | Annotated wireframe + brief | Examples + brief | Conversational brief | Unlabelled sketch |
| System architecture | Words + constraints | Mermaid diagram | ADR | Sketch — layout irrelevant |
| Code generation | Type signature | Examples of target pattern | Conversational brief | Sketch |
| Debugging | Error output | Error + reproduction case | Conversational description | Anything without the actual artefact |
| Content / writing | Example in target voice | Style guide + examples | Conversational brief | Schema |
| Agentic workflow | Tool definitions + constraints | Step list + constraints | Conversational brief | Rough input — too risky |
| Decision / strategy | Current leaning + constraints | Written criteria | Conversational exploration | Schema |
| Brainstorming | Problem + what you've ruled out | Conversational | Constraints list | Schema or sketch — both constrain too early |

**Examples appear in the top two for almost every task.** They're the one constant.

---

## The Core Workflow

```
Think (words, conversation, sketches — whatever helps)
→ Formalise (state decisions as explicit words or code)
→ Execute from the formalised input, not the conversation
```

The formalisation step is where assumptions surface. Skipping it and executing directly from conversation is where most errors originate — apparent agreement that diverges in output.

**The test:** could someone pick this up without reading the conversation and execute the task correctly? If yes, it's formalised. If they'd need the conversation to fill gaps, it isn't.

---

## The Three Interaction Modes

| Mode | Use when | Primary input |
|------|----------|---------------|
| **Specify and Execute** | Repeatable, output shape knowable, errors costly | Code, schemas, explicit constraints |
| **Show and Iterate** | Nuanced, hard to describe, exploratory | Examples, rough visuals, conversation |
| **Narrate and Formalise** | Complex, novel, multi-step | Words → decisions → execute |

---

## Human Instinct Gaps

| Instinct | Why it fails | Fix |
|----------|-------------|-----|
| Rely on implication | Model doesn't infer — fills gaps from training data | State it explicitly |
| Rely on shared context | No session memory by default | Persistent context files |
| Describe instead of demonstrate | Description is ambiguous | Show one example |
| Discuss then execute | Apparent agreement diverges in output | Formalise before executing |
| Assume a picture communicates structure | Model infers shape — may not match your intent | Label it, or extract the decisions as words |

---

## What Persists vs What Resets

Everything resets between sessions unless explicitly stored.

| What | Where to store it |
|------|------------------|
| Project conventions | AGENTS.md or CLAUDE.md |
| Style and voice | A style guide file with examples |
| Architectural decisions | ADRs in references/ |
| Repeated instructions | Promote to persistent context — don't restate each session |

The highest-ROI habit: when you find yourself re-explaining something for the second time, write it into a persistent file instead.

**Why this matters beyond convenience:** the model doesn't converge across turns the way a human collaborator does. A human builds continuity; the model re-samples from the input each time. Persistent context files (AGENTS.md, brief.md) are the engineered substitute — they hold the goal state externally so the model doesn't drift between sessions.
