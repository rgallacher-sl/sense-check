---
name: design-systems-in-the-ai-age
description: How to build and manage design systems that serve both humans and AI agents — covers architecture, component contracts, token strategy, MCP exposure, eval, and governance
type: playbook
---

# Design Systems in the AI Age

A playbook for building and managing design systems that work for humans *and* machines. Relevant when starting a new system, auditing an existing one, or deciding how to evolve one as AI tooling becomes a primary consumer.

---

## The fundamental shift

Design systems were built for human consumers: designers reading docs, developers copying patterns. AI agents are now also consumers — and they work differently.

A human can infer intent from a component called `BlueBox`. An agent cannot. A human can tolerate ambiguous documentation and fill the gaps with judgement. An agent fills gaps with hallucination.

The shift required: from a system built on *implicit shared understanding* to one built on *explicit structured data*. The goal of the design system doesn't change — enable teams to build at scale without losing quality — but the definition of "structured" expands to include machine-readability.

---

## Why AI tools currently fail with design systems

Three failure modes, in order of how often they appear:

**1. Semantic drift (the amplification problem)**
Iterative AI-assisted design degrades coherence. A minor prompt change causes the agent to reset decisions made earlier in the session. The design drifts away from itself. Teams abandon refinement and start over. Root cause: the agent has no stable structural reference to constrain its decisions.

**2. Gulf of execution**
Users can't express design intent in machine-parseable terms. "Modern," "trustworthy," "clean" are too ambiguous. The agent makes thousands of implicit decisions about layout, spacing, and colour — without guidance, it defaults to its training distribution, not your system.

**3. Gulf of evaluation**
When an agent generates UI, users can't tell *why* it made specific choices or whether those choices align with the system's intent. The reasoning is opaque, so review becomes subjective ("that doesn't feel right") rather than verifiable ("that violates the density contract").

None of these are model failures. They are structure failures. Better prompting is a workaround, not a fix.

---

## The four-level semantic hierarchy

For large or multi-team systems, structure design semantics across four levels so AI can reason from intent down to implementation. Changes at higher levels should cascade down.

| Level | Scope | What lives here |
|-------|-------|-----------------|
| Product | Why the product exists | Description, target user, goals, constraints |
| Design System | The visual and interaction language | Style direction, colour system, typography, mood, tone of voice |
| Feature | What a screen or flow needs to do | Function, content model, information architecture |
| Component | How a single element behaves | Type, states, interactivity, props, composition rules |

**Vertical influence:** A change at Product level (e.g. new accessibility requirement for older users) must cascade to Design System (higher contrast ratios) and Component (larger touch targets, clearer labels). If these connections aren't documented, AI tools will implement changes inconsistently.

**Horizontal coherence:** Within a level, values must be consistent. "Information-dense" and "minimalist" are a conflict. "Warm mood" must align with the colour palette. Flag these conflicts explicitly — don't leave agents to resolve them through guessing.

**Scale note:** For a small or solo system, the Product and Feature levels add overhead without much return. Focus on Design System and Component levels. Add the others when you have multiple teams or products consuming the same system.

---

## Component architecture

### Naming

Name by function, not appearance.

| Avoid | Use instead | Why |
|-------|-------------|-----|
| `BlueBox` | `FeatureHighlight` | Agents need functional context, not colour |
| `GreenPill` | `StatusBadge` | Intent is more stable than visual style |
| `LargeButton` | `PrimaryAction` | Size can change; role doesn't |

### Prop contracts

Every prop is a documented parameter. For each prop, record:
- Type and allowed values
- Default value
- What it *signals* (not just what it does)
- Constraints and interactions with other props

Example: `appearance="danger"` should be documented as "signals a high-stakes or destructive action" — not just "renders red." The semantic meaning is what an agent needs to apply it correctly in a new context.

### Composition rules

Define explicit composition requirements. Agents need to know what's required, what's optional, and what's forbidden.

```
Modal
  required: ModalHeader, ModalBody
  optional: ModalActions
  forbidden: nesting another Modal
```

This prevents agents from generating structurally invalid compositions that pass visual inspection but break semantically.

### Accessibility contracts

ARIA roles, keyboard interaction patterns, and focus management should be explicit in the component contract — not treated as implementation details an agent can figure out. An agent generating a dropdown that doesn't implement roving tabindex, or a dialog that doesn't trap focus, produces code that passes visual review but fails users.

Document for each interactive component:
- ARIA role(s) and required attributes
- Keyboard interactions (what keys do what)
- Focus behaviour (where does focus go on open/close/select)
- Required ARIA relationships (e.g. `aria-labelledby` pointing to which element)

Headless component libraries (Radix, React ARIA, Base UI) make this easier because the accessibility contract is enforced by the library — the agent only controls styling, not interaction logic. This is part of why the layered architecture matters for AI-readiness: it reduces the ways an agent can silently break accessibility.

### Prop contract antipatterns

Two patterns that make component contracts invisible to agents:

**Spread props without documentation** — a component that accepts `...rest` or `...props` and passes them through is spreading an undocumented surface. Agents can't reason about what's valid. Make every prop that matters explicit; document what `...rest` receives (usually "standard HTML attributes for the root element").

**Barrel file exports** — `index.ts` files that re-export everything from a directory flatten the component structure and hide relationships. Agents lose the ability to infer which components belong together and how they compose. Prefer named imports from specific paths, or at minimum keep barrel files shallow (one level deep, not recursive).

### Variant definitions

For Tailwind-based systems, **CVA (Class Variance Authority)** is the dominant pattern for defining component variants. A CVA config is already a structured prop contract — it enumerates all valid variant combinations with their corresponding class sets:

```ts
const button = cva("base-classes", {
  variants: {
    appearance: { primary: "...", secondary: "...", danger: "..." },
    size: { sm: "...", md: "...", lg: "..." }
  },
  defaultVariants: { appearance: "primary", size: "md" }
})
```

An agent reading this can extract all valid `appearance` and `size` values reliably. It's more machine-readable than prose documentation because it's executable. If you're using Tailwind, CVA is your prop contract layer — don't maintain a separate doc for variants if CVA already defines them.

### JSDoc co-location

Prop contracts don't require a separate documentation system. JSDoc comments on TypeScript interfaces are picked up by language servers — which AI coding assistants also query. They appear in IDE autocomplete and live next to the code, so they can't drift silently.

```ts
interface ButtonProps {
  /**
   * Communicates the intent and risk level of the action.
   * Use `danger` for destructive or irreversible actions only.
   * @default "primary"
   */
  appearance?: "primary" | "secondary" | "danger"
}
```

This is the lowest-effort path to machine-readable prop documentation. No MCP, no build pipeline, no separate file to maintain. For solo or small systems, start here before investing in anything else.

### The "components as APIs" mental model

Components are endpoints: they have contracts, parameters, and purpose. This framing is useful for shifting how teams think about documentation.

Limit: unlike REST endpoints, component contracts are *conventions*, not infrastructure. They won't fail loudly when violated. The structure only works if it's kept current — which is a governance problem, not a technical one.

### Layered architecture

Separate behaviour from style. The Spotify Encore model:

```
foundational (tokens, primitives)
  → component styles (visual identity applied to structure)
    → component behaviour (interaction logic, accessibility, state)
```

Headless components (React ARIA, Radix, Base UI) are a practical implementation of this: they isolate interaction logic so the style layer can change without breaking behaviour. This reduces the surface area agents need to reason about and makes AI-generated style variants less likely to break accessibility or interaction contracts.

---

## Token strategy

Tokens are the layer agents most frequently get wrong. The fix is entirely in how you name them.

**Semantic names only.** Never expose colour-literal names to consumers.

| Avoid | Use instead |
|-------|-------------|
| `cherry-500` | `color-border-critical` |
| `blue-300` | `color-interactive-default` |
| `gray-100` | `color-surface-subtle` |

Semantic names are portable. An agent can apply `color-border-critical` correctly in dark mode, on a different platform, or in a component it's never seen — because the name communicates intent. `cherry-500` communicates nothing except a position in a palette.

**Token hierarchy:**
1. **Raw values** — the actual hex/rem/ms values. Internal only, never referenced by components directly.
2. **Semantic tokens** — named by purpose. This is what components reference.
3. **Component tokens** — optional; scoped overrides for a specific component. Use sparingly.

**Design Tokens Community Group (W3C) format** is the emerging standard for machine-readable token files. Tokens are expressed as JSON objects with `$value`, `$type`, and `$description` fields:

```json
{
  "color-border-critical": {
    "$value": "#d32f2f",
    "$type": "color",
    "$description": "Use for error states, destructive actions, and critical alerts. Never use for decorative emphasis."
  }
}
```

The `$description` field is the most underused feature in token files. It is free machine-readable context — an agent reading the name knows the intent, but the description tells it *when to apply it and when not to*. Write descriptions for every token that could be misapplied.

**The dark mode test.** Dark mode should require zero changes to component code if your token layer is correct. You swap a CSS variable file and everything adapts. If implementing dark mode forces you to touch component logic, your semantic layer is incomplete — components are referencing raw values somewhere. Use this as a validation test after any token audit.

**Style Dictionary** is the standard tool for managing and transforming tokens. It takes a token source (JSON/YAML) and compiles it to whatever format consumers need: CSS custom properties, Sass variables, JS objects, Swift/Kotlin constants. Using it means your token definitions are the single source of truth and format-specific files are generated, never hand-edited. Worth adopting early — retrofitting it onto an existing system is painful.

---

## Making the system accessible to agents (MCP and API exposure)

Structure alone isn't enough. The system also needs to *exist where agents operate*.

Current AI coding tools (Cursor, Copilot, Claude) don't browse your Figma file or read your Confluence docs. They work from what's in the context window or what they can query via tool calls.

**Model Context Protocol (MCP)** is the practical solution. An MCP server lets an agent query your design system programmatically — tokens, component specs, usage rules — rather than pattern-matching from screenshots or incomplete context.

Implementation options, roughly in order of effort:
1. **Structured JSON/YAML alongside components** — machine-readable specs co-located with the source code. Lowest effort; queryable by simple file reads.
2. **MCP server over component docs and tokens** — serves structured data directly into AI-powered IDEs. Tools like Figma's Dev Mode MCP or Supernova can do this for Figma-based systems.
3. **Custom MCP server** — full control; query by component name, token category, pattern type.

The goal is to move from agents *guessing* based on pattern-matching to agents *querying* based on structured contracts.

---

## Evaluating AI-generated output

You can't trust AI-generated components without a feedback loop. At minimum:

**Lint pass** — does the output conform to code conventions? Catches obvious violations automatically.

**Token compliance** — are all visual values using semantic tokens, not hardcoded values? Can be automated with a custom lint rule.

**Visual snapshot** — does the rendered output match the expected visual? Catches cases where structurally valid code produces visually wrong output.

**Composition audit** — are required child components present? Are composition rules respected? Harder to automate; may need manual review for complex components.

For larger systems, an AI-as-linter approach works: give an agent the component spec and the generated code, ask it to audit for conformance. This only works if the spec is accurate — drift in the spec produces false passes.

**The AI self-audit technique.** Before building a formal eval harness, use this cheaper diagnostic: give an agent access to your design system (via MCP or direct file reads) and ask it to implement a specific UI pattern from scratch. Where it goes wrong — wrong token, wrong composition, invented a variant that doesn't exist — tells you exactly where your documentation is ambiguous or missing. This is more diagnostic than a lint pass because it surfaces the *type* of misunderstanding, not just the presence of a violation. Run this periodically as the system evolves, not just at the start.

---

## Governance

This is where most AI-ready systems actually fail. The structure is built; the documentation drifts; agents start producing confidently wrong output; trust in the system collapses.

**The core rule:** documentation and implementation must change in the same commit. Never treat docs as a follow-up. A component with an outdated contract is worse than a component with no contract — it actively misleads agents.

**For team systems:**
- Own the token naming layer centrally. Distributed token authorship produces semantic inconsistency.
- Version tokens semantically (breaking / non-breaking) and communicate changes in agent-readable changelogs.
- Define what "done" means for a component: implementation + story + prop contracts + composition rules + token compliance.
- Train contributors to write documentation for machine readers, not just humans. This means: explicit types, no implied defaults, no "you'll know it when you see it" language.

**For solo systems:**
- Process is overhead. Discipline is the mechanism.
- The only governance rule that matters: update the docs before you close the PR.

---

## Rollout sequence

For a new system or a major AI-readiness audit, work in this order. Each step is a dependency for the next.

1. **Semantic token naming** — foundational. Everything else references tokens. Get this right first.
2. **Function-first component naming and prop contracts** — establishes the vocabulary agents use.
3. **MCP / API exposure** — only valuable once the underlying structure is solid. Exposing a poorly structured system just makes the wrong answers faster.
4. **Layered component architecture** — structural change, higher effort. Worth it for systems expecting heavy AI-generated variation.
5. **Eval harness** — validates that the above is actually working. Add this once you have enough components that manual review doesn't scale.
6. **Governance process** — the thing that keeps it working over time.

---

## Sources

- Spotify Encore case study: https://www.intodesignsystems.com/blog/how-spotify-design-system-ai-ready
- "Transitioning to AI-Ready Design Systems: A Semantic Framework for Machine-Readable Product Development" — Pierre Bremell
- Design Tokens Community Group: https://www.designtokens.org
