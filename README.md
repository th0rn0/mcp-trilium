# Trilium MCP Server

TriliumNote MCP Server using FastMCP and the OpenAPI Spec from Trilium. Wrapped in a Docker container.

MCP Server is exposed via Streamable HTTP on port 8080

## Usage

```
docker build . -t mcp-trilium
docker run -e BASE_URL=https://triliumurl -e AUTH_TOKEN=supersecret -p 8080:8080 -it mcp-trilium 
```