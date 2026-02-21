from fastmcp import FastMCP

from modules.dev.python import router as dev_python

mcp = FastMCP(
    name="mcp-hub",
    instructions="Personal MCP server hub providing reusable prompts and conventions.",
)

mcp.mount(dev_python, namespace="dev")

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8080)
