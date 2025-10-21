import httpx
from fastmcp import FastMCP
import json
import os

base_url = os.environ.get("BASE_URL")
auth_token = os.environ.get("AUTH_TOKEN")

# Create an HTTP client for your API
client = httpx.AsyncClient(
    base_url=base_url,
    headers={"Authorization": str(auth_token)}
)

# Load your OpenAPI spec 
with open('openapi.json', 'r') as f:
    openapi_spec = json.load(f)

# Create the MCP server
mcp = FastMCP.from_openapi(
    openapi_spec=openapi_spec,
    client=client,
    name="Trilium"
)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8888)