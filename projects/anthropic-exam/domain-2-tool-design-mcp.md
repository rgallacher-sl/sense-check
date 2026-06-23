# Domain 2: Tool Design & MCP Integration

**Weight: 18% of exam.**

---

## Task 2.1 — Tool interface design

**Know:**
- Tool descriptions are the **primary mechanism LLMs use for tool selection** — minimal descriptions cause unreliable selection
- Descriptions must include: input formats, example queries, edge cases, boundary explanations
- Ambiguous/overlapping descriptions cause misrouting (e.g., `analyze_content` vs `analyze_document` with near-identical descriptions)
- System prompt wording affects tool selection: keyword-sensitive instructions can create unintended tool associations

**Skills:**
- Write descriptions that clearly differentiate purpose, expected inputs, outputs, and when to use vs alternatives
- Rename tools to eliminate overlap (e.g., rename `analyze_content` → `extract_web_results` with a web-specific description)
- Split generic tools into purpose-specific tools with defined input/output contracts (e.g., `analyze_document` → `extract_data_points`, `summarize_content`, `verify_claim_against_source`)
- Review system prompts for keyword-sensitive instructions that might override well-written tool descriptions

---

## Task 2.2 — Structured error responses for MCP tools

**Know:**
- `isError` flag pattern for communicating tool failures back to the agent
- Error categories:
  - **Transient**: timeouts, service unavailability (retryable)
  - **Validation**: invalid input (not retryable)
  - **Business**: policy violations (not retryable, needs explanation)
  - **Permission**: access denied (not retryable)
- Generic `"Operation failed"` responses prevent appropriate recovery decisions
- Retryable vs non-retryable distinction prevents wasted retry attempts

**Skills:**
- Return structured error metadata: `errorCategory`, `isRetryable` boolean, human-readable description
- Include `retriable: false` flags and customer-friendly explanations for business rule violations
- Subagents implement **local recovery** for transient failures; propagate to coordinator only errors they cannot resolve (include partial results + what was attempted)
- Distinguish access failures (needs retry decision) from valid empty results (successful query with no matches)

---

## Task 2.3 — Tool distribution and tool_choice

**Know:**
- Too many tools (e.g., 18 instead of 4-5) degrades tool selection reliability by increasing decision complexity
- Agents with out-of-scope tools tend to misuse them (e.g., synthesis agent attempting web searches)
- Scoped tool access: give agents only tools needed for their role
- `tool_choice` options:
  - `"auto"`: model may return text instead of calling a tool
  - `"any"`: model must call a tool but can choose which
  - `{"type": "tool", "name": "..."}`: forced — model must call this specific tool

**Skills:**
- Restrict each subagent's tool set to role-relevant tools
- Replace generic tools with constrained alternatives (e.g., `fetch_url` → `load_document` that validates document URLs)
- Provide scoped cross-role tools for high-frequency needs (e.g., `verify_fact` for synthesis agent) while routing complex cases through coordinator
- Use forced `tool_choice` to ensure a specific tool is called first (e.g., force `extract_metadata` before enrichment tools), then process subsequent steps in follow-up turns
- Set `tool_choice: "any"` to **guarantee** the model calls a tool rather than returning conversational text

---

## Task 2.4 — MCP server integration

**Know:**
- **Project-level** (`.mcp.json`): shared team tooling, version controlled
- **User-level** (`~/.claude.json`): personal/experimental servers
- Environment variable expansion in `.mcp.json` (e.g., `${GITHUB_TOKEN}`) for credentials without committing secrets
- Tools from all configured MCP servers are discovered at **connection time** and available simultaneously
- MCP **resources** expose content catalogs (issue summaries, documentation hierarchies, database schemas) to reduce exploratory tool calls

**Skills:**
- Configure shared MCP servers in `.mcp.json` with env var expansion for auth tokens
- Configure personal/experimental servers in `~/.claude.json`
- Enhance MCP tool descriptions so agent prefers capable MCP tools over built-ins (like Grep)
- Prefer existing community MCP servers over custom implementations for standard integrations (e.g., Jira); custom only for team-specific workflows
- Expose content catalogs as MCP resources for agent visibility without exploratory tool calls

---

## Task 2.5 — Built-in tools

| Tool | Use for |
|---|---|
| `Grep` | Content search — finding patterns in file contents (function names, error messages, import statements) |
| `Glob` | File path pattern matching — finding files by name/extension patterns (`**/*.test.tsx`) |
| `Read` | Full file contents |
| `Write` | Full file write/create |
| `Edit` | Targeted modification using unique text matching |
| `Bash` | Shell commands |

**When `Edit` fails** (non-unique text match): fall back to `Read` + `Write`.

**Codebase exploration pattern:**
1. `Grep` to find entry points
2. `Read` to follow imports and trace flows
3. Do NOT read all files upfront

**Tracing function usage:**
1. Identify all exported names
2. `Grep` each name across the codebase

---

## Key decision rules

| Situation | Answer |
|---|---|
| Tool selection unreliable | Improve tool descriptions first |
| Business error from tool | `isRetryable: false` + explanation |
| Transient error from tool | Handle locally in subagent; retry before propagating |
| Need to guarantee a tool is called | `tool_choice: "any"` or forced selection |
| Need to force a specific tool | `tool_choice: {"type": "tool", "name": "..."}` |
| Shared team MCP server | `.mcp.json` in project repo |
| Personal/experimental MCP server | `~/.claude.json` |
| Search file contents | `Grep` |
| Find files by pattern | `Glob` |
