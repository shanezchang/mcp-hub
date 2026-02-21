import os

from dotenv import load_dotenv
from fastmcp import FastMCP

from modules.dev.python import router as dev_python

load_dotenv()

mcp = FastMCP(
    name="mcp-hub",
    instructions="Personal MCP server hub providing reusable prompts and conventions.",
)

mcp.mount(dev_python, namespace="dev")

if __name__ == "__main__":
    host = os.environ.get("MCP_HOST", "0.0.0.0")
    port = int(os.environ.get("MCP_PORT", "8080"))
    mcp.run(transport="http", host=host, port=port)
