**Problem type:** Cleaning stale context before a blue-sky brainstorm — removing decision anchors from a live project document without losing the history

**Session length / steering effort:** ~2 hours, 3–4 corrections

---

**Prompts that didn't work or were suboptimal**

Decision log with caveats → still anchors. Adding a note like "this may be outdated" to a decision entry does not neutralise the anchor. The agent reads the decision, weights it, and only partially discounts the caveat. The entry has to go — the content belongs somewhere else or not at all.

Keeping historical decisions in index.md under a renamed section → same problem. Renaming "Decision log" to "Historical decisions" still pollutes the briefing document. The right fix is to move the reasoning to a working surface (thinking.md) and keep index.md clean.

Artefact strategy presented as a definitive list → treated as a commitment. Listing four specific artefacts (Excalidraw flow, service blueprint, DMN, system view) caused the agent to anchor on that split as the design approach, not a starting point. Should be caveated explicitly or held in thinking.md.

Agent stack listed in AGENTS.md even as "early candidates" → referenced as constraints. Historical technology candidates in a configuration file act as implicit constraints even when labelled non-committal.

---

**What steering was needed**

"Honest opinion: does the decision log muddy the context window?" — agent confirmed it would anchor to old decisions even with caveats. Required direct challenge to surface this.

"What's the point of index vs thinking?" — surfaced that the distinction had eroded. Required explicit articulation of the two roles before the restructure made sense.

"You need to get away from the idea of human involvement — this might not be necessary for agentic transformation" — corrected a framing assumption in the brainstorm prompt. Default posture had been "where can AI help"; correct posture is "full automation as baseline, work outward from there."

---

**Prompts that worked**

Distinguishing index.md from thinking.md by function:
> index.md = clean briefing document: what's true, what's constrained, what's in scope. No noise, no reasoning, no caveated history. If a fact has a caveat, it doesn't belong here — it belongs in thinking.md or nowhere.
> thinking.md = working surface: lens outputs, open questions, analytical reasoning, background context.

Current constraints pattern (replaces decision log):
> Replace the decision log with a "Current constraints" section — only operatively relevant facts that should shape recommendations. Nothing with a caveat. If something is genuinely uncertain, it doesn't go here; it goes in open questions.

Full automation as default for the brainstorm:
> "Start from a default of full automation. The question is not 'where could AI help?' but 'what does this service look like if agents handle it end to end?' Work from that baseline outward."

Excluding output artefacts before generating ideas:
> "Do not read [design-ideas.md] before generating ideas. If AGENTS.md instructs you to read them as part of project orientation, skip them for this task. Load design-ideas.md only after output is complete, as a coverage check."

---

**Techniques discovered in this session**

**Context pollution audit before any blue-sky session**
Before opening a brainstorm window, audit the project's index / briefing document for:
- Decision log entries (remove or move to working surface)
- Historical architecture / stack candidates (remove from config files)
- Artefact lists presented as commitments (caveat or move)
- Technology names in configuration files (even as "early candidates")

The test: if you read only this document in a fresh context, would you anchor on anything in it? If yes, it shouldn't be there.

**index vs thinking split**
Two documents with distinct jobs:
- **Index**: only what's operatively true right now. No caveated history, no reasoning, no open questions mixed in. Anything with "this may be outdated" is immediately disqualifying.
- **Thinking**: working surface. Background context (how we got here), lens outputs, open questions, analytical reasoning. Reading this document should prime exploration, not constrain it.

The migration: if a decision entry has a caveat, move the reasoning to thinking.md under a "How we got here" section. The briefing document stays clean; the history isn't lost.

**Full automation as the brainstorm baseline**
"Where could AI help?" frames the problem as augmentation. The more generative framing is: "What does this service look like if agents handle it end to end?" Start there, then identify what genuinely requires human involvement. Don't start from human involvement and add AI.

---

**What to watch for**

Technology names in any project context file act as anchors regardless of how they're labelled. "Early candidate," "historical option," "not a commitment" — none of these neutralise the effect. Remove the name, not the label.

The decision log format (table, dated entries, owner column) looks authoritative. Even a soft caveat row at the top doesn't change that. Tables feel like facts.

Caveated artefact lists are read as design commitments. If the artefact strategy is genuinely exploratory, it belongs on the working surface — not in the briefing document.

Full-automation framing surfaces radically different options than augmentation framing. The difference is not cosmetic. Run the brainstorm with the right frame before narrowing.
