# Spec: sense-check

## Objective

A personal AI-powered thinking partner for UX, product management, and software development work — and broader life decisions.

**The problem it solves:** When working through complex problems, it's easy to get trapped in your own framing, miss blind spots, or default to shallow thinking. Googling frameworks gives you theory. Colleagues give you opinions. sense-check gives you a reasoned challenge rooted in *your specific context*.

**Who it's for:** Ryan — a UX/product/dev practitioner who wants a tool that thinks *with* him, not at him.

**Core loop:**
1. Describe what you're working on (text, diagrams, uploaded docs)
2. The agent reasons across your context and its accumulated knowledge
3. It challenges your assumptions, surfaces blind spots, and helps you get into the right problem-solving mode (analytical, creative, strategic, etc.)
4. Outputs are specific and grounded — not generic best practice, not framework theatre

**What it is not:**
- A framework library (it doesn't just point at frameworks, it applies them)
- A yes-man (it pushes back)
- A stateless chatbot (it knows where you left off)

---

## Success Criteria

The tool is working when:

- [ ] You can describe a messy, half-formed problem and get a response that feels like it was written *for that problem*, not copied from a textbook
- [ ] It challenges your framing when your framing might be wrong — before executing on a bad assumption
- [ ] It catches things you didn't mention and didn't know you'd missed
- [ ] It reads the situation correctly — exploration vs. decision vs. execution — and responds in the right gear, or flags if your gear seems wrong
- [ ] It knows what project you're in, what you've discussed before, and doesn't make you re-establish context every session
- [ ] You can bring a diagram or document and it engages with the actual content, not just the fact that you uploaded something

**Anti-goals (explicit failure modes to avoid):**

- **Sycophancy** — validates your existing plan without challenge
- **Generic output** — advice that could apply to anyone in any situation
- **Framework theatre** — names and describes a framework without applying it to your actual problem
- **Context blindness** — responds as if your uploaded materials and project history don't exist

---

## Core Concepts

### Projects
A container for a body of work. Has a name, description, and accumulated context (notes, documents, diagrams, prior conversations). The agent should be aware of project context automatically when you're working within one.

### Knowledge / Framework Materials
The agent's thinking toolkit — notes from books, frameworks, checklists, lenses, heuristics. These are not a menu to pick from; they're knowledge the agent has internalised and reasons with. They inform *how* the agent thinks, not what it shows you.

### Sessions / Queries
A conversation or exchange within a project. Should persist so the agent can reference prior sessions. You shouldn't have to re-explain where you are.

### Context Inputs
What you bring to a query: free text description, uploaded images/diagrams, attached documents. All of these are first-class inputs the agent must engage with substantively.

---

## Interaction Model

**Input:** Freeform description of what you're working on — no required structure, no mode-setting, no template to fill in.

**Agent behaviour:**
- Infers the type of thinking needed (exploratory, evaluative, generative, critical) from what you describe
- Draws on project history and stored knowledge without being asked
- Challenges assumptions directly and specifically — not "have you thought about users?" but "you're assuming the problem is X, but your diagram suggests it might actually be Y"
- Flags when your framing seems off rather than just executing within a bad frame
- Surfaces blind spots as concrete gaps, not vague prompts
- Calibrates depth and volume of output — doesn't overwhelm, but doesn't let things fall through cracks

**Output may include:**
- A structured take on the problem
- Specific assumptions being challenged and why
- Things you haven't addressed that matter
- Suggested directions with rationale (not just options)
- Questions that would unlock the next step — asked sparingly, only when genuinely needed

---

## Architectural Principles

### API-first
The reasoning engine is a deployed service with an API. The web frontend is one client among many — not the product itself. This keeps the door open for:
- Mobile web (low-friction, on the go)
- Voice input via smartwatch or phone
- Query via other software (Slack, email, shortcuts, automations)
- Future native apps or integrations

Every surface is a thin client. The intelligence and context live in the API.

### Personal knowledge backbone
sense-check is the first in a family of personal tools (a smart todo tool is planned). All of these tools are centred around one person's life and context — so the API is not just a deployment detail, it's a shared backbone.

The goal is: **tell the system something once, and every tool that needs it has it.** Work situation, active projects, recent decisions, life context — stored once, available everywhere.

Practical implications:
- User context endpoints must be general-purpose, not sense-check-specific (e.g. "get user profile", not "get sense-check user profile")
- Future tools (todo, others) are additional clients of the same API — no code duplication needed
- sense-check standalone for now, but designed so the context layer is cleanly separable from sense-check-specific reasoning

### Multi-modal input is a first-class constraint
Framework materials exist in mixed formats: PDFs, handwritten or typed notes, images, diagrams. The system must handle all of these — not as edge cases but as expected input. This likely means a document ingestion pipeline with chunking and embedding (RAG) rather than passing raw files to the model at query time.

### Retrieval as context priming, not context replacement
Retrieved knowledge should surface at the top of the model's context to prime its reasoning — not to constrain it to only what was retrieved. This distinction determines whether the tool feels like a thinking partner or a narrow lookup engine.

**What this means in practice:** Retrieved chunks must be positioned in the prompt so the model reasons *from* them alongside its full training knowledge — not *from only* them. Naive RAG prompts ("here is the relevant knowledge, answer from this") cause the model to anchor on retrieved content and suppress its broader reasoning. The prompt architecture must explicitly preserve the model's generative range.

**Practical implication for prompt design:** Retrieved content should be framed as context that may be relevant, not as the authoritative source to draw from. The model's training data is not a fallback — it is the primary reasoner. Retrieval is the signal layer.

This is a non-negotiable architectural constraint. It must be designed into the prompt structure before the retrieval pipeline is built — retrofitting it later is unreliable.

---

## Open Questions (to resolve before tech spec)

1. **Knowledge ingestion pipeline** — PDFs, notes, images are the known formats. Are there others (Notion exports, voice memos, URLs)? This defines the ingestion pipeline scope.
2. **Secure redaction in the ingestion pipeline** — Sensitive data must be screened and redacted *before* any content is transmitted to an external API or model. Design must include: (a) a local, client-side pattern-matching stage (regex for deterministic PII — emails, phone numbers, keys, tokens) that gates transmission; (b) a user review step where flagged content is confirmed or overridden before upload; (c) a decision on whether nuanced/contextual PII (company names, codenames) is handled by a local model, left to user review, or accepted as a risk. Ingestion pipeline cannot send raw documents directly to the embedding or reasoning API.
3. **Hosting model** — Managed cloud (Vercel + Supabase) vs self-hosted VPS vs hybrid. Locks in early and is hard to migrate. Core tradeoff: ops burden vs. data control. Hybrid (local redaction + cloud storage + external AI API) is the current working assumption. See `knowledge/architecture/hosting-and-security.md` for full risk-to-design mapping.
4. **Hosting region** — EU/UK or US? UK GDPR applies to third-party PII in uploaded documents. EU-region storage (e.g. Supabase EU) required if documents contain others' personal data. Must be decided before any storage infrastructure is provisioned.
5. **Encryption at rest** — Which data must be encrypted: uploaded documents, extracted chunks, embeddings, session history. Likely all of it. Needs to be designed in before data model is finalised.
6. **Deletion** — Every stored document and its derived data (chunks, embeddings) needs a clear deletion path. Must be a first-class feature — not retrofitted. Relevant to UK GDPR right to erasure.
7. **Auth model** — API key per client (simple, works for automations and watch/voice) vs OAuth + session tokens for web. Token-based auth required if non-browser clients are ever added. Must be decided before any client surfaces are built.
8. **Prompt injection protection** — Document content must never be passed raw into the system prompt. Ingestion pipeline needs a sanitisation/isolation layer. Must be designed before ingestion pipeline is built.
9. **Frontend MVP scope** — Needs roadmap/priority work before committing. To be resolved after architecture planning.
10. **Knowledge retrieval strategy** — What retrieval approach fits the query patterns? Options: pure semantic search (vector similarity), hybrid (semantic + keyword), or re-ranking. The right choice depends on whether queries are conceptual ("what frameworks apply here") vs. specific ("what did I decide about X"). Hybrid retrieval tends to outperform pure semantic for mixed query types. Must be decided before the embedding pipeline is built — it affects chunking strategy, metadata schema, and index design. See `sense-check/playbooks/agent-context-architecture.md` for fuller context on retrieval architectures. **Constraint:** whichever strategy is chosen, it must support the priming-not-replacement prompt architecture described in the Architectural Principles section — the retrieval strategy and prompt design are coupled decisions.
11. **Agent model** — Claude API directly, or through a framework (Vercel AI SDK, LangChain, etc.)?
11. **Voice/watch input** — Is this MVP or later? Shapes whether the API needs a voice-optimised endpoint from the start.
12. **"Other software" integrations** — Which tools are most valuable as entry points? (Slack, iOS Shortcuts, email, Raycast, etc.)

---

## Out of Scope (for now)

- Multi-user / sharing
- Mobile native app
- Real-time collaboration
- Public-facing features

---

## What comes next

1. Answer the open questions above
2. Write the tech spec (stack, data model, project structure, commands)
3. Break into tasks and build
