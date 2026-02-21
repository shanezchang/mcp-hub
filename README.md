# mcp-hub

A self-hosted remote MCP server that provides reusable prompts and conventions across AI tools.

## Structure

```
modules/
└── dev/
    └── python.py    # Python/uv conventions → prompt: dev_python_uv
```

Each domain is a subfolder under `modules/`. Each file exposes a `router` (a `FastMCP` instance) that gets mounted in `main.py`.

## Run

```bash
uv run main.py
# Listening at http://0.0.0.0:8080/mcp
```

## Connect

Add as an MCP server in your AI tool using:

- **Transport:** Streamable HTTP
- **URL:** `http://localhost:8080/mcp`

## Add a new module

1. Create `modules/<domain>/<topic>.py` with a `router = FastMCP(...)` and `@router.prompt` functions
2. Mount it in `main.py`: `mcp.mount(router, namespace="<domain>")`

Prompts are namespaced as `<namespace>_<prompt_name>` (e.g. `dev_python_uv`).
Personal MCP server hub — extensible context and conventions for AI coding tools
