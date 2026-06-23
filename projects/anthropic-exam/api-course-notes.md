# API Course Notes (Building with the Claude API)

Supplementary study material from the prerequisite API course. Covers implementation-level detail behind the exam domain concepts. Cross-reference with domain files for exam-oriented framing.

---

## Models

| Model | Priority | Trade-off |
|---|---|---|
| Opus | Highest intelligence, complex multi-step tasks | Highest cost + latency |
| Sonnet | Balanced intelligence, speed, cost | Best default choice |
| Haiku | Fastest, cheapest, high-volume real-time use | No reasoning capabilities |

Use multiple models in the same application based on task type (e.g., Haiku for dataset generation, Sonnet/Opus for final responses).

---

## API request structure

```python
client.messages.create(
    model="claude-...",
    max_tokens=1000,        # safety ceiling, not target length
    system="...",           # optional system prompt
    messages=[{"role": "user", "content": "..."}]
)
```

- **`stop_reason`** — why the model stopped: `"end_turn"` (natural end) or `"tool_use"` (wants to call a tool)
- Response text: `message.content[0].text`

---

## Multi-turn conversations

The API stores **no state**. Each request is independent. To maintain context:
1. Keep a `messages` list in your code
2. Append every user + assistant turn to it
3. Send the **complete history** with each follow-up request

---

## System prompts

- Passed as a plain string via the `system` keyword argument
- Sets *how* Claude responds, not *what* it responds to
- Assign a role + behavioural instructions (e.g., "You are a patient math tutor — give hints, not answers")

---

## Temperature

| Value | Use when |
|---|---|
| Near 0 | Extraction, factual tasks, consistency required |
| Near 1 | Creative tasks — brainstorming, writing, marketing copy |

Temperature shifts the probability distribution of token selection. It does not guarantee different outputs at higher values — it increases the probability.

---

## Output control

### Pre-filling assistant messages
Add an assistant message at the end of the messages list to steer the response. Claude continues from the exact end of the pre-fill. Stitch pre-fill + generated output together in final display.

### Stop sequences
Pass a `stop_sequences` list. Claude halts when it generates the specified string; the string itself is not included in output.

### Structured data via prefilling (simple approach)
```
User: "Return JSON for..."
Assistant prefill: "```json"
Stop sequence: "```"
```
Strips markdown wrapping; returns raw structured output. Works for any structured type (JSON, Python, regex).

---

## Tool use

### Flow
1. Send request with tool schemas + user message
2. Claude returns `stop_reason = "tool_use"` with a `tool_use` block (name + input)
3. Execute the function; wrap result in a `tool_result` block
4. Send follow-up with full history including the tool result
5. Claude processes result and continues (may call more tools or return `end_turn`)

### Tool schema structure
```json
{
  "name": "function_name",
  "description": "3-4 sentences: what it does, when to use it, what it returns",
  "input_schema": { ...JSON schema of function arguments... }
}
```
Description quality is the primary mechanism for correct tool selection.

### Tool result block
```python
{
  "type": "tool_result",
  "tool_use_id": "<id from the tool_use block>",
  "content": "<string output>",
  "is_error": False
}
```
- `tool_use_id` links result to the originating request (critical for parallel tool calls)
- `is_error: True` + error message string in `content` — Claude can retry with corrected parameters
- Tool results go in a **user** message, not assistant

### Multi-turn tool loop
```python
while response.stop_reason == "tool_use":
    # execute tools, build tool_result blocks
    # append assistant response + tool results to messages
    response = client.messages.create(...)
```

### tool_choice
| Value | Behaviour |
|---|---|
| `"auto"` | Model may use a tool or return text |
| `"any"` | Model must call a tool (chooses which) |
| `{"type": "tool", "name": "..."}` | Model must call this specific tool |

### Structured data via tool_use (reliable approach)
Force a named tool with `tool_choice = {"type": "tool", "name": "..."}`. Extract structured data from `response.content[0].input`. More reliable than prefilling but more setup required. No need to send a tool result back — just extract the input.

---

## Batch processing (Message Batches API)

- **50% cost savings**, processing window up to **24 hours** (no latency SLA)
- Use `custom_id` fields to correlate requests with responses
- **Does NOT support multi-turn tool calling** within a single batch request
- Appropriate for: overnight reports, weekly audits, nightly test generation
- Not appropriate for: blocking workflows where a user/pipeline is waiting

---

## Prompt evaluation

Typical eval workflow:
1. Write initial prompt
2. Create evaluation dataset (hand-written or LLM-generated test cases)
3. Generate prompt variations (interpolate each test case into prompt template)
4. Get LLM responses
5. Grade responses (code-based or model-based graders)
6. Iterate on prompt; compare versions by average score

Grader types:
- **Code graders** — syntax validation (JSON parsing, AST parsing, regex compilation)
- **Model graders** — LLM evaluates quality; ask for strengths/weaknesses/reasoning + score to avoid middling defaults
- **Human graders** — most accurate but slow

Use `custom_id` equivalent (dataset index) to pair inputs with outputs. Use Haiku for dataset generation to reduce cost.

---

## Prompt engineering techniques

| Technique | When to use |
|---|---|
| Clear first line with action verb | Always — sets foundation for response |
| Attributes (output length, structure) | Almost always |
| Steps (reasoning process) | Complex tasks needing broader perspective |
| XML tags for sections | When interpolating large content blocks |
| Few-shot examples | When instructions alone produce inconsistent results |

XML tag naming: use descriptive names (`<sales_records>`, `<athlete_information>`) not generic ones (`<data>`).

Few-shot best practices: include reasoning explaining *why* the example output is ideal; place after main instructions; use your highest-scoring eval examples as templates.

---

## Streaming

- `client.messages.stream()` with `text_stream` for real-time display
- `stream.get_final_message()` to assemble complete message for storage
- Tool streaming adds `input_json_delta` events alongside standard `content_block_delta`
- **Fine-grained mode** (`fine_grained: True`): disables API-side JSON validation → immediate chunks, but client must handle invalid JSON

---

## RAG (Retrieval-Augmented Generation)

### When to use RAG vs full-document in prompt
| Approach | Use when |
|---|---|
| Full document in prompt | Document fits in context, quality > cost |
| RAG | Document too large, multiple documents, cost-sensitive |

### Chunking strategies
| Strategy | Best for |
|---|---|
| Size-based (with overlap) | Any document type; most common in production |
| Structure-based (headers/paragraphs) | Structured markdown/HTML |
| Semantic (NLP sentence grouping) | High accuracy, complex documents |

### Retrieval pipeline
1. Chunk document → generate embeddings → store in vector index
2. At query time: embed query → cosine similarity search → retrieve top-k chunks
3. Inject chunks into prompt as context

### Hybrid retrieval (better accuracy)
- **Vector search** (semantic): embedding similarity — good at intent matching
- **BM25 lexical search**: keyword frequency weighting — good at exact term matching
- Merge results with **Reciprocal Rank Fusion**: score = Σ 1/(rank + 1) across all indexes

### Reranking
After hybrid retrieval, pass candidates to an LLM to reorder by relevance. Increases accuracy, increases latency. Most valuable when initial retrieval misses nuanced query intent.

### Contextual retrieval
Before indexing, prepend LLM-generated context to each chunk explaining its relationship to the full document. Improves retrieval when chunks lose meaning out of context.

---

## Extended thinking

- Allocates a thinking budget (min 1024 tokens) before generating the final response
- Charged for thinking tokens; adds latency
- `max_tokens` must exceed thinking budget
- Use only when prompt optimisation has already been tried and accuracy is still insufficient
- Use eval pipeline to determine whether extended thinking is actually improving scores
