# Design System Component Build

How to turn existing designs into design-system-ready components — from visual audit through to tested, tokenised, Chromatic-baselined output.

---

## When to use

- Starting a design system from scratch with existing sites as the visual reference
- Extracting a component from a live project into the design system
- Migrating an ad-hoc UI implementation into a tokenised, reusable component

---

## Phase 1 — Extract the visual DNA

Before writing a single token or component, audit the existing designs to understand what's actually there.

**What to look for in existing sites/CSS:**
- How many `:root` blocks exist and whether they contradict each other
- Hardcoded hex values — group them into colour families (neutrals, brand, feedback)
- Hardcoded spacing values — identify the implicit scale (4px, 8px, 12px, 16px...)
- Hardcoded border-radius, font sizes, font weights, shadows
- Values that appear more than once = candidates for tokens
- Values that appear once = probably component-specific, not tokens

**The distinction between value and intent:**
An existing codebase might use `#2b4d6f` for buttons and `--p-base` for that same colour. The design system doesn't port the naming — it ports the *values* and assigns *semantic intent*. What does `#2b4d6f` mean? It's the interactive colour. Name it accordingly.

**Output of this phase:**
- A candidate list of primitive values (hex, rem, px)
- A candidate list of semantic intents (text-primary, interactive-default, surface-subtle...)
- A list of gaps — values used in the existing site that don't fit the scale, or intents that have no consistent value

---

## Phase 2 — Define the token architecture

Tokens have two layers:

**Primitives** — name the thing, not its use:
```
--color-petrol-500: #2b4d6f
--space-4: 16px
--radius-md: 6px
```

**Semantic** — name the intent, reference a primitive:
```
--color-interactive-default: var(--color-petrol-500)
--color-text-primary: var(--color-neutral-900)
```

**Rules:**
- Components consume semantic tokens only — never primitives directly
- Primitive palettes are per-brand; semantic layer is the stable contract across all brands/themes
- Naming: use the format `--category-role-modifier` (e.g. `--color-feedback-danger-border`)
- Once a semantic token name is used by a consuming project, treat it as a public API — renaming is a breaking change

**Theme architecture:**
```
[data-theme="brand-light"]  →  brand primitives wired to semantic tokens
[data-theme="brand-dark"]   →  same primitives, dark surface values
```

---

## Phase 3 — Token review checkpoint

Before any component work, review all extracted tokens with the stakeholder/owner:

- [ ] All primitive values traceable to the source (no invented values)
- [ ] Semantic names communicate intent clearly
- [ ] Radius scale agreed (xs/sm/md/lg/circle — no pill token; pill is a component concern)
- [ ] Dark mode palette values agreed (surface, text, border at minimum)
- [ ] Gaps from Phase 1 are resolved or explicitly deferred
- [ ] Naming is frozen — consuming projects can begin after this point

---

## Phase 4 — Migrate the source to design system tokens

Before building components, wire the existing site to the new token set. This validates completeness — gaps surface here, not during component work.

1. Import `tokens/index.css` + the theme file at the top of the existing site's CSS
2. Do a full find-and-replace pass: every hardcoded hex, spacing value, font-size → `var(--token-name)`
3. Document any token that doesn't exist yet — add it before closing this phase
4. The site should render identically after migration (no visual change — only CSS variable references changed)

**Acceptance:** no hardcoded values remain; site renders correctly; linter (stylelint) enforces this going forward.

---

## Phase 5 — Component state inventory

For each component to build, define the full state matrix before writing code:

- Variants (primary, secondary, ghost...)
- Sizes (sm, md, lg)
- Interaction states (resting, hover, focus-visible, active, disabled, loading)
- Data states (error, empty, read-only)
- Composition states (with label, with icon, with helper text...)

This prevents missing states during implementation and drives the test list and story list.

---

## Phase 6 — Build the component (TDD)

**Write tests first (red phase):**

`ComponentName.test.tsx` — cover:
- Renders without crashing
- Core prop behaviour (variants, sizes)
- Interaction events (onClick, onChange...)
- Disabled state blocks interaction
- Error / data states render correctly
- ARIA attributes (aria-invalid, aria-describedby, aria-hidden on decorative elements)
- forwardRef works (inputs, buttons — yes; labels — no)
- className merge doesn't clobber internal classes
- Prop passthrough

Confirm tests fail before implementing.

**Implement (green phase):**

`ComponentName.tsx`:
- Extend the native HTML element's attribute interface (`React.ButtonHTMLAttributes`, etc.)
- `forwardRef<HTMLElement, Props>` when the consumer may need a ref
- `useId()` for stable aria IDs (don't require consumers to manage IDs)
- `aria-invalid` only when error is present — omit entirely otherwise, don't set to `false`
- Required indicators: `aria-hidden="true"` on the asterisk; `aria-required` on the associated input

`ComponentName.module.css`:
- Semantic tokens only — no hardcoded values
- Cover every state from the inventory
- `color-mix()` for semi-transparent focus rings: `color-mix(in srgb, var(--color-focus-ring) 25%, transparent)`

---

## Phase 7 — Stories and visual baseline

`ComponentName.stories.tsx`:
- One story per meaningful state
- Each story = one Chromatic visual test target
- a11y addon runs automatically — no violations is part of acceptance

Capture the baseline:
```bash
pnpm chromatic
```

Future drifts are flagged in the Chromatic UI before merge.

---

## Acceptance criteria (per component)

- [ ] Tests pass (`pnpm test`)
- [ ] TypeScript clean (`pnpm typecheck`)
- [ ] No hardcoded values in CSS
- [ ] All states from inventory covered in stories
- [ ] axe-core shows no violations
- [ ] Chromatic baseline captured
- [ ] Barrel export registered in `src/index.ts`

---

## Reference sources for styling decisions

- **The existing site (e.g. ai-practice)** — visual reference for colour, personality, and vibe
- **Established design systems** (GOV.UK, Carbon, Radix) — state coverage and accessibility patterns
- **Never port styling directly from other in-progress projects** — they may not be refined enough to be authoritative

Token values come from the extraction (Phase 1). Token names are defined by the design system. Never port naming conventions from source sites.
