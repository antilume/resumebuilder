# MCP Integration Research

## Protocol Overview
- **MCP (Model Context Protocol)**: Universal standard for connecting AI models to data/tools.
- **Components**: Hosts (Claude Desktop, etc.), Clients (AI agents), Servers (GitMind).
- **GitMind Role**:
  1. **MCP Server**: GitMind exposes tools (`get_context`, `store_memory`) to other AI tools.
  2. **MCP Client/Connector**: GitMind connects to other MCP servers to harvest context.

## Implementation Details
- Use the `mcp` Python SDK.
- Support `stdio` and `sse` transports.
- Define tools for searching memory and injecting context.
