# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install dependencies
uv venv && uv pip install -e .

# Run the MCP server
uv run main.py

# Run all tests
uv run pytest

# Run a single test
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_docx
```

## Architecture

This project is an MCP server built with **FastMCP**. The server exposes Python functions as MCP tools that AI assistants can call.

- `main.py` — Creates the FastMCP server instance and registers tools via `mcp.tool()(function)`. This is the only place tool registration happens.
- `tools/` — Each file contains tool implementations as plain Python functions. Tools are not registered here; they are imported and registered in `main.py`.
- `tests/` — pytest tests with real document fixtures in `tests/fixtures/`.

## Defining MCP Tools

Tools are plain Python functions. The MCP framework derives the tool's name, parameter schema, and description entirely from the function signature and docstring — so both must be thorough.

### Registration

Import the function into `main.py` and register it:

```python
from tools.my_module import my_tool
mcp.tool()(my_tool)
```

### Tool definition pattern

```python
from pydantic import Field

def tool_name(
    param1: str = Field(description="What this parameter represents and its expected format"),
    param2: int = Field(description="What this parameter controls"),
) -> str:
    """One-line summary of what this tool does.

    Detailed explanation of the tool's behavior, including how it processes
    inputs and what it returns.

    When to use:
    - Specific scenario where this tool is appropriate

    When NOT to use:
    - Specific limitation or alternative to prefer instead

    Examples:
    >>> tool_name("hello", 3)
    "hellohellohello"
    """
    return param1 * param2
```

**Rules:**
- Every parameter must have a type annotation and a `Field(description=...)` — this text becomes the schema description visible to the AI calling the tool.
- Use the most specific type available (e.g. `list[str]` not `list`, `dict[str, int]` not `dict`, `Path` not `str` for file paths). Avoid `Any`.
- The docstring is the tool's description. Omitting detail here makes the tool less usable by AI clients.
- Return types must be annotated.
- Keep tool logic focused; document edge cases in the docstring rather than silently handling them.
