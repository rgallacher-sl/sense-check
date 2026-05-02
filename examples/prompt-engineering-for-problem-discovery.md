**Problem type:** Using prompt engineering to drive problem discovery and produce a handoff-ready problem statement

**Session length / steering effort:** ~30 min, minimal corrections — the prompts did the steering

---

**Prompts that didn't work**

Starting with a vague concept ("portable context idea") required two rounds of unpacking before the real problem surfaced. The initial framing led to an ABC options list rather than genuine discovery.

---

**What steering was needed**

The pivotal prompt was delegating the discovery method entirely to the model rather than answering direct questions:

> "Interview me until you have 95% confidence about what I actually need, not what I think I want"

This shifted the model from answering to interrogating. Without it, the session would have converged on a surface-level solution (file sync) rather than the real need (behaviour portability).

---

**Prompts that worked**

**For delegating discovery:**
> Interview me until you have 95% confidence about what I actually need, not what I think I want

**For surfacing assumption-probing questions:**
> Generate questions I should ask going into this. Not from a facilitation template or checklist — from the stance of someone who knows which assumptions usually go untested and which ones derail everything when wrong. Include a mix: some that establish the basics, some that probe assumptions. For each question, note what it's probing. If I could only ask 5, which 5 matter most?

**For finding blind spots:**
> What questions haven't been asked yet? What would an expert in this domain ask that hasn't come up? Look for hidden dependencies, integration risks, and operational concerns that only appear in practice. Surface the questions that should be answered before proceeding — not the ones already on the table.

**For producing a handoff-ready problem statement:**
> Take everything we've discussed and form a problem statement for Claude to pick up in a new chat. The purpose of that new chat will be to carry out the second diamond in the double diamond process. We have not come to any consensus about solutions yet.

---

**What to watch for**

The model will converge on a solution prematurely if the problem space isn't held open. The explicit constraint — "we have not come to any consensus about solutions yet" — is doing real work in the handoff prompt. Without it, the second diamond chat will open with a solution already implied.

Short or unclear answers mid-interview reduce output quality. "Nah I cbf" at a critical branching point produced a weaker question set. Precise answers to interview questions produce a tighter problem statement.

The strongest prompt engineering habit demonstrated: using prompts to shape the model's *process*, not just ask it questions. Delegating the method ("interview me until...") produces better discovery than answering direct questions one at a time.

---

**Reusable pattern**

1. Set the bias constraint upfront ("no decisions agreed, I want this conversation unbiased")
2. Delegate the discovery method ("interview me until 95% confident")
3. Ask for assumption-probing questions with stance framing ("not from a template — from someone who knows what goes untested")
4. Ask for blind spots explicitly ("what questions haven't been asked?")
5. Produce the handoff with a process frame and an explicit no-solution constraint
