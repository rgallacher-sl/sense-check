---
type: personal
---

# Design System Component Build

How to turn existing designs into design-system-ready components.

---

## When to use

Starting a design system from an existing site, or extracting ad-hoc UI into a tokenised, reusable component.

---

## Phase 1 — Audit the existing site

- Count `:root` blocks — multiple blocks = ad-hoc token system, proceed carefully
- List every hardcoded hex, spacing value, font size, radius, shadow
- Group colours into families (neutrals, brand, feedback)
- Values appearing more than once → token candidates
- Values appearing once → probably component-specific, not tokens
- Note gaps: values with no consistent equivalent, or intents with no clear value

**Key decision:** Port the *values*, not the naming. `--p-base: #2b4d6f` becomes `--color-interactive-default`. Source names stay in the source.

---

## Phase 2 — Define the token layers

**Primitives** — name the thing:
```
--color-petrol-500: #2b4d6f
--space-4: 16px
--radius-md: 6px
```

**Semantic** — name the intent:
```
--color-interactive-default: var(--color-petrol-500)
```

- Components consume semantic only — never primitives
- Naming format: `--category-role-modifier`
- Primitive palettes are per-brand; semantic layer is the stable contract across all brands
- Brand layer (display fonts, editorial tokens) is optional — only include it for personal themes, not work/client themes
- No `--radius-pill` — pill is a component concern (`border-radius: 999px` in the component CSS)

**Theme = brand × mode:**
```
personal-light  →  personal primitives + brand layer wired to semantic
personal-dark   →  same, dark surface values
workco-light    →  work primitives, no brand layer
```

---

## Phase 3 — Token review checkpoint

Before any consuming project touches the tokens — freeze the names.

- [ ] All values traceable to the source
- [ ] Semantic names communicate intent (not just describe the value)
- [ ] Radius scale agreed
- [ ] Dark mode surface/text/border values agreed
- [ ] Gaps resolved or explicitly deferred

**Once a consuming project references a token name, renaming it is a breaking change. Adding tokens is always safe.**

---

## Phase 4 — Migrate the source first

Wire the existing site to the new tokens **before** building components. Gaps surface here, not mid-component.

1. Import `tokens/index.css` + theme file into the existing site
2. Replace every hardcoded value with `var(--token-name)`
3. Any missing token → add it now, don't defer
4. Site renders identically after migration (only CSS variable references changed)
5. Add stylelint to block hardcoded values going forward

**For vanilla HTML sites (e.g. a portfolio):** import tokens via `<link>`, toggle dark mode with `data-theme` attribute. No build step needed. The design system's React components are for React products — static sites get tokens only.

---

## Phase 5 — State inventory

Before writing any component code, map the full state matrix:

- Variants (primary, secondary, ghost...)
- Sizes (sm, md, lg)
- Interaction states (resting, hover, focus-visible, active, disabled, loading)
- Data states (error, empty, read-only)
- Composition states (with label, with icon...)

This list drives the test file and story file.

---

## Phase 6 — TDD build

**Write tests first, confirm they fail, then implement.**

Tests to cover:
- Renders, core props, interaction events
- Disabled blocks interaction
- Error/data states and ARIA wiring (`aria-invalid`, `aria-describedby`)
- `aria-hidden` on decorative elements (required asterisk etc.)
- forwardRef (inputs, buttons yes — labels no)
- className merge, prop passthrough

Implementation notes:
- Extend native HTML attribute interfaces (`React.ButtonHTMLAttributes` etc.)
- `useId()` for stable ARIA IDs — don't make consumers manage IDs
- `aria-invalid` only when error present — omit entirely otherwise
- CSS: semantic tokens only, every state covered
- Focus ring: `color-mix(in srgb, var(--color-focus-ring) 25%, transparent)`

---

## Phase 7 — Stories + baseline

- One story per meaningful state
- Run `pnpm chromatic` to capture the baseline
- Future visual drifts flagged before merge

---

## Acceptance (per component)

- [ ] Tests pass
- [ ] TypeScript clean
- [ ] No hardcoded CSS values
- [ ] All states in stories
- [ ] No axe-core violations
- [ ] Chromatic baseline captured
- [ ] Exported from `src/index.ts`

---

## Reference sources

- **Existing site** — colour, personality, vibe
- **Established systems** (GOV.UK, Carbon, Radix) — state coverage, a11y patterns
- **Avoid in-progress projects as styling references** — not refined enough to be authoritative
