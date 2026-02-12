import subprocess
from fastmcp import FastMCP

mcp = FastMCP("gcloud-mcp")

# Keep strict allowlist to avoid arbitrary command execution.
ALLOWED = {
    "projects:list": ["gcloud", "projects", "list", "--format=json"],
    "storage:buckets:list": ["gcloud", "storage", "buckets", "list", "--format=json"],
    "run:services:list": ["gcloud", "run", "services", "list", "--format=json"],
}

@mcp.tool()
def run_gcloud(action: str) -> str:
    if action not in ALLOWED:
        return "Action not allowed."
    result = subprocess.run(ALLOWED[action], capture_output=True, text=True)
    if result.returncode != 0:
        return f"error: {result.stderr}"
    return result.stdout

if __name__ == "__main__":
    # OpenAI MCP examples use SSE endpoint
    mcp.run(transport="sse", host="0.0.0.0", port=8080)
