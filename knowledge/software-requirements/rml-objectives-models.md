---
name: rml-objectives-models
description: RML objectives models — Business Objectives Model, Objective Chain, KPIM, Feature Tree, Requirements Mapping Matrix — templates, when to use, when not to use, and common mistakes — load when scoping a software project, prioritising features, or linking requirements to business value
tags: [software-requirements, rml, objectives, business-objectives, feature-tree, kpim, scope]
---

# RML Objectives Models

Source: *Visual Models for Software Requirements*, Joy Beatty and Anthony Chen

Objectives models describe the business value of the system and help prioritise features and requirements. 65% of features are rarely or never used — objectives models exist to cut those features before they're built.

---

## Business Objectives Model

![Business Objectives Model](images/bom.webp)

**Purpose:** Defines business problems → objectives → product concept → success metrics. The first model created on any project. Keeps stakeholders focused on value throughout the project lifecycle.

**Template elements:**
- **Business problem** — issue preventing the business from achieving its goals
- **Business objective** — measurable target specifying when the problem is solved
- **Product concept** — vision of the solution; list of high-level features
- **Success metric (SM)** — business objective that will be directly measured to determine project success

Structure: boxes connected by arrows, left-to-right hierarchy. Problems flow to objectives, objectives flow to product concept. Only one product concept box per project.

**When to use:** Every project. Create it first, before any other model.

**When not to use:** N/A — it applies to all projects, including those already underway. Retroactively creating one clarifies why a project exists.

**Common mistakes:**
- Business objectives that aren't measurable (goals vs. objectives — goals are qualitative, objectives are measurable)
- Wrong type of information in objectives box (e.g. putting solutions in the objectives box)
- Not tying daily decisions back to the model after it's created

---

## Objective Chain

![Objective Chain](images/objective-chain.webp)

**Purpose:** Decomposes features into objective factors with equations to calculate the relative monetary value of each feature. Used to compare feature values and cut scope rationally.

**Template:** Hierarchy of objective → objective factors → sub-factors with equations at each level linking them. The chain maps a feature all the way down to a monetary value.

**When to use:** When comparing the relative values of features to cut scope; when determining which features provide the most value per development cost.

**When not to use:** When business objectives don't exist or the project is a straightforward system replacement (use KPIM instead).

**Common mistakes:**
- Not creating one because monetary data doesn't exist — estimates work; the relative comparison is what matters, not precision

---

## Key Performance Indicator Model (KPIM)

![KPIM](images/kpim.webp)

**Purpose:** Maps KPIs onto a Process Flow to show current performance and target performance. Used on projects replacing or converting existing systems to ensure business throughput is not degraded.

**Template:** Standard Process Flow with KPI brackets (bracket symbol) overlaid on steps. The bracket encapsulates the step(s) the KPI applies to.

**When to use:**
- System replacement or conversion projects — to demonstrate the new system will maintain KPI levels
- When comparing relative values of requirements (link KPIs → process steps → requirements → value)
- When prioritising which business processes to automate in the new system

**When not to use:** Projects implementing all-new functionality with no existing processes to maintain (use Business Objectives Model instead). Packaged software with no business processes.

**Common mistakes:**
- Not creating KPIMs because KPIs don't currently exist — create them during the project and take baseline measurements
- Fear of accountability — resistance from business teams who don't want to be measured
- No mechanism to monitor KPIs after the system goes live

---

## Feature Tree

![Feature Tree](images/feature-tree.webp)

**Purpose:** Organises all features at three levels (L1, L2, L3) in a fishbone/Ishikawa structure. Provides a single-page view of the solution's breadth. Makes missing and redundant features visible.

**Template:** Central trunk → L1 features → L2 features → L3 features. Feature names are noun phrases, 2–3 words. Maximum 10 sub-features under any node (7 ±2 rule).

**When to use:** Most projects — to scope and organise requirements in one view. Also useful in COTS selection to summarise the most important features.

**When not to use:** COTS implementation phase — the features being implemented are the packaged software's own features.

**Common mistakes:**
- Wrong number of features at each level: >10 sub-features (too many) or only 1–2 (probably missing features or unnecessary level)
- Poor feature names: must be noun phrases, consistently formatted, not verbs. "User Registration" not "Register Users"

---

## Requirements Mapping Matrix (RMM)

![Requirements Mapping Matrix](images/rmm.webp)

**Purpose:** Maps requirements to process flow steps. Ensures every requirement traces back to a step in a process, and every process step has at least one requirement. Identifies missing requirements (steps with no requirements) and extraneous requirements (requirements with no process step).

**Template:** Grid with process flow steps as rows and requirements as columns (or vice versa). Cells indicate which requirements apply to which steps.

**When to use:** Projects where you need to ensure completeness and traceability between requirements and processes. Useful for scope prioritisation — requirements that don't map to any process step are candidates for removal.

**When not to use:** When process flows are not being created for the project.

**Common mistakes:**
- Not mapping to process flows (mapping to functional areas instead — loses the completeness benefit)
- Not maintaining the RMM as requirements or process flows change
