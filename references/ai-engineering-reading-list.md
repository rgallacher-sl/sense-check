---
name: ai-engineering-reading-list
description: Chip Huyen's annotated reading list for AI Engineering — load when deciding which papers to read, evaluating source credibility, or researching a specific AI engineering topic
last_verified: 2026-06-05
source: Chip Huyen, AI Engineering (O'Reilly, 2025) — github.com/chiphuyen/aie-book/resources.md
---

# AI Engineering Reading List (Annotated)

Curated by Chip Huyen while writing *AI Engineering* (2025). The annotations are the asset — they encode which sources are load-bearing vs supplementary within each area.

---

## Model training — top picks

Huyen's recommendation: **"If you can only pick 3, read Gopher, InstructGPT, and Llama 3."**

- **Gopher** — [Scaling Language Models: Methods, Analysis & Insights](https://arxiv.org/abs/2112.11446) (DeepMind, 2021)
- **InstructGPT** — [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) (OpenAI, 2022)
- **Llama 3** — [The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783) (Meta, 2024) — *"The section on synthetic data generation and verification is especially important."*

---

## Scaling laws

- **Chinchilla** — [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556) (Hoffmann et al., 2022) — *"The most well-known scaling law paper."*
- **Data-constrained scaling** — [Scaling Data-Constrained Language Models](https://proceedings.neurips.cc/paper_files/paper/2023/hash/9d89448b63ce1e2e8dc7af72c984c196-Abstract-Conference.html) (Muennighoff et al., NeurIPS 2023) — Key finding: *"Training with up to 4 epochs of repeated data yields negligible changes to loss compared to having unique data. However, with more repetition, the value of adding compute eventually decays to zero."*

---

## Deploying LLM applications — practitioner reports

- **LinkedIn** — [Musings on Building a Generative AI Product](https://www.linkedin.com/blog/engineering/generative-ai/musings-on-building-a-generative-ai-product) (2024) — *"One of the best reports I've read on deploying LLM applications: what worked and what didn't."* Covers structured outputs, latency vs throughput tradeoffs, evaluation challenges (most time spent on annotation guidelines), and the last-mile challenge.
- **Applied LLMs** — [applied-llms.org](https://applied-llms.org/) (Yan et al., 2024) — Learnings from one year of deploying LLM applications.

---

## Evaluation

- [Challenges in evaluating AI systems](https://www.anthropic.com/news/evaluating-ai-systems) (Anthropic, 2023) — Limitations of common benchmarks; why evaluation is hard.
- [LLM Task-Specific Evals that Do & Don't Work](https://eugeneyan.com/writing/evals/) (Eugene Yan, 2024)
- [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) (Hamel Hussain, 2024)
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) (Zheng et al., 2023)

---

## RAG

- [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) (Anthropic, 2024) — *"Discusses several techniques for preparing data for RAG and some very practical [advice] on when to use RAG and when to use long context."*
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) (Lewis et al., 2020) — Original RAG paper.
- [Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs](https://arxiv.org/abs/2312.05934) (Ovadia et al., 2024) — Evidence on the finetune-vs-RAG question.

---

## Agents

- **Chameleon** — [Plug-and-Play Compositional Reasoning with Large Language Models](https://arxiv.org/abs/2304.09842) (Lu et al., 2023) — *"My favorite study on LLM planners, how they use tools, and their failure modes. An interesting finding is that different LLMs have different tool preferences."*
- **ReAct** — [Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) (Yao et al., 2022)

---

## Finetuning

- **LoRA** — [Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) (Hu et al., 2021) — *"A must-read."*
- **LIMA** — [Less Is More for Alignment](https://arxiv.org/abs/2305.11206) (Zhou et al., 2023) — Model alignment with very small, high-quality datasets.
- **Single-example learning** — [Can LLMs learn from a single example?](https://www.fast.ai/posts/2023-09-04-learning-jumps/) (Howard & Whitaker, 2023) — *"Fun experiment to show that it's possible to see model improvement with just one training example."*
- **PEFT intro** — [Parameter-Efficient Transfer Learning for NLP](https://arxiv.org/abs/1902.00751) (Houlsby et al., 2019) — Introduces the PEFT concept.

---

## Inference optimisation

- **Character.AI** — [Optimizing AI Inference at Character.AI](https://research.character.ai/optimizing-inference/) (2024) — Covers attention design, cache optimisation, and int8 training. *"Pretty impressive what the Character.AI technical team was able to achieve."*
- **NVIDIA overview** — [Mastering LLM Techniques: Inference Optimization](https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/) (2023) — Good overview of techniques.
- **KV cache** — [Techniques for KV Cache Optimization in Large Language Models](https://www.omrimallis.com/posts/techniques-for-kv-cache-optimization/) (Omri Mallis, 2024)

---

## Dataset engineering

- **Synthetic data** — [Best Practices and Lessons Learned on Synthetic Data for Language Models](https://arxiv.org/abs/2404.07503) (Liu et al., DeepMind 2024)
- **Deduplication** — [Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499) (Lee et al., 2021)
- **Recursive degradation** — [The Curse of Recursion: Training on Generated Data Makes Models Forget](https://arxiv.org/abs/2305.17493) (Shumailov et al., 2023)

---

## Human-AI interaction design

- **Microsoft** — [Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/) — 18 design guidelines covering pre-development, development, failure states, and over time.
- **Apple HIG** — [Human Interface Guidelines: Machine Learning](https://developer.apple.com/design/human-interface-guidelines/machine-learning) — How to think about the role of AI vs human in your application.
- **Conversational agents UX** — ["Like Having a Really Bad PA"](https://dl.acm.org/doi/abs/10.1145/2858036.2858288) (Luger & Sellen, 2016) — In-depth interviews with 14 users on conversational agent experience. Ahead of its time.

---

## User feedback for LLMs

User feedback design for conversational AI is labelled by Huyen as **"an under-researched area"** — few resources exist.

- [Peering Through Preferences: Unraveling Feedback Acquisition for Aligning LLMs](https://arxiv.org/abs/2308.15812v3) (Bansal et al., 2023) — How feedback protocol influences training performance.
- [Feedback-Based Self-Learning in Large-Scale Conversational AI Agents](https://arxiv.org/abs/1911.02557) (Ponnusamy et al., Amazon 2019)

---

## Defensive prompt engineering

- [Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection](https://arxiv.org/abs/2302.12173) (Greshake et al., 2023) — *"Has a great list of examples of indirect prompt injections in the appendix."*
- [The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions](https://arxiv.org/abs/2404.13208) (OpenAI, 2024) — How OpenAI trained a model to prioritise prompt hierarchy against jailbreaking.
- Automated security testing tools: [PyRIT](https://github.com/Azure/PyRIT), [Garak](https://github.com/leondz/garak/), [Llama Guard](https://arxiv.org/abs/2312.06674)

---

## Organisation engineering blogs (Huyen's go-to list)

LinkedIn, DoorDash, Uber, Pinterest, Netflix TechBlog, LMSYS, Anyscale, Databricks, Together AI, Duolingo Engineering.
