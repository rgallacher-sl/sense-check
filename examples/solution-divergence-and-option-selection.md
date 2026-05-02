**Problem type:** Evaluating solution options for a new product — divergence, stress-testing, and selection without anchoring

**Session length / steering effort:** ~2 hours, multiple lenses applied sequentially across separate prompts

---

**Prompts that didn't work or were suboptimal**

Presenting the tier list before blind idea presentation → wrong order. I showed ratings and rankings first; the user then had to ask to hear the ideas blind. This biases reactions. The right order is blind presentation first, tier list after as a comparison tool.

Triggering lenses one at a time reactively → divergence, domain reframe, and survivorship bias were separate exchanges initiated by the user naming them. They could be planned upfront, though sequential has a real benefit: each lens gets space without outputs bleeding into each other.

Anchoring on the agreed direction before divergence → the session established the consensus solution early ("what's the solution"), then diverged. This framed alternatives as departures from X rather than independent candidates. If the goal is genuine exploration, don't name the consensus first.

---

**What steering was needed**

Explicitly naming the lens — "divergence lens," "domain reframe," "survivorship bias" — these are manual triggers and don't fire automatically. The user had to name each one.

Asking for blind presentation: "present me each just as an idea without rating or biasing, in a random order, one by one" — without this instruction I default to presenting with my own framing attached.

---

**Prompts that worked**

Domain reframe (verbatim):
> "How would someone from an adjacent field approach this problem? Identify the field most likely to have solved an analogous version — not the obvious domain, a genuinely different one. What methodology or heuristic from that field applies here that wouldn't emerge from staying inside the current domain?"

Survivorship bias (verbatim):
> "Who has tried this and failed? What do those failures have in common? The examples visible to you are the ones that worked — they're not representative. What conditions made the successes possible that may not apply here?"

Blind presentation:
> "present me each just as an idea without rating or biasing, in a random order, one by one"

---

**Techniques discovered in this session**

**Instinct-before-diverge sequence**
Ask "what would you do — don't decide anything yet" before triggering the divergence lens. Surfaces the AI's natural instinct without anchoring the session on it as the established direction. After divergence and blind reactions, reveal the instinct: does anything from the divergence change it?

Sequence:
1. What would you do? (instinct, no commitment)
2. Divergence lens (independent of the instinct)
3. Present ideas blind one by one
4. Here's what I instinctively said — does that change anything?
5. Tier list as comparison

**Presenting the AI's own output back without attribution**
When asking the AI to react to a list of ideas, don't tell it which ones it generated or how it previously rated them. The AI anchors on prior framing if it knows it generated something — presenting its own outputs blind surfaces more honest reactions. The user applied this in this session: read the tier list only after reacting to all ideas blind.

**The basket / "bank that" pattern**
When accumulating decisions or keepers across a long session, ask the AI to maintain a running list in a file. Say "bank that" to add an item. At the end, the file is the artefact — not the chat. Solves the problem of good decisions being buried in a long conversation with no way to retrieve them without re-reading everything.

---

**What to watch for**

Sequential lenses preserve focus — don't combine them into one prompt if the outputs matter individually. Simultaneous lenses risk muddying the output.

The domain reframe lens works best when you push past the obvious adjacent field. The first candidate is usually too close (design, software, UX). Push for a field that would surprise you — the methodology transfer is more valuable when the distance is greater.

Survivorship bias on AI tools is a reliable prompt. Failed products quietly shut down and aren't visible. Asking "who tried this and failed" consistently surfaces failure modes that "what are the risks" misses.

Consensus first vs diverge first depends on goal: consensus first is better for stress-testing alternatives against a known answer. Diverge first is better for genuine exploration where you don't want the obvious answer in the room.
