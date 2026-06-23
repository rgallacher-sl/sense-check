# MCP Course Notes (Anthropic Intro to MCP)

Supplementary study material from Anthropic's intro to MCP course. Covers implementation-level detail for building MCP clients and servers. Cross-reference with `domain-2-tool-design-mcp.md` for exam-oriented framing.

---

## What MCP is

MCP = Model Context Protocol — a communication layer that provides Claude with context and tools without requiring developers to manually write tool schemas and function implementations.

**Problem solved:** Traditional approach requires developers to author tool schemas and functions for every service integration. MCP shifts that authoring burden to dedicated MCP servers — someone else defines the tools, you just connect.

**Core architecture:**
```
MCP Client ↔ MCP Server [tools | resources | prompts]
```

**Relationship to tool use:** MCP and tool use are complementary, not identical. MCP focuses on *who does the work* of creating tools — with MCP, someone else authors and maintains them.

---

## MCP server primitives

Three primitive types, each with a different control pattern:

| Primitive | Controlled by | Purpose |
|---|---|---|
| **Tools** | Model — Claude decides when to call | Add capabilities to Claude (e.g., code execution) |
| **Resources** | App — application code decides when to fetch | Get data into the app (e.g., document listings, UI autocomplete) |
| **Prompts** | User — triggered by user actions | Predefined workflows (e.g., slash commands, chat starters) |

Decision rule:
- Need Claude to do something → **tool**
- Need data in the app/prompt → **resource**
- Need a reusable user workflow → **prompt**

---

## How MCP clients work

MCP client = communication interface between your server and the MCP server. It does not execute tools itself — it facilitates communication.

**Transport:** Client/server are transport-agnostic (stdin/stdout, HTTP, WebSockets). Common setup: both on same machine using stdin/stdout.

**Key message types:**
- `list tools request/result` — client asks server what tools are available
- `call tool request/result` — client asks server to execute a tool with given arguments

**Typical flow:**
1. User query → your server asks MCP client for tool list
2. MCP client sends `list_tools` request → gets tool list
3. Server sends query + tools to Claude
4. Claude requests tool execution
5. Server asks MCP client to `call_tool`
6. MCP server executes (e.g., GitHub API call) → results flow back
7. Claude formulates final response

**Common practice:** Wrap client session in a larger class rather than using it directly — handles resource cleanup (connect/cleanup/async enter/async exit).

---

## Defining tools (Python SDK)

MCP Python SDK auto-generates JSON schemas from decorated functions — no manual schema writing.

```python
from mcp import tool
from pydantic import Field

@mcp.tool
def read_doc_contents(doc_id: str = Field(description="ID of the document to read")) -> str:
    if doc_id not in docs:
        raise ValueError(f"Document {doc_id} not found")
    return docs[doc_id]

@mcp.tool
def edit_document(
    doc_id: str = Field(description="ID of the document to edit"),
    old_string: str = Field(description="Text to replace"),
    new_string: str = Field(description="Replacement text")
) -> str:
    if doc_id not in docs:
        raise ValueError(f"Document {doc_id} not found")
    docs[doc_id] = docs[doc_id].replace(old_string, new_string)
    return "Success"
```

**Pattern:** `@mcp.tool` decorator → typed parameters with `Field(description=...)` → validation → core logic.

---

## Implementing an MCP client

```python
class MCPClient:
    async def list_tools(self):
        result = await self.session.list_tools()
        return result.tools

    async def call_tool(self, tool_name: str, tool_input: dict):
        return await self.session.call_tool(tool_name, tool_input)
```

Test the client directly with a harness before integrating — verify connection and tool listing work independently.

---

## Defining resources

Resources expose data for read operations. Two types:

**Direct/static** — fixed URI:
```python
@mcp.resource("docs://documents", mime_type="application/json")
def list_documents():
    return list(docs.keys())
```

**Templated** — parameterized URI:
```python
@mcp.resource("documents/{doc_id}", mime_type="text/plain")
def get_document(doc_id: str):
    return docs[doc_id]
```

URI parameters become function keyword arguments. Python MCP SDK auto-serializes return values to strings. MIME type hints the client how to deserialize.

---

## Accessing resources from a client

```python
async def read_resource(self, uri: str):
    result = await self.session.read_resource(AnyUrl(uri))
    resource = result.contents[0]
    if resource.mime_type == "application/json":
        return json.loads(resource.text)
    return resource.text
```

Resources accessed by the app can be injected into prompts directly — eliminates the need for Claude to call a tool to read content during the conversation.

---

## Defining prompts

Prompts are pre-written, tested instructions that MCP servers expose to clients. Users invoke them via slash commands or buttons.

```python
@mcp.prompt(name="format", description="Rewrites document in markdown")
def format_document(doc_id: str) -> list:
    prompt_text = f"Reformat document {doc_id} as clean markdown..."
    return [base.user_message(prompt_text)]
```

Returns a list of messages sent directly to Claude. Server authors embed domain expertise into the prompt so users don't need to write their own.

---

## Accessing prompts from a client

```python
async def list_prompts(self):
    result = await self.session.list_prompts()
    return result.prompts

async def get_prompt(self, prompt_name: str, arguments: dict):
    result = await self.session.get_prompt(prompt_name, arguments)
    return result.messages
```

Arguments are interpolated into the prompt template server-side. Client passes a dict; the server inserts values into the prompt text.

---

## MCP Inspector (debugging)

```bash
mcp dev server_file.py
```

Opens an in-browser debugger for testing MCP servers without a full application. Navigate to the provided localhost address → connect → test tools by entering parameters manually and clicking Run Tool.

Use this during development before wiring up to an actual client.

---

## Key architecture notes

- **Real projects** implement either a client OR a server, not both. Building both in one project is an educational pattern only.
- **Who authors MCP servers?** Anyone — but often service providers create official implementations for their own APIs.
- **Why use MCP instead of direct API calls?** Saves developer time: pre-built schemas and function implementations rather than manual authoring for each service.
